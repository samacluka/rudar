import time

from app.models import Batch, Step, TaskStatus
from app.services import TaskService

class BatchService:
    
    def __init__(self, batch_id: int, task_id: int):
        self.batch: Batch = Batch.getById(batch_id)
        if self.batch is None:
            raise ValueError("Failed to find batch by id: " + batch_id)
        
        self.task_service = TaskService(task_id, self.batch.request['prompt_ids'])
            
    def execute(self):
        start_time_ms = time.time_ns() / 1_000_000
        
        self.orchestrate()
        
        execution_time_ms = (time.time_ns() / 1_000_000) - start_time_ms            
        minutes, seconds = divmod(execution_time_ms / 1000, 60)
        report = self.task_service.get_report()
        print(f'Report processing for report {report.id} {report.name} took {int(minutes)} minutes and {seconds:.6f} seconds')
        
    def orchestrate(self):
        must_run_blocks_step = self.batch.start_step_id <= Step.BLOCKS and self.batch.end_step_id >= Step.BLOCKS
        must_run_embedding_step = self.batch.start_step_id <= Step.EMBEDDING and self.batch.end_step_id >= Step.EMBEDDING
        must_run_similarities_step = self.batch.start_step_id <= Step.SIMILARITIES and self.batch.end_step_id >= Step.SIMILARITIES
        must_run_answers_step = self.batch.start_step_id <= Step.ANSWERS and self.batch.end_step_id >= Step.ANSWERS
        must_run_evaluations_step = self.batch.start_step_id <= Step.EVALUATIONS and self.batch.end_step_id >= Step.EVALUATIONS
        
        implicit_run_similarities_steps = not must_run_similarities_step and must_run_answers_step
        implicit_run_blocks_steps = not must_run_blocks_step and (must_run_embedding_step or must_run_similarities_step or implicit_run_similarities_steps)
        
        try:
            if must_run_blocks_step and self.task_service.can_run(Step.BLOCKS):
                self.task_service.run_blocks_step(True)
                self.task_service.set_tasks_last_completed_step_id(Step.BLOCKS)
            elif implicit_run_blocks_steps and self.task_service.can_run(Step.BLOCKS):
                self.task_service.run_blocks_step(False)
                self.task_service.set_tasks_last_completed_step_id(Step.BLOCKS)
            else:
                raise ValueError("Could not get blocks")
                
                
            if must_run_embedding_step and self.task_service.can_run(Step.EMBEDDING):
                self.task_service.run_embeddings_step()
                self.task_service.set_tasks_last_completed_step_id(Step.EMBEDDING)
                
                
            if must_run_similarities_step and self.task_service.can_run(Step.SIMILARITIES):
                self.task_service.run_similarities_step(True)
                self.task_service.set_tasks_last_completed_step_id(Step.SIMILARITIES)
            elif implicit_run_similarities_steps and self.task_service.can_run(Step.SIMILARITIES):
                self.task_service.run_similarities_step(False)
                self.task_service.set_tasks_last_completed_step_id(Step.SIMILARITIES)
            else:
                raise ValueError("Could not get blocks")
            
                
            if must_run_answers_step and self.task_service.can_run(Step.ANSWERS):
                self.task_service.run_answers_step()
                self.task_service.set_tasks_last_completed_step_id(Step.ANSWERS)
                
                
            if must_run_evaluations_step and self.task_service.can_run(Step.EVALUATIONS):
                self.task_service.run_evaluations_step()
                self.task_service.set_tasks_last_completed_step_id(Step.EVALUATIONS)
        
        except Exception as e:
            self.task_service.set_task_status_id(TaskStatus.CRITICAL_FAILURE, str(e))
        