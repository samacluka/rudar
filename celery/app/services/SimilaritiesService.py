import logging
logger = logging.getLogger(__name__)

from typing import List

from app.models import Prompt, Similarity, Report
from app.services import PromptsService, SearchService

from app.utils.db_util import get_db_connection

def get_similarities_by_report_and_prompt_ids(prompt_ids: List[int], report_id: int):
    logger.info(f"Getting similarities from database for report id {report_id} and prompts {prompt_ids}")
        
    placeholders = ', '.join(['%s'] * len(prompt_ids))
    
    query = f"""
        SELECT $columns$
        FROM similarities
        WHERE is_deleted = 0
        AND report_id = %s
        AND prompt_id IN ({placeholders})
    """
    
    return Similarity.execute_select_query(query, (report_id, *prompt_ids))

def generate_similarities(prompts: List[Prompt], report: Report):
    
    prompts_to_generate_embeddings_for = [prompt for prompt in prompts if prompt.embedding is None]
    if len(prompts_to_generate_embeddings_for) > 0:
        prompt_ids_to_generate_embeddings_for = [prompt.id for prompt in prompts_to_generate_embeddings_for]
        prompt_names_to_generate_embeddings_for = "\n - ".join([prompt.name for prompt in prompts_to_generate_embeddings_for])
        
        logger.info(f'Prompt Search Embedding is empty for: \n - {prompt_names_to_generate_embeddings_for}\n Generating and committing to database.')
        
        unModifiedPrompts = [prompt for prompt in prompts if prompt.id not in prompt_ids_to_generate_embeddings_for]
        modifiedPrompts = PromptsService.generate_and_save_prompt_embeddings(prompts_to_generate_embeddings_for)
        prompts = unModifiedPrompts + modifiedPrompts
    
    with get_db_connection() as connection:
        if connection is None:
            logger.error("Couldn't establish database connection")
            return []
        
        try:
            cursor = connection.cursor()
            connection.start_transaction()
            for prompt in prompts:
                if prompt is not None:
                    logger.info(f"Generating similarities for prompt: {prompt.name}.")
                    
                cursor.execute(f"CALL _delete_similarities_by_report_and_prompt(%s, %s);", (report.id, prompt.id))
                cursor.execute(f"CALL _generate_similarities_by_report_and_prompt(%s, %s, %s);", (report.id, prompt.id, 10))
                _generate_semantic_similarities(prompt, report)
            
            connection.commit()
        except Exception as e:
            logger.error(f"Failed to generate similarities: {e}")
            connection.rollback()
        finally:
            cursor.close()
            
def _generate_semantic_similarities(prompt: Prompt, report: Report):
    search = SearchService()
    results = search.query(prompt.search_prompt, size=5)
    similarities = [Similarity(report_id=report.id, prompt_id=prompt.id, block_id=res["blockId"], relatedness=-1) for res in results]
    Similarity.saveAll(similarities)