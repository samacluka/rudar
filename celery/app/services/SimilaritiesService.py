import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models import Similarity, Block
from app.utils.db_util import get_db_connection

class SimilaritiesService:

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
