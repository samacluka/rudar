from flask import Flask
from .config import Config, config_by_environment
from .rabbit_mq_connector import RabbitMQConnector

def dump_config(app):
    if Config.ENVIRONMENT == 'dev':
        for key, value in app.config.items():
            print(f"{key} = {value}")

def create_app():
    print("Creating Flask app...") 
    
    app = Flask(__name__)
    
    app.config.from_object(config_by_environment[Config.ENVIRONMENT])
    dump_config(app)
    
    app.rabbitmq = RabbitMQConnector(app)
    
    app.teardown_appcontext(app.rabbitmq.teardown)

    return app
