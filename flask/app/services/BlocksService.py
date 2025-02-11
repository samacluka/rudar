import logging
logger = logging.getLogger(__name__)

from typing import List
import time
import numpy as np

from app.models import Block, Report, Task
from app.services.PDFService.PDFService import get_blocks_by_report
from app.services.EmbeddingService import generate_embeddings
from app.utils.db_util import get_db_connection

class BlocksService:
    
    @staticmethod
    def get_blocks_by_report_id(report_id: int):
        logger.info(f"Getting blocks for report {report_id}")
                  
        connection = get_db_connection()
        if connection is None:
            logger.error("Couldn't establish database connection")
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            columns = Block.get_columns()
            column_names = ', '.join(columns.values())
            field_map = {v: k for k, v in columns.items()}
            all_instances = []
            
            offset = 0
            rows = [{}]
            while rows:
                query = f"""
                    SELECT {column_names}
                    FROM {Block.__tablename__}
                    WHERE deleted_at IS NULL AND report_id = %s
                    LIMIT {Block._batch_size}
                    OFFSET {offset}
                """
                cursor.execute(query, (report_id,))
                rows = cursor.fetchall()
                all_instances.extend(Block(**{field_map[col]: val for col, val in row.items()}) for row in rows)
                offset += Block._batch_size
            
            return all_instances
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while getting all from table {Block.__tablename__}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    @staticmethod
    def generate_and_add_embeddings(task: Task, blocks: List[Block]) -> List[Block]:
        blocksDf = Block.to_dataframe(blocks)
        
        try:
            start_time = time.time()
            blocksDf['embedding'] = generate_embeddings(blocksDf['text'])
            minutes, seconds = divmod(time.time() - start_time, 60)
            logger.info(f'Embedding generation took {int(minutes)} minutes and {seconds:.6f} seconds')
        except Exception as e:
            logger.error(f"Failed to generate embeddings: {e}")
            logger.error(f"Blocks: {blocksDf}")
            task.save_error_note(f"Failed to generate embeddings: {e}")
            return []
        
        blocksDf = blocksDf.replace({np.nan: None}) # convert any NaN cells to None cells 
        return Block.from_dataframe(blocksDf)

    @staticmethod
    def extract_blocks(report: Report) -> List[Block]:
        logger.info(f'Extracting blocks from {report.name}')
        return get_blocks_by_report(report)
        