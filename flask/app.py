#!/usr/bin/env python

from dotenv import load_dotenv
load_dotenv(verbose=True)

from app import create_app
from app.rabbit_mq_connector import callback

app = create_app()

def run_app():
    with app.app_context():
        try:
            app.rabbitmq.consume_messages(callback)
        except KeyboardInterrupt:
            print('Stopped by user')
            
if __name__ == "__main__":
    run_app()
