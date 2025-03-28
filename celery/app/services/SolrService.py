import logging
logger = logging.getLogger(__name__)

import pysolr
import requests
from functools import wraps
from time import time

# from app.utils.url_util import get_solr_url, get_tika_url
# from app.config import Config

##

import os
class CONFIG:
    SOLR_HOST = os.getenv('SOLR_HOST', 'localhost')
    SOLR_PORT = int(os.getenv('SOLR_PORT', 8983))
    SOLR_CORE = "rudar_core" # os.getenv('SOLR_CORE', "rudar_core")
    
Config = CONFIG()

def get_solr_url():
    protocol = "https" if Config.SOLR_PORT == 443 else "http"
    return f'{protocol}://{Config.SOLR_HOST}:{Config.SOLR_PORT}'

##

class ServiceHealth:
    def __init__(self, health_path=None):
        self.health_path = health_path
        self.last_down = 0
        self.circuit_breaker_time = 60  # 1 minute cooldown

    def is_available(self):
        if self.is_ready_to_retry():
            return False
        
        try:
            response = requests.get(f"{self.health_path}")
            return response.status_code == 200
        except requests.exceptions.RequestException:
            self.mark_as_down()
            return False
    
    def is_ready_to_retry(self):
        return (time() - self.last_down) < self.circuit_breaker_time
        
    def mark_as_down(self):
        self.last_down = time()

def fallback(method):
    @wraps(method)
    def wrapper(self, *args, **kwargs):
        try:
            return method(self, *args, **kwargs)
        except Exception as e:
            logger.warning(f"Service operation failed: {str(e)}")
            return None  # Or appropriate default value
    return wrapper

class SolrClient:
    def __init__(self):
        self.base_url = get_solr_url()
        self.is_enabled = bool(Config.SOLR_HOST) and bool(Config.SOLR_PORT)
        self.health = ServiceHealth(f"{self.base_url}/solr/admin/cores?action=STATUS&core={Config.SOLR_CORE}")
        
        self.solr = None
        if self.is_enabled:
            try:
                self.solr = pysolr.Solr(f'{self.base_url}/solr/{Config.SOLR_CORE}/', timeout=300, always_commit=True)
                self.solr.search("*:*")
            except Exception as e:
                logger.warning(f"Solr connection failed: {str(e)}")
                self.is_enabled = False

    @fallback
    def index_pdf(self, file_path):
        try:
            absolute_path = os.path.abspath(file_path)
            if not os.path.exists(absolute_path):
                logger.error(f"File does not exist: {absolute_path}")
                return False

            with open(absolute_path, 'rb') as file_obj:
                # Use raw parameter passing for multipart
                response = self.solr._send_request(
                    'post',
                    'update/extract',
                    files={'file': (os.path.basename(absolute_path), file_obj)},
                    headers={'Content-Type': 'multipart/form-data'},
                    body={
                        'literal.id': os.path.basename(file_path),
                        'commit': 'true',
                        'uprefix': 'meta_',
                        'fmap.content': 'content'
                    }
                )
                if response.status_code != 200:
                    logger.error(f"Upload failed: {response.text}")
                    return False

            return True
        except Exception as e:
            logger.error(f"Indexing failed: {str(e)}")
            return False

    @fallback
    def query(self, search_term):
        """Safe querying with fallback to empty results"""
        if not self.is_enabled or not self.health.is_available():
            logger.info("Solr query skipped (service unavailable)")
            return []
            
        try:
            return self.solr.search(search_term)
        except Exception as e:
            logger.error(f"Query failed: {str(e)}")
            self.health.mark_as_down()
            return []

if __name__ == '__main__':
    path = r"C:\Users\Luka\Documents\Repos\luka\mining\data\pdfs\BRCrepor_3.pdf"
    service = SolrClient()
    extracted = service.index_pdf(path)
    concentration = service.query("e")
    
    print("service.enable_solr", service.is_enabled)
    print("service.solr_base_url", service.base_url)
    print("service.solr_health.is_available()", service.health.is_available())
    print("extracted", extracted)
    for c in concentration:
        print("concentration", c)