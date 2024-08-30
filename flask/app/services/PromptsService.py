from typing import List
from sqlalchemy.orm import Session
from app import get_db_session
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings

class PromptsService:
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:
        if len(prompts) == 0:
            return []
        
        session: Session = get_db_session()

        for prompt in prompts:
            prompt.search_embedding = generate_embeddings(prompt.search_prompt).tolist()
                
        try:
            session.add_all(prompts)
            session.flush()
            session.commit()
            
            print(f"{len(prompts)} record(s) inserted successfully into prompts table")

        except Exception as e:
            session.rollback()
            print(f"Error while inserting prompts: {e}")
            return False
        
        return prompts
    
    @staticmethod
    def generate_and_save_prompt_embeddings_by_ids(prompt_ids: List[int]) -> List[Prompt]:
        if len(prompt_ids) == 0:
            return []
        
        session: Session = get_db_session()
        prompts = session.query(Prompt).filter(Prompt.id.in_(prompt_ids)).all()
        return PromptsService.generate_and_save_prompt_embeddings(prompts)
        