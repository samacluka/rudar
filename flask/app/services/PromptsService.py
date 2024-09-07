from typing import List
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings

class PromptsService:
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:
        if len(prompts) == 0:
            return []
        
        for prompt in prompts:
            prompt.search_embedding = generate_embeddings(prompt.search_prompt).tolist()
        
        return Prompt.saveAll(prompts)
        