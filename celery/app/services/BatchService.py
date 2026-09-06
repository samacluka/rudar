import logging
logger = logging.getLogger(__name__)

import time
import traceback

from app.models import Batch, Step, TaskStatus
from app.services.TaskService import TaskService
from app.utils.specials_logs import trigger_overview_query

class BatchService:
    
    def __init__(self, batch_id: int, task_id: int):
        self.batch: Batch = Batch.getById(batch_id)
        if self.batch is None:
            raise ValueError(f"Failed to find batch by id: {batch_id}")
        
        try:
            prompt_ids = self.batch.request['promptIds'] if 'promptIds' in self.batch.request else None
            self.task_service = TaskService(self.batch, task_id, prompt_ids)
        except Exception as e:
            logger.error(f"Failed to initialize task service for task ID: {task_id}: {e}")
            
    def execute(self):
        if self.batch.cancelled_at is not None:
            logger.info(f"Batch {self.batch.name} was cancelled. Aborting execution.")
            return
        elif self.task_service.task.cancelled_at is not None:
            logger.info(f"Task for report {self.task_service.report.name} was canclled. Aborting execution.")
            return
        elif self.task_service.task.task_status_id not in [TaskStatus.QUEUED, TaskStatus.EXECUTING]:
            logger.info(f"Task for report {self.task_service.report.name} was already completed. Aborting execution.")
            return

        time.sleep(2) # need 2 secs for log streaming to register
        start_time_ms = time.time_ns() / 1_000_000
        
        self.orchestrate()
        
        execution_time_ms = (time.time_ns() / 1_000_000) - start_time_ms
        minutes, seconds = divmod(execution_time_ms / 1000, 60)
        report = self.task_service.report
        logger.info(f'Report processing for report {report.id} {report.name} took {int(minutes)} minutes and {seconds:.6f} seconds')
        
        self.task_service.set_execution_time(execution_time_ms)
        self.task_service.task.save()
        trigger_overview_query()
        
    def _run_step(self, step_id):
        """
        Execute a single step. Updates last_completed_step_id on success.
        Does NOT send to next queue or set COMPLETED – that is left to the caller.
        """
        if self.batch.cancelled_at is not None:
            logger.info(f"Batch {self.batch.name} was cancelled. Aborting step {step_id}.")
            return
        if self.task_service.task.cancelled_at is not None:
            logger.info(f"Task for report {self.task_service.report.name} was cancelled. Aborting.")
            return
        if self.task_service.task.task_status_id not in [TaskStatus.QUEUED, TaskStatus.EXECUTING]:
            logger.info(f"Task already completed. Aborting step {step_id}.")
            return

        start_time_ms = time.time_ns() / 1_000_000
        task_cancelled = False

        try:
            step_actions = {
                Step.REPORT_DISSECTION: self.task_service.run_blocks_step,
                Step.EMBEDDING_GENERATION: self.task_service.run_embeddings_step,
                Step.ANSWERS_EXTRACTION: lambda: self.task_service.run_answers_step(self.batch.id),
                Step.EXPRESSION_EVALUATION: self.task_service.run_evaluations_step,
            }
            action = step_actions.get(step_id)
            if not action:
                raise ValueError(f"Unknown step_id: {step_id}")

            logger.info(f'=== {Step.get_step_name(step_id)} ===')
            task_cancelled = action()
            trigger_overview_query()

            if task_cancelled:
                return

            # Step succeeded – update last completed step and execution time
            self.task_service.task.last_completed_step_id = step_id
            execution_time_ms = (time.time_ns() / 1_000_000) - start_time_ms
            self.task_service.set_execution_time(execution_time_ms)
            self.task_service.task.save()
            trigger_overview_query()

        except Exception as e:
            self.task_service.set_task_status_id(TaskStatus.CRITICAL_FAILURE, str(e))
            trigger_overview_query()
            logger.error(str(e))
            print(traceback.format_exc())
            self.task_service.dump_state()

    def orchestrate(self):
        """
        Legacy named-worker execution: runs all required steps sequentially
        within the same worker. No inter-step RabbitMQ messages.
        """
        # Determine which steps to run (including implicit embedding)
        steps_to_run = []

        if self.batch.start_step_id <= Step.REPORT_DISSECTION <= self.batch.end_step_id:
            steps_to_run.append(Step.REPORT_DISSECTION)

        # Embedding: explicitly requested OR implicitly needed for Answers
        embedding_required = (
            self.batch.start_step_id <= Step.EMBEDDING_GENERATION <= self.batch.end_step_id
        ) or (
            self.batch.start_step_id <= Step.ANSWERS_EXTRACTION <= self.batch.end_step_id
            and not self.task_service.all_blocks_have_valid_embeddings()
        )
        if embedding_required:
            # Log if this is an implicit run (not explicitly requested)
            if not (self.batch.start_step_id <= Step.EMBEDDING_GENERATION <= self.batch.end_step_id):
                logger.info('=== Auto-Generating Missing Embeddings ===')
            steps_to_run.append(Step.EMBEDDING_GENERATION)

        if self.batch.start_step_id <= Step.ANSWERS_EXTRACTION <= self.batch.end_step_id:
            steps_to_run.append(Step.ANSWERS_EXTRACTION)

        if self.batch.start_step_id <= Step.EXPRESSION_EVALUATION <= self.batch.end_step_id:
            steps_to_run.append(Step.EXPRESSION_EVALUATION)

        # Run steps in ascending order, avoiding duplicates
        for step_id in sorted(set(steps_to_run)):
            self._run_step(step_id)
            # If a step failed or was cancelled, we stop (the status will already be set)
            if self.task_service.task.task_status_id == TaskStatus.CRITICAL_FAILURE:
                return
            if self.task_service.task.cancelled_at is not None:
                return

        # All steps completed successfully
        self.task_service.set_task_status_id(TaskStatus.COMPLETED)
        logger.info(f"Orchestration completed for batch {self.batch.id}")

    def execute_step(self, step_id):
        """
        Step-queue execution: runs a single step. If successful, either
        sends the task to the next step queue or marks it as COMPLETED.
        """
        if self.task_service.task.last_completed_step_id is not None and step_id <= self.task_service.task.last_completed_step_id:
            logger.info(f"Step {step_id} for task {self.task_service.task.id} already completed. Skipping.")
            return
    
        self._run_step(step_id)

        # If the step failed or was cancelled, do not proceed
        if self.task_service.task.task_status_id == TaskStatus.CRITICAL_FAILURE:
            return
        if self.task_service.task.cancelled_at is not None:
            return

        # Step succeeded – handle continuation
        if step_id < self.batch.end_step_id:
            next_step_id = step_id + 1
            self._send_to_next_step(next_step_id)
            logger.info(f"Task sent to step {next_step_id} queue")
        else:
            self.task_service.set_task_status_id(TaskStatus.COMPLETED)
            logger.info(f"Task completed at step {step_id}")

    def _send_to_next_step(self, next_step_id):
        from app.services.RabbitMQSender import RabbitMQSender
        sender = RabbitMQSender()
        sender.send_to_step_queue(
            next_step_id,
            self.batch.id,
            self.task_service.task.id
        )