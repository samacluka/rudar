from typing import List
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings

class PromptsService:
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:
        if len(prompts) == 0:
            return []
        
        promptsDf = Prompt.to_dataframe(prompts)
        promptsDf['search_embedding'] = generate_embeddings(promptsDf['search_prompt'])
        return Prompt.saveAll( Prompt.from_dataframe(promptsDf) )
        