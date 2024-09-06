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
                
        Prompt.saveAll(prompts)
        
        return prompts
    
    @staticmethod
    def generate_and_save_prompt_embeddings_by_ids(prompt_ids: List[int]) -> List[Prompt]:
        if len(prompt_ids) == 0:
            return []
        
        prompts = Prompt.getByIds(prompt_ids)
        return PromptsService.generate_and_save_prompt_embeddings(prompts)
        