import os

class Config:
    ENVIRONMENT                     = os.getenv('ENVIRONMENT', 'dev')
    
    EMBEDDING_MODE                  = os.getenv('EMBEDDING_MODE', 'classic')
    EMBEDDING_MODEL                 = os.getenv('EMBEDDING_MODEL', 'avsolatorio/GIST-large-Embedding-v0')
    OPENAI_API_KEY                  = os.getenv('OPENAI_API_KEY')
    LLM_STANDARD_MODEL              = os.getenv('LLM_STANDARD_MODEL', 'gpt-3.5-turbo')
    LLM_STRUCTURED_OUTPUT_MODEL     = os.getenv('LLM_STRUCTURED_OUTPUT_MODEL', 'gpt-4o-mini')
    
    MYSQL_HOST                      = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_PORT                      = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_DATABASE                  = os.getenv('MYSQL_DATABASE', 'mine')
    MYSQL_USER                      = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD                  = os.getenv('MYSQL_PASSWORD', '')
    
    SECRET_KEY                      = os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI         = f'mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}'
    SQLALCHEMY_TRACK_MODIFICATIONS  = False
    
    NLTK_DIRECTORY                  = os.getenv('NLTK_DIRECTORY')
    PDF_DIRECTORY                   = os.getenv('PDF_DIRECTORY')
    FILE_STORAGE_TYPE               = os.getenv('FILE_STORAGE_TYPE', 'local')
    AZURE_CONNECTION_STRING         = os.getenv('AZURE_CONNECTION_STRING')
    AZURE_CONTAINER_NAME            = os.getenv('AZURE_CONTAINER_NAME')
    
    RABBITMQ_HOST                   = os.getenv('RABBITMQ_HOST', 'localhost')
    RABBITMQ_PORT                   = int(os.getenv('RABBITMQ_PORT', 5672))
    RABBITMQ_USERNAME               = os.getenv('RABBITMQ_USERNAME', 'guest')
    RABBITMQ_PASSWORD               = os.getenv('RABBITMQ_PASSWORD', 'guest')
    RABBITMQ_HEARTBEAT              = int(os.getenv('RABBITMQ_HEARTBEAT', 120))
    RABBITMQ_QUEUE                  = os.getenv('RABBITMQ_QUEUE', 'to_flask')
    
class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_ECHO = True

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'jdbc:mysql://localhost:3306/mine?autoReconnect=true'

class ProductionConfig(Config):
    DEBUG = False
    SQLALCHEMY_ECHO = False


config_by_environment = {
    'dev': DevelopmentConfig,
    'tst': TestingConfig,
    'prod': ProductionConfig
}