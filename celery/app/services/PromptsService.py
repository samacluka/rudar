import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.Prompt import Prompt
from app.services.EmbeddingService import generate_embeddings

class PromptsService:

    @staticmethod
    def get_prompts_with_verified_flags(report_id, prompt_ids=None):
        logger.info(f"Getting verified prompts for report {report_id}" + (f" | prompts {prompt_ids}" if prompt_ids is not None else ""))
    
        query = """
            SELECT 
                p.id,
                p.deleted_at,
                p.name,
                p.search_prompt,
                p.llm_prompt,
                VEC_ToText(p.embedding_768) AS embedding_768,
                VEC_ToText(p.embedding_1024) AS embedding_1024,
                VEC_ToText(p.embedding_4096) AS embedding_4096,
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
        """

        params = [report_id] * 3

        if prompt_ids:
            placeholders = ', '.join(['%s'] * len(prompt_ids))
            query += f" AND p.id IN ({placeholders})"
            params.extend(prompt_ids)

        results = Prompt.execute_select_query(query, params, True)
        prompts = Prompt.from_mysql_dict_list(results)
        verified = {prompt['id']: prompt['all_verified'] for prompt in results}
        for prompt in prompts:
            prompt.all_verified = verified.get(prompt.id, False)
            
        return prompts
    
    @staticmethod
    def generate_and_save_prompt_embeddings(prompts: List[Prompt]) -> List[Prompt]:       
        if len(prompts) == 0:
            return []
        
        logger.error(f"Generate prompt embeddings for {len(prompts)} prompt(s)")
        
        texts = [prompt.search_prompt for prompt in prompts]
        embeddings = generate_embeddings(texts)
        for prompt, embedding in zip(prompts, embeddings):
            prompt.embedding = embedding
        
        return Prompt.saveAll( prompts )
        