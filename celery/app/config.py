import os

class Config:
    ENVIRONMENT                         = os.getenv('ENVIRONMENT', 'dev')
    SECRET_KEY                          = os.getenv('SECRET_KEY')
    
    CHUNKING_STRATEGY                   = os.getenv('CHUNKING_STRATEGY', 'NATURAL')
    OVERLAP_SENTENCES                   = int(os.getenv('OVERLAP_SENTENCES', 2))
    NLP_MAX_LENGTH                      = int(os.getenv('NLP_MAX_LENGTH', 2_000_000))
    
    EMBEDDING_MODEL                     = os.getenv('EMBEDDING_MODEL', 'avsolatorio/GIST-large-Embedding-v0')
    OPENAI_API_KEY                      = os.getenv('OPENAI_API_KEY')
    DEEPSEEK_API_KEY                    = os.getenv('DEEPSEEK_API_KEY')
    
    MYSQL_HOST                          = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_PORT                          = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_DATABASE                      = os.getenv('MYSQL_DATABASE', 'rudar')
    MYSQL_USER                          = os.getenv('MYSQL_USER')
    MYSQL_PASSWORD                      = os.getenv('MYSQL_PASSWORD')
    
    NLTK_DIRECTORY                      = os.getenv('NLTK_DIRECTORY', '/usr/share/nltk_data'.replace("/", os.path.sep))
    FILE_STORAGE_LOCATION               = os.getenv('FILE_STORAGE_LOCATION', '/data/pdfs'.replace("/", os.path.sep)) + (os.path.sep + 'celery' if ENVIRONMENT == 'dev' else '')
    
    CELERY_WORKER_NAME                  = os.getenv('CELERY_WORKER_NAME', "").replace(" ", "")
    IS_DEFAULT_WORKER                   = os.getenv("IS_DEFAULT_WORKER", "FALSE").upper() == "TRUE"
    
    RABBITMQ_HOST                       = os.getenv('RABBITMQ_HOST', 'localhost')
    RABBITMQ_PORT                       = int(os.getenv('RABBITMQ_PORT', 5672))
    RABBITMQ_USERNAME                   = os.getenv('RABBITMQ_DEFAULT_USER', 'guest')
    RABBITMQ_PASSWORD                   = os.getenv('RABBITMQ_DEFAULT_PASS', 'guest')
    RABBITMQ_VHOST                      = os.getenv('RABBITMQ_VHOST', '/')
    RABBITMQ_HEARTBEAT                  = int(os.getenv('RABBITMQ_HEARTBEAT', 300))
    RABBITMQ_CONNECTION_TIMEOUT         = int(os.getenv('RABBITMQ_CONNECTION_TIMEOUT', 1800))
    
    SPRING_HOST                         = os.getenv('SPRING_HOST', 'localhost')
    SPRING_PORT                         = int(os.getenv('SPRING_PORT', 8080))
    SPRING_API_KEY                      = os.getenv('SPRING_API_KEY')
    
    TOP_N_SIMANTIC                      = int(os.getenv('TOP_N_SIMANTIC', 5))
    TOP_N_SEARCH                        = int(os.getenv('TOP_N_SEARCH', 5))
    
    ALLOW_STEP_REPORT_DISSECTION        = os.getenv("ALLOW_STEP_REPORT_DISSECTION", "FALSE").upper() == "TRUE"
    ALLOW_STEP_EMBEDDING_GENERATION     = os.getenv("ALLOW_STEP_EMBEDDING_GENERATION", "FALSE").upper() == "TRUE"
    ALLOW_STEP_ANSWERS_EXTRACTION       = os.getenv("ALLOW_STEP_ANSWERS_EXTRACTION", "FALSE").upper() == "TRUE"
    ALLOW_STEP_EXPRESSION_EVALUATION    = os.getenv("ALLOW_STEP_EXPRESSION_EVALUATION", "FALSE").upper() == "TRUE"