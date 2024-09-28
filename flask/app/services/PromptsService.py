import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings
from app.utils.db_util import get_db_connection

class PromptsService:

    @staticmethod
    def get_prompts_with_unverified_outputs(report_id: int, prompt_ids: List[int]=None) -> List[Prompt]:
        connection = get_db_connection()
        if connection is None:
            return []
        
        try:
            sql = """
                SELECT p.*
                FROM prompts p 
                WHERE NOT (EXISTS (SELECT 1 FROM answers a WHERE a.prompt_id = p.id AND a.report_id = %s AND a.deleted_at IS NULL AND a.verified = 1)
                OR EXISTS (SELECT 1 FROM report_parameters rp WHERE rp.prompt_id = p.id AND rp.report_id = %s AND rp.deleted_at IS NULL AND rp.verified = 1))
            """

            params = [report_id, report_id]

            if prompt_ids is not None and len(prompt_ids) != 0:
                placeholders = ', '.join(['%s'] * len(prompt_ids))
                sql += f" AND p.id IN ({placeholders})"
                params.extend(prompt_ids)

            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, params)
            results = cursor.fetchall()

            return Prompt.from_mysql_dict_list(results)
        except Exception as e:
            logger.error(f"Error fetching prompts with unverified derivatives: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:
        if len(prompts) == 0:
            return []
        
        promptsDf = Prompt.to_dataframe(prompts)
        promptsDf['search_embedding'] = generate_embeddings(promptsDf['search_prompt'])
        return Prompt.saveAll( Prompt.from_dataframe(promptsDf) )
        