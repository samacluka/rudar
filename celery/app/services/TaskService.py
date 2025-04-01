import logging

logger = logging.getLogger(__name__)

from typing import List

from app.models import Batch, Block, Report, Task, TaskStatus, Step, Prompt
from app.services import BlocksService, AnswersService
from app.services.SearchService import SearchService
from app.services.PromptsService import PromptsService
from app.services.SimilaritiesService import generate_similarities
from app.services.EvaluationsService import evaluate_expressions
from app.services.PDFService.PDFService import get_and_save_blocks_by_report
from app.utils.db_util import get_db_connection

class TaskService:    
    
    def __init__(self, batch: Batch, task_id: int, prompt_ids: List = None):
        self.prompt_ids = prompt_ids

        self.batch = batch
        if self.batch is None:
            raise ValueError(f"Failed to construct task service. Batch ID is null.")
        
        self.task, self.report = TaskService.load_task_and_report(task_id)
        if self.task is None or self.report is None:
            raise ValueError("Failed to retrieve task and report")
        
        if self.task.task_status_id == TaskStatus.QUEUED:
            self.set_task_status_id(TaskStatus.EXECUTING)
            self.task.save()
            
    def run_blocks_step(self):    
        get_and_save_blocks_by_report(self.report)
        SearchService.index_pdf(self.report.id)
        
        self.set_tasks_last_completed_step_id(Step.REPORT_DISSECTION)
        self.report.save_note(None, f"STP{Step.REPORT_DISSECTION}")
        return self.is_task_cancelled(Step.REPORT_DISSECTION)
        
    def run_embeddings_step(self):
        success = Block.for_each_in(
            BlocksService.get_blocks_by_report_id,
            {"report_id": self.report.id, "offset": 0, "limit": 100},
            BlocksService.generate_and_save_embeddings,
            {"task": self.task, "blocks": []},
            results_kw="blocks"
        )
        
        if all(success):
            self.set_tasks_last_completed_step_id(Step.EMBEDDING_GENERATION)
            self.report.save_note(None, f"STP{Step.EMBEDDING_GENERATION}")
            
        return self.is_task_cancelled(Step.EMBEDDING_GENERATION)
    
    def run_similarities_step(self):
        Prompt.for_each_in(
            PromptsService.get_unverified_prompts,
            {"report_id": self.report.id, "prompt_ids": self.prompt_ids, "offset": 0, "limit": 100},
            generate_similarities,
            {"prompts": [], "report": self.report},
            results_kw="prompts"
        )
        
        self.set_tasks_last_completed_step_id(Step.SIMILARITIES_COMPARISON)
        return self.is_task_cancelled(Step.SIMILARITIES_COMPARISON)
        
    def run_answers_step(self, batch_id):    
        self.task.processing_cost = AnswersService.generate_and_save_answers(batch_id, self.prompt_ids, self.report, self.task)
        self.set_tasks_last_completed_step_id(Step.ANSWERS_EXTRACTION)
        return self.is_task_cancelled(Step.ANSWERS_EXTRACTION)
        
    def run_evaluations_step(self):
        evaluate_expressions(self.report, self.task)
        
        self.set_tasks_last_completed_step_id(Step.EXPRESSION_EVALUATION)
        
    def dump_state(self):
        print(f"Task: {self.task}")
        print(f"Report: {self.report}")
        print(f"Prompt IDs: {self.prompt_ids}")
        
    def all_blocks_have_valid_embeddings(self) -> bool:
        return BlocksService.all_blocks_have_embedding(self.report.id)
    
    def is_task_cancelled(self, last_completed_step_id):
        task, _ = self.load_task_and_report(self.task.id)
        if task and task.cancelled_at is not None:
            self.task.task_status_id = TaskStatus.COMPLETED if self.batch.end_step_id == last_completed_step_id else task.task_status_id
            self.task.cancelled_at = task.cancelled_at
            return True
        return False

    def set_task_status_id(self, task_status_id: int, error: str = None):
        self.task.task_status_id = task_status_id
        if error is not None:
            self.task.save_error_note(error, "CRITICAL_ERROR")
        
    def set_tasks_last_completed_step_id(self, step_id: int):
        self.task.last_completed_step_id = step_id
        
    def set_execution_time(self, millis):
        self.task.processing_milliseconds = millis
        
    @staticmethod
    def load_task_and_report(task_id):
        with get_db_connection() as connection:
            if connection is None:
                return None, None

            try:
                cursor = connection.cursor(dictionary=True)
                
                task_alias = "t"
                task_prefix = "task_"
                task_columns = Task.get_columns()
                task_columns_sql = [f"{task_alias}.{column.db_column_name} AS {task_prefix}{column.db_column_name}" for column in task_columns.values()]
                task_columns_sql = ', '.join(task_columns_sql)
                task_fieldmap = {f"{task_prefix}{column.db_column_name}": column.model_attr for column in task_columns.values()}
                
                report_alias = "r"
                report_prefix = "report_"
                report_columns = Report.get_columns()
                report_columns_sql = [f"{report_alias}.{column.db_column_name} AS {report_prefix}{column.db_column_name}" for column in report_columns.values()]
                report_columns_sql = ', '.join(report_columns_sql)
                report_fieldmap = {f"{report_prefix}{column.db_column_name}": column.model_attr for column in report_columns.values()}
                
                query = f"""
                    SELECT {task_columns_sql}, {report_columns_sql}
                    FROM tasks AS {task_alias}
                    LEFT JOIN reports AS {report_alias} ON {task_alias}.report_id = {report_alias}.id
                    WHERE {task_alias}.id = %s
                """
                cursor.execute(query, (task_id,))
                row = cursor.fetchone()
                
                if row is None:
                    return None, None
                
                task_data = {task_fieldmap[col]: val for col, val in row.items() if col.startswith(task_prefix)}
                report_data = {report_fieldmap[col]: val for col, val in row.items() if col.startswith(report_prefix)}
                
                task = Task(**task_data)
                report = Report(**report_data)
                
                return task, report

            except Exception as e:
                connection.rollback()
                logger.error(f"An error occurred while loading task and report: {e}")
                return None, None
            finally:
                cursor.close()
