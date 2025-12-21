from typing import List

from app.models import Prompt, Report, Task
from app.services.AgentService import ask_and_save
from app.services.PromptsService import PromptsService
from app.services.ParametersService import ParametersService

class AnswersService:
        
    @staticmethod
    def _for_each_prompt(batch_id: int, prompts: List[Prompt], report: Report, task: Task):
        total_cost = 0
        for prompt in prompts:
            prompt.parameters = ParametersService.get_unverified_parameters_for_prompt(report, [prompt.id])
            cost = ask_and_save(batch_id, prompt, report, task)
            total_cost += cost if cost is not None else 0
        return total_cost
        
    
    @staticmethod
    def generate_and_save_answers(batch_id: int, prompt_ids: List[int], report: Report, task: Task):
        costs = Prompt.for_each_in(
            PromptsService.get_unverified_prompts,
            {"report_id": report.id, "prompt_ids": prompt_ids, "offset": 0, "limit": 100},
            AnswersService._for_each_prompt,
            {"batch_id": batch_id, "prompts": [], "report": report, "task": task},
            results_kw="prompts"
        )
        return sum(costs)
        