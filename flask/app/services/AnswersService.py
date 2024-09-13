from typing import List

from app.models import Prompt, Report
from app.services.LLMService import ask_and_save


class AnswersService:
    
    @staticmethod
    def generate_and_save_answers(batch_id: int, prompts: List[Prompt], report: Report):
        total_cost = 0
        for prompt in prompts:
            cost = ask_and_save(batch_id, prompt, report)
            total_cost += cost if cost is not None else 0
            
        return total_cost
        