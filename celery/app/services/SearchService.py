import logging
logger = logging.getLogger(__name__)

import requests

from app.utils.url_util import get_spring_url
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
    def query(search_term, page=0, size=10):
        try:
            base_url = get_spring_url()
            url = f"{base_url}/api/search/query"
            params = { "q": search_term, "page": page, "size": size }
            headers = { "X-API-KEY": Config.SPRING_API_KEY }
            response = requests.get(url, params=params, headers=headers)
            return response.json()
        except Exception as e:
            logger.error(f"Query failed: {str(e)}")
            return []