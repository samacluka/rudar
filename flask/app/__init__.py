from flask import Flask
from .config import Config, config_by_environment
from .database import db, init_db_session, get_db_session, remove_db_session
from app.services import RabbitMQService

def dump_config(app):
    if Config.ENVIRONMENT == 'dev':
        for key, value in app.config.items():
            print(f"{key} = {value}")

def create_app():
    print("Creating Flask app...") 
    
    app = Flask(__name__)
    
    app.config.from_object(config_by_environment[Config.ENVIRONMENT])
    dump_config(app)
    
    db.init_app(app)
    
    with app.app_context():
        init_db_session()
    
    app.rabbitmq_service = RabbitMQService(app)
    
    app.teardown_appcontext(remove_db_session)

    return app
