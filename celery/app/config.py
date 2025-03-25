import os

class Config:
    ENVIRONMENT                     = os.getenv('ENVIRONMENT', 'dev')
    SECRET_KEY                      = os.getenv('SECRET_KEY')
    
    CHUNKING_STRATEGY               = os.getenv('CHUNKING_STRATEGY', 'NATURAL')
    OVERLAP_SENTENCES               = int(os.getenv('OVERLAP_SENTENCES', 2))
    NLP_MAX_LENGTH                  = int(os.getenv('NLP_MAX_LENGTH', 2_000_000))
    
    EMBEDDING_MODEL                 = os.getenv('EMBEDDING_MODEL', 'avsolatorio/GIST-large-Embedding-v0')
    OPENAI_API_KEY                  = os.getenv('OPENAI_API_KEY')
    OPENAI_API_BASE_URL             = os.getenv('OPENAI_API_BASE_URL', 'https://api.openai.com/v1/')
    LLM_STANDARD_MODEL              = os.getenv('LLM_STANDARD_MODEL', 'gpt-3.5-turbo')
    LLM_STRUCTURED_OUTPUT_MODEL     = os.getenv('LLM_STRUCTURED_OUTPUT_MODEL', 'gpt-4o-mini')
    
    MYSQL_HOST                      = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_PORT                      = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_DATABASE                  = os.getenv('MYSQL_DATABASE', 'mine')
    MYSQL_USER                      = os.getenv('MYSQL_USER')
    MYSQL_PASSWORD                  = os.getenv('MYSQL_PASSWORD')
    
    NLTK_DIRECTORY                  = os.getenv('NLTK_DIRECTORY', '/usr/share/nltk_data')
    FILE_STORAGE_LOCATION           = os.getenv('FILE_STORAGE_LOCATION', '/data/pdfs')
    
    CELERY_WORKER_NAME              = os.getenv('CELERY_WORKER_NAME', "").replace(" ", "")
    IS_DEFAULT_WORKER               = os.getenv("IS_DEFAULT_WORKER", "FALSE").upper() == "TRUE"
    
    RABBITMQ_HOST                   = os.getenv('RABBITMQ_HOST', 'localhost')
    RABBITMQ_PORT                   = int(os.getenv('RABBITMQ_PORT', 5672))
    RABBITMQ_USERNAME               = os.getenv('RABBITMQ_DEFAULT_USER', 'guest')
    RABBITMQ_PASSWORD               = os.getenv('RABBITMQ_DEFAULT_PASS', 'guest')
    RABBITMQ_VHOST                  = os.getenv('RABBITMQ_VHOST', '/')
    RABBITMQ_HEARTBEAT              = int(os.getenv('RABBITMQ_HEARTBEAT', 300))
    RABBITMQ_CONNECTION_TIMEOUT     = int(os.getenv('RABBITMQ_CONNECTION_TIMEOUT', 1800))
    
    SOLR_HOST                       = os.getenv('SOLR_HOST', 'localhost')
    SOLR_PORT                       = int(os.getenv('SOLR_PORT', 8983))
    SOLR_CORE                       = os.getenv('SOLR_CORE', "rudar_core")
    
    TIKA_HOST                       = os.getenv('TIKA_HOST', 'localhost')
    TIKA_PORT                       = int(os.getenv('TIKA_PORT', 9998))
    
    ALLOW_STEP_1                    = os.getenv("ALLOW_STEP_1", "FALSE").upper() == "TRUE"
    ALLOW_STEP_2                    = os.getenv("ALLOW_STEP_2", "FALSE").upper() == "TRUE"
    ALLOW_STEP_3                    = os.getenv("ALLOW_STEP_3", "FALSE").upper() == "TRUE"
    ALLOW_STEP_4                    = os.getenv("ALLOW_STEP_4", "FALSE").upper() == "TRUE"
    ALLOW_STEP_5                    = os.getenv("ALLOW_STEP_5", "FALSE").upper() == "TRUE"