from typing import List
from sqlalchemy.orm import Session

from app import get_db_session
from app.models import Prompt, Answer, Report
from app.services.LLMService import ask_and_save


class AnswersService:
    
    @staticmethod
    def insert_answers(answers: List[Answer]) -> List[Answer]:
        session: Session = get_db_session()

        try:
            session.add_all(answers)
            session.flush()
            session.commit()
            
            print(f"{len(answers)} record(s) inserted successfully into answers table")

        except Exception as e:
            session.rollback()
            print(f"Error while inserting answers: {e}")
        
        return answers
    
    @staticmethod
    def generate_and_save_answers(prompts: List[Prompt], report: Report):
        total_cost = 0
        for prompt in prompts:
            cost = ask_and_save(prompt, report)
            total_cost += cost if cost is not None else 0
            
        return total_cost
        