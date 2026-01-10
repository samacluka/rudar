import logging
logger = logging.getLogger(__name__)

import requests

from app.models import Similarity, Block
from app.services.EmbeddingService import generate_embeddings
from app.utils.url_util import get_spring_url
from app.utils.db_util import get_db_connection
from app.config import Config

class SearchService:

    @staticmethod
    def index_pdf(report_id):
        try:
            base_url = get_spring_url()
            url = f"{base_url}/api/search/index/{report_id}"
            headers = { "X-API-KEY": Config.SPRING_API_KEY }
            response = requests.post(url, headers=headers)
            
            if response.status_code == 200:
                logger.info(f"Successfully initiated indexer for report {report_id}")
                return True
            else:
                logger.error(f"Indexing failed: {response.text}")
                return False
        except Exception as e:
            logger.error(f"Indexing failed: {str(e)}")
            return False

    @staticmethod
    def query(search_term, report_id, page=0, size=10):
        try:
            base_url = get_spring_url()
            url = f"{base_url}/api/search/query"
            params = { "q": search_term, "reportId": report_id, "page": page, "size": size }
            headers = { "X-API-KEY": Config.SPRING_API_KEY }
            response = requests.get(url, params=params, headers=headers)
            results = response.json()
            results = results["listData"] if "listData" in results else []
            return SearchService._map_to_similarities_list(results, report_id, False, False)
        except Exception as e:
            logger.error(f"Query failed: {e}")
            return []
        
    @staticmethod
    def vector(search_term, report_id, page=0, size=10):
        embeddings = generate_embeddings([search_term])
        if len(embeddings) != 1:
            return []
        
        with get_db_connection() as connection:
            if connection is None:
                logger.error("Couldn't establish database connection")
                return []
            
            try:
                sql = "CALL _find_new_similarities_by_report_and_text(%s, %s, %s, %s)"
                
                cursor = connection.cursor(dictionary=True)
                cursor.execute(sql, (report_id, str(embeddings[0]), page, size))
                results = cursor.fetchall() if cursor.with_rows else []
                SearchService._clear_cursor(cursor)                

                return SearchService._map_to_similarities_list(results, report_id)
            except Exception as e:
                logger.error(f"Error fetching vector search results: {e}")
                return []
            finally:
                cursor.close()

    @staticmethod
    def _clear_cursor(cursor):
        """
        THIS WHILE IS NECESSARY TO AVOID `mysql.connector.errors.OperationalError` 
        It makes sure the cursor is clear of result sets before closing the cursor and conection
        """
        try:
            while cursor.nextset():
                pass
        except Exception as e:
            print(str(e))
                
    @staticmethod
    def _map_to_similarities_list(results, report_id: int, snake_case: bool = True, has_relatedness: bool = True):
        if not results:
            return []
        
        similarities = []
        for result in results:
            block_id = result['block_id'] if snake_case else result["blockId"]
            relatedness = result['relatedness'] if has_relatedness else None
            s = Similarity(report_id=report_id, block_id=block_id, relatedness=relatedness)
            s.block = Block(id=block_id, report_id=report_id, text=result['text'])
            similarities.append(s)

        return similarities