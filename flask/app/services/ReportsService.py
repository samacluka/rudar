from typing import List
import time

from app.models import Report, Prompt, Similarity, Block, Parameter, ReportStatus
from app.services import BlocksService, ParametersService, AnswersService
from app.services.SimilaritiesService import generate_and_save_similarities
from app.utils.dictionary_util import group_by_fk
from app.rabbit_mq_connector import RabbitMQConnector

class ReportsService:
    
    @staticmethod
    def process(report_id: int):
        report: Report = Report.getById(report_id)
        if not report.id:
            print("Did not find report by id: ", report_id)
            return
        
        print("Processing report: ", report.id)
        
        start_time_ms = time.time_ns() / 1_000_000
        
        processing_cost = None
        try:
            processing_cost = ReportsService.orchestrate(report)
            report.report_status_id = ReportStatus.PROCESSED
            
            execution_time_ms = (time.time_ns() / 1_000_000) - start_time_ms
            report.processing_milliseconds = execution_time_ms
            report.processing_cost = processing_cost
            
            minutes, seconds = divmod(execution_time_ms / 1000, 60)
            print(f'Report processing for report {report_id} took {int(minutes)} minutes and {seconds:.6f} seconds')
            
        except Exception as e:
            print(f"An exception occured while processing report {report.id}: {e}")
            report.notes = str(e)
            report.report_status_id = ReportStatus.FAILED
        
        report.save()
        
        
    @staticmethod
    def orchestrate(report: Report, prompt_ids=None):
        print('=== Getting prompts ===')
        if prompt_ids is not None:
            prompts: List[Prompt] = Prompt.getByIds(prompt_ids)
        else:
            prompts: List[Prompt] = Prompt.getAll()
        
        print('=== Getting blocks ===')
        blocks: List[Block] = BlocksService.extract_and_save_blocks(report)
        blocks_map = {block.id: block for block in blocks}
        
        print('=== Getting similarities ===')
        similarities: List[Similarity] = generate_and_save_similarities(blocks, prompts, report)
        
        for similarty in similarities:
            similarty.block = blocks_map.get(similarty.block_id)
        
        similarities_map = group_by_fk(similarities, 'prompt_id')
        
        print('=== Getting Parameters ===')
        parameters: List[Parameter] = ParametersService.get_all_parameters_with_uoms()
        parameters_map = group_by_fk(parameters, 'prompt_id')
        
        for prompt in prompts:
            prompt.similarities = similarities_map.get(prompt.id)
            prompt.parameters = parameters_map.get(prompt.id)
            
        print('=== Generating Answers ===')
        processing_cost = AnswersService.generate_and_save_answers(prompts, report)
        
        print('=== Queueing for Evaluation ===')
        ReportsService.queueForEvaluation(report.id)
        
        print('=== Finishing Up ===')
        return processing_cost
    
    @staticmethod
    def queueForEvaluation(report_id: int):
        rabbitmq = RabbitMQConnector()
        try:
            rabbitmq.send_message(RabbitMQConnector.OUTBOUND_TYPE_EVALUATE, report_id)
        except Exception as e:
            print(f"Failed to queue report {report_id} for evaluation")