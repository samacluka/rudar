from typing import List

from app.models import Report, Prompt, Similarity, Block, Parameter
from app.services import BlocksService, ParametersService, AnswersService
from app.services.SimilaritiesService import generate_and_save_similarities
from app.utils.dictionary_util import group_by_fk

class ReportsService:
        
    @staticmethod
    def process(report_id: int):
        report: Report = Report.query.get(report_id)
        if report is None:
            print("Did not find report by id: ", report_id)
            return
        
        print("Processing report: ", report.id)
        
        print('=== Getting prompts ===')
        prompts: List[Prompt] = Prompt.query.all()
        
        print('=== Getting blocks ')
        blocks: List[Block] = BlocksService.extract_and_save_blocks(report)
        blocks_map = {block.id: block for block in blocks}
        
        print('=== Getting similarities ===')
        similarities: List[Similarity] = generate_and_save_similarities(blocks, prompts, report)
        
        for similarty in similarities:
            similarty.block = blocks_map.get(similarty.block_id)
        
        print(similarities[0])
        
        similarities_map = group_by_fk(similarities, 'prompt_id')
        
        print('=== Getting Parameters ===')
        parameters: List[Parameter] = ParametersService.get_all_parameters_with_uoms()
        parameters_map = group_by_fk(parameters, 'prompt_id')
        
        for prompt in prompts:
            prompt.similarities = similarities_map.get(prompt.id)
            prompt.parameters = parameters_map.get(prompt.id)
            
        print('=== Generating Answers ===')
        processing_cost = AnswersService.generate_and_save_answers(prompts, report)
        return processing_cost
        