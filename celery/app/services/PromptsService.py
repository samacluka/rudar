import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings

class PromptsService:

    @staticmethod
    def get_unverified_prompts(report_id, prompt_ids=None, offset=0, limit=100):
        logger.info(f"Getting unverified prompts for report {report_id}" + (f" | prompts {prompt_ids}" if prompt_ids is not None else "") + f" | offset: {offset}, limit: {limit}")
    
        query = """
            SELECT *
            FROM (
                SELECT
                    p.id,
                    p.deleted_at,
                    p.name,
                    p.search_prompt,
                    p.llm_prompt,
                    p.order_number,
                    IF(
                        EXISTS (
                            SELECT 1 
                            FROM answers a 
                            WHERE a.prompt_id = p.id 
                            AND a.report_id = %s 
                            AND a.is_deleted = 0 
                            AND a.verified = 1
                        ),
                        1,
                        IF(
                            EXISTS (
                                SELECT 1 
                                FROM report_parameters rp 
                                WHERE rp.prompt_id = p.id 
                                AND rp.report_id = %s 
                                AND rp.is_deleted = 0
                            ),
                            IF(
                                NOT EXISTS (
                                    SELECT 1 
                                    FROM report_parameters rp 
                                    WHERE rp.prompt_id = p.id 
                                    AND rp.report_id = %s 
                                    AND rp.is_deleted = 0 
                                    AND rp.verified != 1
                                ), 
                                1, 
                                0
                            ),
                            0
                        )
                    ) AS all_verified
                FROM prompts p 
                WHERE p.is_deleted = 0
                    $where_cond$
            ) AS sq
            WHERE NOT(sq.all_verified)
            LIMIT %s
            OFFSET %s
        """

        params = [report_id] * 3

        if prompt_ids:
            placeholders = ', '.join(['%s'] * len(prompt_ids))
            query = query.replace("$where_cond$", f"AND p.id IN ({placeholders})")
            params.extend(prompt_ids)
        else:
            query = query.replace("$where_cond$", "")
            
        params.append(limit)
        params.append(offset)

        return Prompt.execute_select_query(query, params)
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:       
        if len(prompts) == 0:
            return []
        
        logger.info(f"Generate prompt embeddings for {len(prompts)} prompt(s)")
        
        texts = [prompt.search_prompt for prompt in prompts]
        embeddings = generate_embeddings(texts)
        for prompt, embedding in zip(prompts, embeddings):
            prompt.embedding = embedding
        
        return Prompt.saveAll( prompts )
        