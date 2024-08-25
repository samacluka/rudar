from flask import Flask, g
from flask_cors import CORS
from app.config.config import Config, config_by_name
from app.config.database import db
from app.routes import register_routes

def create_app():
    print("Creating Flask app...") 
    
    app = Flask(__name__)
    
    app.config.from_object(config_by_name[Config.ENVIRONMENT])
    
    db.init_app(app)
    
    CORS(app)

    register_routes(app)

    @app.before_request
    def before_request():
        g.db_session = db.session

    @app.teardown_request
    def teardown_request(exception=None):
        session = g.pop('db_session', None)
        if session is not None:
            try:
                if exception is None:
                    session.commit()
                else:
                    session.rollback()
            finally:
                db.session.remove()

    return app
