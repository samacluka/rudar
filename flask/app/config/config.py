import os

class Config:
    ENVIRONMENT                     = os.getenv('ENVIRONMENT', 'dev')
    
    FLASK_HOST                      = os.getenv("FLASK_HOST")
    FLASK_PORT                      = os.getenv("FLASK_PORT")
    
    EMBEDDING_MODEL                 = os.getenv('EMBEDDING_MODEL', 'avsolatorio/GIST-large-Embedding-v0')
    OPENAI_API_KEY                  = os.getenv('OPENAI_API_KEY')
    LLM_STANDARD_MODEL              = os.getenv('LLM_STANDARD_MODEL', 'gpt-3.5-turbo')
    LLM_STRUCTURED_OUTPUT_MODEL     = os.getenv('LLM_STRUCTURED_OUTPUT_MODEL', 'gpt-4o-mini')
    
    MYSQL_HOST                      = os.getenv('MYSQL_HOST')
    MYSQL_PORT                      = os.getenv('MYSQL_PORT')
    MYSQL_DATABASE                  = os.getenv('MYSQL_DATABASE')
    MYSQL_USER                      = os.getenv('MYSQL_USER')
    MYSQL_PASSWORD                  = os.getenv('MYSQL_PASSWORD')
    
    SECRET_KEY                      = os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI         = f'mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}'
    SQLALCHEMY_TRACK_MODIFICATIONS  = False
    
    PDF_DIRECTORY                   = os.getenv('PDF_DIRECTORY')
    FILE_STORAGE_TYPE               = os.getenv('FILE_STORAGE_TYPE', 'local')
    AZURE_CONNECTION_STRING         = os.getenv('AZURE_CONNECTION_STRING')
    AZURE_CONTAINER_NAME            = os.getenv('AZURE_CONTAINER_NAME')
    
class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_ECHO = True

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'jdbc:mysql://localhost:3306/mine?autoReconnect=true'

class ProductionConfig(Config):
    print(Config.FLASK_HOST)
    print(Config.FLASK_PORT)
    print(Config.SQLALCHEMY_DATABASE_URI)
    DEBUG = False
    SQLALCHEMY_ECHO = False


config_by_name = {
    'dev': DevelopmentConfig,
    'tst': TestingConfig,
    'prod': ProductionConfig
}