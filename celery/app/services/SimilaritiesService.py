import logging
logger = logging.getLogger(__name__)

from typing import List

from app.models import Prompt, Similarity, Report, Block
from app.services.PromptsService import PromptsService
from app.services.SearchService import SearchService

from app.utils.db_util import get_db_connection
from app.config import Config

def get_similarities_by_report_and_prompt_ids(report_id: int, prompt_ids: List[int]):
    logger.info(f"Getting similarities from database for report id {report_id} and prompts {prompt_ids}")
        
    placeholders = ', '.join(['%s'] * len(prompt_ids))
    
    query = f"""
        SELECT 
            s.id,
            s.report_id,
            s.block_id,
            s.prompt_id,
            b.text
        FROM similarities s
        LEFT JOIN blocks b ON s.block_id = b.id
        WHERE NOT(s.is_deleted)
        AND s.report_id = %s
        AND s.prompt_id IN ({placeholders})
    """
    
    with get_db_connection() as connection:
        if not connection:
            raise ConnectionError("Failed to connect to the database.")
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, (report_id, *prompt_ids))
            results = cursor.fetchall()
            
            retVal = []
            for result in results:
                block = Block(id=result["block_id"], report_id=result["report_id"], text=result["text"])
                similarity = Similarity(id=result["id"], report_id=result["report_id"], block_id=result["block_id"], prompt_id=result["prompt_id"])
                similarity.block = block
                retVal.append(similarity)
                
            return retVal
        except Exception as e:
            logger.error(f"Error executing query: {e}")
            return []
        finally:
            cursor.close()

def generate_similarities(prompts: List[Prompt], report: Report):    
    # Order is import .saveAll calls _delete_similarities_by_report_and_prompt stored proc
    for prompt in prompts:
        _generate_semantic_similarities(prompt, report)
        
    _generate_embedding_similarities(prompts, report)
    

def _ensure_prompts_have_enbeddings(prompts: List[Prompt]) -> List[Prompt]:
    prompts_to_generate_embeddings_for = [prompt for prompt in prompts if prompt.embedding is None]
    if len(prompts_to_generate_embeddings_for) > 0:
        prompt_ids_to_generate_embeddings_for = [prompt.id for prompt in prompts_to_generate_embeddings_for]
        prompt_names_to_generate_embeddings_for = "\n - ".join([prompt.name for prompt in prompts_to_generate_embeddings_for])
        
        logger.info(f'Prompt Search Embedding is empty for: \n - {prompt_names_to_generate_embeddings_for}\n Generating and committing to database.')
        
        unModifiedPrompts = [prompt for prompt in prompts if prompt.id not in prompt_ids_to_generate_embeddings_for]
        modifiedPrompts = PromptsService.generate_and_save_prompt_embeddings(prompts_to_generate_embeddings_for)
        prompts = unModifiedPrompts + modifiedPrompts
        
    return prompts

def _generate_embedding_similarities(prompts: List[Prompt], report: Report):
    if not Config.TOP_N_SIMILARITIES or Config.TOP_N_SIMILARITIES < 1:
        return
    
    prompts = _ensure_prompts_have_enbeddings(prompts)
    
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
                
                cursor.execute(f"CALL _generate_similarities_by_report_and_prompt(%s, %s, %s);", (report.id, prompt.id, Config.TOP_N_SIMILARITIES))
            
            connection.commit()
        except Exception as e:
            logger.error(f"Failed to generate similarities: {e}")
            connection.rollback()
        finally:
            cursor.close()

def _generate_semantic_similarities(prompt: Prompt, report: Report):
    if not Config.TOP_N_SEMANTIC or Config.TOP_N_SEMANTIC < 1:
        return
    
    search = SearchService()
    results = search.query(prompt.search_prompt, size=Config.TOP_N_SEMANTIC)
    if results and results["listData"]:
        similarities = [Similarity(report_id=report.id, prompt_id=prompt.id, block_id=res["blockId"], relatedness=-1) for res in results["listData"]]
        Similarity.saveAll(similarities)