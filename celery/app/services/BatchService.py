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

        start_time_ms = time.time_ns() / 1_000_000
        
        self.orchestrate()
        
        execution_time_ms = (time.time_ns() / 1_000_000) - start_time_ms
        minutes, seconds = divmod(execution_time_ms / 1000, 60)
        report = self.task_service.report
        logger.info(f'Report processing for report {report.id} {report.name} took {int(minutes)} minutes and {seconds:.6f} seconds')
        
        self.task_service.set_execution_time(execution_time_ms)
        self.task_service.task.save()
        trigger_overview_query()
        
    def orchestrate(self):
        must_run_blocks_step            = self.batch.start_step_id <= Step.REPORT_DISSECTION        and self.batch.end_step_id >= Step.REPORT_DISSECTION
        must_run_embedding_step         = self.batch.start_step_id <= Step.EMBEDDING_GENERATION     and self.batch.end_step_id >= Step.EMBEDDING_GENERATION
        must_run_similarities_step      = self.batch.start_step_id <= Step.SIMILARITIES_COMPARISON  and self.batch.end_step_id >= Step.SIMILARITIES_COMPARISON
        must_run_answers_step           = self.batch.start_step_id <= Step.ANSWERS_EXTRACTION       and self.batch.end_step_id >= Step.ANSWERS_EXTRACTION
        must_run_evaluations_step       = self.batch.start_step_id <= Step.EXPRESSION_EVALUATION    and self.batch.end_step_id >= Step.EXPRESSION_EVALUATION
        
        implicit_run_similarities_steps = not must_run_similarities_step and must_run_answers_step
        implicit_run_blocks_steps = not must_run_blocks_step and (must_run_embedding_step or must_run_similarities_step or implicit_run_similarities_steps)
        
        task_cancelled = False
        try:
            if must_run_blocks_step:
                logger.info('=== Report Dissection ===')
                task_cancelled = self.task_service.run_blocks_step(True)
            elif implicit_run_blocks_steps:
                logger.info('=== Getting Report Dissection From Database ===')
                task_cancelled = self.task_service.run_blocks_step(False)
            
            trigger_overview_query()
            if task_cancelled:
                return
                
            implicit_run_embedding_step = must_run_similarities_step and not self.task_service.all_blocks_have_valid_embeddings()
                
            if must_run_embedding_step:
                logger.info('=== Embedding Generation ===')
                task_cancelled = self.task_service.run_embeddings_step()
            elif implicit_run_embedding_step:
                logger.info('=== Auto-Generating Missing Embeddings ===')
                task_cancelled = self.task_service.run_embeddings_step()

            trigger_overview_query()
            if task_cancelled:
                return
                    
            if must_run_similarities_step:
                logger.info('=== Similarities Comparison ===')
                task_cancelled = self.task_service.run_similarities_step(True)
            elif implicit_run_similarities_steps:
                logger.info('=== Getting Similarities From Database ===')
                task_cancelled = self.task_service.run_similarities_step(False)
            
            trigger_overview_query()
            if task_cancelled:
                return
            
            if must_run_answers_step:
                logger.info('=== Answers Extraction ===')
                task_cancelled = self.task_service.run_answers_step(self.batch.id)

            trigger_overview_query()
            if task_cancelled:
                return
                
            if must_run_evaluations_step:
                logger.info('=== Expression Evaluation ===')
                self.task_service.run_evaluations_step()
                
            self.task_service.set_task_status_id(TaskStatus.COMPLETED)
        except Exception as e:
            self.task_service.set_task_status_id(TaskStatus.CRITICAL_FAILURE, str(e))
            self.task_service.dump_state()
            logger.error(str(e))
            trigger_overview_query()
            print(traceback.format_exc())
        