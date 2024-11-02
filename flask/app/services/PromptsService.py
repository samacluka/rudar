import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings
from app.utils.db_util import get_db_connection

class PromptsService:

    @staticmethod
    def get_prompts_with_verified_flags(report_id, prompt_ids=None):
        logger.info(f"Getting verified prompts for report {report_id}" + (f" | prompts [{prompt_ids}]" if prompt_ids is not None else ""))
        
        connection = get_db_connection()
        if connection is None:
            return []
        
        try:
            sql = """
                SELECT 
                    p.*,
                    IF(
                        EXISTS (
                            SELECT 1 
                            FROM answers a 
                            WHERE a.prompt_id = p.id 
                            AND a.report_id = %s 
                            AND a.deleted_at IS NULL 
                            AND a.verified = 1
                        ),
                        1,
                        IF(
                            EXISTS (
                                SELECT 1 
                                FROM report_parameters rp 
                                WHERE rp.prompt_id = p.id 
                                AND rp.report_id = %s 
                                AND rp.deleted_at IS NULL
                            ),
                            IF(
                                NOT EXISTS (
                                    SELECT 1 
                                    FROM report_parameters rp 
                                    WHERE rp.prompt_id = p.id 
                                    AND rp.report_id = %s 
                                    AND rp.deleted_at IS NULL 
                                    AND rp.verified != 1
                                ), 
                                1, 
                                0
                            ),
                            0
                        )
                    ) AS all_verified
                FROM prompts p 
                WHERE p.deleted_at IS NULL
            """

            params = [report_id] * 3

            if prompt_ids:
                placeholders = ', '.join(['%s'] * len(prompt_ids))
                sql += f" AND p.id IN ({placeholders})"
                params.extend(prompt_ids)

            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, params)
            results = cursor.fetchall()

            prompts = Prompt.from_mysql_dict_list(results)
            verified = {prompt['id']: prompt['all_verified'] for prompt in results}
            for prompt in prompts:
                prompt.all_verified = verified.get(prompt.id, False)
                
            return prompts
        except Exception as e:
            logger.error(f"Error fetching prompts with unverified derivatives: {type(e).__name__}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:       
        if len(prompts) == 0:
            return []
        
        logger.error(f"Generate prompt embeddings for {len(prompts)} prompt(s)")
        
        promptsDf = Prompt.to_dataframe(prompts)
        promptsDf['search_embedding'] = generate_embeddings(promptsDf['search_prompt'])
        return Prompt.saveAll( Prompt.from_dataframe(promptsDf) )
        