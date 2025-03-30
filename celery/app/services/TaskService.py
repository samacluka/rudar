import logging
logger = logging.getLogger(__name__)

from typing import List

from app.models import Batch, Block, Report, Parameter, Task, TaskStatus, Step
from app.services import BlocksService, AnswersService, SearchService
from app.services.ParametersService import ParametersService
from app.services.PromptsService import PromptsService
from app.services.SimilaritiesService import get_similarities_by_report_and_prompt_ids, generate_similarities
from app.services.EvaluationsService import evaluate_expressions
from app.utils.dictionary_util import group_by_fk
from app.utils.db_util import get_db_connection

class TaskService:    
    
    def __init__(self, batch: Batch, task_id: int, prompt_ids: List = None):
        self.blocks = None
        self.blocks_map = None
        self.similarities = None
        self.similarities_map = None

        self.batch = batch
        if self.batch is None:
            raise ValueError(f"Failed to construct task service. Batch ID is null.")
        
        self.task, self.report = TaskService.load_task_and_report(task_id)
        if self.task is None or self.report is None:
            raise ValueError("Failed to retrieve task and report")
        else:
            self.task_id = self.task.id
            self.report_id = self.report.id
        
        if self.task.task_status_id == TaskStatus.QUEUED:
            self.set_task_status_id(TaskStatus.EXECUTING)
            self.task.save()
        
        self.prompts = PromptsService.get_prompts_with_verified_flags(self.report.id, prompt_ids)
        if self.prompts is None:
            raise ValueError("Failed to get prompts: " + prompt_ids)
        else:
            self.prompt_ids = [prompt.id for prompt in self.prompts]
            
            
    def run_blocks_step(self, fresh: bool = True):
        if not self.can_run(Step.REPORT_DISSECTION):
            raise ValueError("Missing input(s) to report dissection")
            
        if fresh:
            self.blocks = BlocksService.extract_blocks(self.report)
            self.blocks = Block.saveAll(self.blocks)
            SearchService.index_pdf(self.report.id)
        else:
            self.blocks = BlocksService.get_blocks_by_report_id(self.report_id)
            
        self.blocks_map = {block.id: block for block in self.blocks}
        
        if self.blocks is not None and len(self.blocks) > 0:
            self.set_tasks_last_completed_step_id(Step.REPORT_DISSECTION)
            self.report.save_note(None, f"STP{Step.REPORT_DISSECTION}")
            
        return self.is_task_cancelled(Step.REPORT_DISSECTION)
        
    def run_embeddings_step(self):
        if not self.can_run(Step.EMBEDDING_GENERATION):
            raise ValueError("Missing input(s) to embedding generation")
        
        blocks = BlocksService.generate_and_add_embeddings(self.task, self.blocks)
        self.blocks = Block.saveAll( blocks )
        self.blocks_map = {block.id: block for block in self.blocks}
        
        if all(block.embedding is not None for block in self.blocks):
            self.set_tasks_last_completed_step_id(Step.EMBEDDING_GENERATION)
            self.report.save_note(None, f"STP{Step.EMBEDDING_GENERATION}")
            
        return self.is_task_cancelled(Step.EMBEDDING_GENERATION)
    
    def run_similarities_step(self, fresh: bool = True):
        if not self.can_run(Step.SIMILARITIES_COMPARISON):
            raise ValueError("Missing input(s) to similarities comparison")
        
        if fresh:
            generate_similarities(self.prompts, self.report)

        self.similarities = get_similarities_by_report_and_prompt_ids(self.prompt_ids, self.report_id)
            
        for similarty in self.similarities:
            similarty.block = self.blocks_map.get(similarty.block_id)
        
        self.similarities_map = group_by_fk(self.similarities, 'prompt_id')
        
        self.set_tasks_last_completed_step_id(Step.SIMILARITIES_COMPARISON)
        return self.is_task_cancelled(Step.SIMILARITIES_COMPARISON)
        
        
    def run_answers_step(self, batch_id):
        if not self.can_run(Step.ANSWERS_EXTRACTION):
            raise ValueError("Missing input(s) to answers extraction")
        
        # filter out prompts with any verified answers OR all verified report_parameters
        prompts = [prompt for prompt in self.prompts if not prompt.all_verified]
        prompt_ids = [prompt.id for prompt in prompts]
        
        parameters: List[Parameter] = ParametersService.get_unverified_parameters_by_prompt_id(self.report.id, prompt_ids)
        parameters_map = group_by_fk(parameters, 'prompt_id')
        
        for prompt in prompts:
            prompt.similarities = self.similarities_map.get(prompt.id)
            prompt.parameters = parameters_map.get(prompt.id)
            
        processing_cost = AnswersService.generate_and_save_answers(batch_id, prompts, self.report, self.task)
        self.task.processing_cost = processing_cost
        
        self.set_tasks_last_completed_step_id(Step.ANSWERS_EXTRACTION)
        return self.is_task_cancelled(Step.ANSWERS_EXTRACTION)
        
    def run_evaluations_step(self):
        if not self.can_run(Step.EXPRESSION_EVALUATION):
            raise ValueError("Missing input(s) to expression evaluation")
        
        evaluate_expressions(self.report, self.task)
        
        self.set_tasks_last_completed_step_id(Step.EXPRESSION_EVALUATION)
        
    def can_run(self, step_id: int) -> bool:
        if step_id == Step.REPORT_DISSECTION:
            return self.report is not None
        
        elif step_id == Step.EMBEDDING_GENERATION:
            return self.blocks is not None
        
        elif step_id == Step.SIMILARITIES_COMPARISON:
            return self.blocks is not None and self.blocks_map is not None and self.report is not None and self.prompts is not None
        
        elif step_id == Step.ANSWERS_EXTRACTION:
            return self.similarities is not None and self.prompts is not None and self.report is not None
        
        elif step_id == Step.EXPRESSION_EVALUATION:
            return self.report is not None
        
    def dump_state(self):
        print(f"Task: {self.task}")
        print(f"Report: {self.report}")
        print(f"Blocks length: {len(self.blocks) if self.blocks is not None else 0}")
        print(f"Blocks Map == null: {self.blocks_map is None}")
        print(f"Prompt IDs: {self.prompt_ids}")
        print(f"Prompts length: {len(self.prompts) if self.prompts is not None else 0}")
        print(f"Similarities length: {len(self.similarities) if self.similarities is not None else 0}")
        
    def all_blocks_have_valid_embeddings(self):
        if self.blocks is None:
            raise True
        return all(block.embedding is not None and len(block.embedding) > 0 for block in self.blocks)
    
    def is_task_cancelled(self, last_completed_step_id):
        task, _ = self.load_task_and_report(self.task_id)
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
