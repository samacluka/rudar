import logging
logger = logging.getLogger()

from typing import List
import time
import pandas as pd

from app.models import Block, Report, Prompt, Similarity, Parameter, Task, TaskStatus, Step
from app.services import BlocksService, AnswersService
from app.services.SimilaritiesService import get_similarities_by_report_and_prompt_ids, generate_similarities
from app.services.ParametersService import ParametersService
from app.services.EvaluationsService import evaluate_expressions
from app.services.EmbeddingService import generate_embeddings
from app.utils.dictionary_util import group_by_fk
from app.utils.crypto_util import sha256
from app.utils.db_util import get_db_connection

class TaskService:    
    
    def __init__(self, task_id: int, prompt_ids: List = None):
        self.blocks = None
        self.blocks_map = None
        self.similarities = None
        self.similarities_map = None
        
        self.task, self.report = TaskService.load_task_and_report(task_id)
        if self.task is None or self.report is None:
            raise ValueError("Failed to retrieve task and report")
        else:
            self.task_id = self.task.id
            self.report_id = self.report.id
            
        self.set_task_status_id(TaskStatus.EXECUTING)
        self.save_task()
        
        self.prompt_ids = prompt_ids
        if prompt_ids is None or len(prompt_ids) == 0:
            self.prompts = Prompt.getAll()
        else:
            self.prompts = Prompt.getByIds(prompt_ids)
        
        if self.prompts is None:
            raise ValueError("Failed to get prompts: " + prompt_ids)
            
            
    def run_blocks_step(self, fresh: bool = True):
        if not self.can_run(Step.REPORT_DISSECTION):
            raise ValueError("Missing input(s) to report dissection")
            
        if fresh:
            self.blocks = BlocksService.extract_blocks(self.report)
            Block.soft_delete_blocks_by_report_id(self.report_id)
            self.blocks = Block.saveAll(self.blocks)
        else:
            self.blocks = BlocksService.get_blocks_by_report_id(self.report_id)
            
        self.blocks_map = {block.id: block for block in self.blocks}
        
        self.set_tasks_last_completed_step_id(Step.REPORT_DISSECTION)
        
    def run_embeddings_step(self):
        if not self.can_run(Step.EMBEDDING_GENERATION):
            raise ValueError("Missing input(s) to embedding generation")
        
        blocksDict = [{'id': block.id, 'report_id': block.report_id, 'text': block.text, 'page_number':block.page_number, 'hash': block.hash, 'embedding': block.embedding} for block in self.blocks]
        blocksDf = pd.DataFrame(blocksDict)
    
        start_time = time.time()
        
        try:
            embeddings = generate_embeddings(blocksDf['text'])
            blocksDf['embedding'] = embeddings.tolist()
        except Exception as e:
            logger.error(f"Failed to generate embeddings: {e}")
            logger.error(f"Blocks: {blocksDf}")
            return []
        
        minutes, seconds = divmod(time.time() - start_time, 60)
        logger.info(f'Embedding generation for report {self.report.name} took {int(minutes)} minutes and {seconds:.6f} seconds')
        
        blocksDict = blocksDf.to_dict('records')
        self.blocks = [
            Block(id=block['id'], report_id=block['report_id'], text=block['text'], page_number=block['page_number'], hash=sha256(block['text']), embedding=block['embedding'])
            for block in blocksDict 
        ]
        
        self.blocks = Block.saveAll(self.blocks)
        self.blocks_map = {block.id: block for block in self.blocks}
        
        self.set_tasks_last_completed_step_id(Step.EMBEDDING_GENERATION)
    
    def run_similarities_step(self, fresh: bool = True):
        if not self.can_run(Step.SIMILARITIES_COMPARISON):
            raise ValueError("Missing input(s) to similarities comparison")
        
        if fresh:
            self.similarities = generate_similarities(self.blocks, self.prompts, self.report)
            Similarity.saveAll(self.similarities)
        else:
            self.similarities = get_similarities_by_report_and_prompt_ids(self.prompt_ids, self.report_id)
            
        for similarty in self.similarities:
            similarty.block = self.blocks_map.get(similarty.block_id)
        
        self.similarities_map = group_by_fk(self.similarities, 'prompt_id')
        
        self.set_tasks_last_completed_step_id(Step.SIMILARITIES_COMPARISON)
        
        
    def run_answers_step(self, batch_id):
        if not self.can_run(Step.ANSWERS_EXTRACTION):
            raise ValueError("Missing input(s) to answers extraction")
            
        parameters: List[Parameter] = ParametersService.get_all_parameters_with_uoms()
        parameters_map = group_by_fk(parameters, 'prompt_id')
        
        for prompt in self.prompts:
            prompt.similarities = self.similarities_map.get(prompt.id)
            prompt.parameters = parameters_map.get(prompt.id)
            
        processing_cost = AnswersService.generate_and_save_answers(batch_id, self.prompts, self.report)
        self.task.processing_cost = processing_cost
        
        self.set_tasks_last_completed_step_id(Step.ANSWERS_EXTRACTION)
        
    def run_evaluations_step(self):
        if not self.can_run(Step.ANSWERS_EXTRACTION):
            raise ValueError("Missing input(s) to expression evaluation")
        
        evaluate_expressions(self.report.id)
        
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
        return all(block.embedding is not None and len(block.embedding) > 0 for block in self.blocks)
        
    def set_task_status_id(self, task_status_id: int, error_notes: str = None):
        self.task.task_status_id = task_status_id
        if error_notes is not None:
            self.task.error_notes = str(error_notes)
        
    def set_tasks_last_completed_step_id(self, step_id: int):
        self.task.last_completed_step_id = step_id
        
    def set_execution_time(self, millis):
        self.task.processing_milliseconds = millis
        
    def save_task(self):
        Task.save(self.task)
        
    def get_report(self) -> Report:
        return self.report
        
    @staticmethod
    def load_task_and_report(task_id):
        connection = get_db_connection()
        if connection is None:
            return None, None

        try:
            cursor = connection.cursor(dictionary=True)
            
            task_alias = "t"
            task_prefix = "task_"
            task_columns = Task.get_columns()
            task_columns_sql = [f"{task_alias}.{db_col} AS {task_prefix}{db_col}" for db_col in task_columns.values()]
            task_columns_sql = ', '.join(task_columns_sql)
            task_fieldmap = {f"{task_prefix}{db_col}": attr for attr, db_col in task_columns.items()}
            
            report_alias = "r"
            report_prefix = "report_"
            report_columns = Report.get_columns()
            report_columns_sql = [f"{report_alias}.{db_col} AS {report_prefix}{db_col}" for db_col in report_columns.values()]
            report_columns_sql = ', '.join(report_columns_sql)
            report_fieldmap = {f"{report_prefix}{db_col}": attr for attr, db_col in report_columns.items()}
            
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
            connection.close()
