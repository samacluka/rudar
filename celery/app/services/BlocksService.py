import logging
logger = logging.getLogger(__name__)

from typing import List
import time

from app.models import Block, Task
from app.services.EmbeddingService import generate_embeddings

class BlocksService:
    
    @staticmethod
    def all_blocks_have_embedding(report_id: int) -> bool:
        query = """
            SELECT COUNT(*) AS num_blocks_without_embedding
            FROM blocks
            WHERE report_id = %s 
            AND NOT(is_deleted)
            AND embedding_768 IS NULL 
            AND embedding_1024 IS NULL 
            AND embedding_4096 IS NULL
        """
        
        cnt = Block.execute_select_query(query, (report_id,), True)
        if cnt is None or len(cnt) <= 0:
            raise ValueError("all_blocks_have_embedding query execution failed")
        
        return cnt[0].get("num_blocks_without_embedding", 0) == 0
    
    @staticmethod
    def get_blocks_by_report_id(report_id: int, limit: 100, offset: 0):
        logger.info(f"Getting blocks for report {report_id} | limit: {limit}, offset: {offset}")
        
        query = f"""
            SELECT $columns$
            FROM blocks
            WHERE report_id = %s AND NOT(is_deleted)
            LIMIT %s
            OFFSET %s
        """
        
        return Block.execute_select_query(query, (report_id, limit, offset))
    
    @staticmethod
    def generate_and_save_embeddings(task: Task, blocks: List[Block]) -> bool:
        try:
            start_time = time.time()
            
            texts = [block.text for block in blocks]
            embeddings = generate_embeddings(texts)
            for block, embedding in zip(blocks, embeddings):
                block.embedding = embedding
                
            Block.saveAll( blocks )
            
            minutes, seconds = divmod(time.time() - start_time, 60)
            logger.info(f'Embedding generation took {int(minutes)} minutes and {seconds:.6f} seconds')
            return all(block.embedding is not None for block in blocks)
        except Exception as e:
            logger.error(f"Failed to generate embeddings: {e}")
            task.save_error_note(f"Failed to generate embeddings: {e}")
            return False
