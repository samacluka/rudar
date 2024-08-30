#!/usr/bin/env python

from dotenv import load_dotenv
load_dotenv(verbose=True)

from app import create_app, get_db_session, remove_db_session
from app.services.RabbitMQService import callback

def background_callback(ch, method, properties, body):
    from flask import current_app
    with current_app.app_context():
        session = get_db_session()
        print("Accessing db_session in background_callback:", session)
        try:    
            callback(ch, method, properties, body)
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error occurred: {e}")
        finally:
            remove_db_session()

app = create_app()
with app.app_context():
    try:
        app.rabbitmq_service.consume_messages(background_callback)
    except KeyboardInterrupt:
        print('Stopped by user')
