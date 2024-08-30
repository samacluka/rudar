from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import scoped_session, sessionmaker
from flask import current_app, g

db = SQLAlchemy()

def init_db_session():
    if not hasattr(current_app, 'session_factory'):
        print("Initializing DB session...")
        session_factory = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=db.engine))
        current_app.session_factory = session_factory
        print("DB session initialized:", current_app.session_factory)
    else:
        print("DB session already initialized:", current_app.session_factory)

def get_db_session():
    return current_app.session_factory()

def remove_db_session(exception=None):
    if current_app.session_factory is not None:
        current_app.session_factory.remove()
