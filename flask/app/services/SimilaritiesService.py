import logging
logger = logging.getLogger(__name__)

from typing import List
import pandas as pd

from app.models import Block, Prompt, Similarity, Report
from app.services.PromptsService import PromptsService
from app.services.EmbeddingService import get_top_search_results

from app.utils.db_util import get_db_connection

def get_similarities_by_report_and_prompt_ids(prompt_ids: List[int], report_id: int):
    logger.info(f"Getting similarities from database for report id {report_id} and prompts {prompt_ids}")
    
    connection = get_db_connection()
    if connection is None:
        logger.error("Couldn't establish database connection")
        return []

    try:
        cursor = connection.cursor(dictionary=True)
        columns = Similarity.get_columns()
        column_names = ', '.join(columns.values())
        placeholders = ', '.join(['%s'] * len(prompt_ids))
        field_map = {v: k for k, v in columns.items()}
        similarities = []
        
        query = f"""
            SELECT {column_names} 
            FROM similarities
            WHERE deleted_at IS NULL
            AND report_id = %s
            AND prompt_id IN ({placeholders})
        """
        cursor.execute(query, (report_id, *prompt_ids))
        rows = cursor.fetchall()
        similarities.extend(Similarity(**{field_map[col]: val for col, val in row.items()}) for row in rows)
        return similarities
    except Exception as e:
        connection.rollback()
        logger.error(f"An error occured while getting by report and prompt ids from table similarities: {e}")
        return None
    finally:
        cursor.close()
        connection.close()

def generate_similarities(blocks: List[Block], prompts: List[Prompt], report: Report):
    blockDict = [
        {'id': block.id, 'embedding': block.embedding}
        for block in blocks
    ]
    
    blockDf = pd.DataFrame(blockDict)
    
    prompts_to_generate_embeddings_for = [prompt for prompt in prompts if prompt.search_embedding is None]
    prompt_ids_to_generate_embeddings_for = [prompt.id for prompt in prompts_to_generate_embeddings_for]
    if len(prompts_to_generate_embeddings_for) > 0:
        logger.info(f'Prompt Search Embedding is empty for {prompt_ids_to_generate_embeddings_for}. Generating and committing to database.')
        unModifiedPrompts = [prompt for prompt in prompts if prompt.id not in prompt_ids_to_generate_embeddings_for]
        modifiedPrompts = PromptsService.generate_and_save_prompt_embeddings(prompts_to_generate_embeddings_for)
        prompts = unModifiedPrompts + modifiedPrompts
    
    similarities: List[Similarity] = []
    for prompt in prompts:
        results = get_top_search_results(prompt.search_embedding, blockDf, top_n=10, embeddingColumn='embedding')
        for result in results:
            similarities.append(
                Similarity(
                    report_id=report.id,
                    block_id=result['id'],
                    prompt_id=prompt.id,
                    relatedness=result['relatedness']
                )
            )
    
    return similarities
    