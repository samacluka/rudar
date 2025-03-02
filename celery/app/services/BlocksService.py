import logging
logger = logging.getLogger(__name__)

from typing import List
import time
import numpy as np

from app.models import Block, Report, Task
from app.services.PDFService.PDFService import get_blocks_by_report
from app.services.EmbeddingService import generate_embeddings

class BlocksService:
    
    @staticmethod
    def get_blocks_by_report_id(report_id: int):
        logger.info(f"Getting blocks for report {report_id}")
        
        query = f"""
            SELECT $columns$
            FROM $table_name$
            WHERE is_deleted = 0 AND report_id = %s
            LIMIT $limit$
            OFFSET $offset$
        """
        
        return Block.execute_select_query_in_batches(query, (report_id,))
    
    @staticmethod
    def generate_and_add_embeddings(task: Task, blocks: List[Block]) -> List[Block]:
        try:
            start_time = time.time()
            
            texts = [block.text for block in blocks]
            embeddings = generate_embeddings(texts)
            for block, embedding in zip(blocks, embeddings):
                block.embedding = embedding
                
            minutes, seconds = divmod(time.time() - start_time, 60)
            logger.info(f'Embedding generation took {int(minutes)} minutes and {seconds:.6f} seconds')
        except Exception as e:
            logger.error(f"Failed to generate embeddings: {e}")
            task.save_error_note(f"Failed to generate embeddings: {e}")
            return []
        
        return blocks

    @staticmethod
    def extract_blocks(report: Report) -> List[Block]:
        logger.info(f'Extracting blocks from {report.name}')
        return get_blocks_by_report(report)
        