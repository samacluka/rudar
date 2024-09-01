#!/usr/bin/env python

from dotenv import load_dotenv
load_dotenv(verbose=True)

import json

from app.services import ReportsService, PromptsService
from app import Config, RabbitMQConnector

def dump_config():
    if Config.ENVIRONMENT == 'dev':
        for key, value in vars(Config).items():
            if not key.startswith('_'):
                print(f"{key} = {value}")
            
def callback(ch, method, properties, body):
    print(f"Rabbit Received: {body}")
    body = json.loads(body)
    
    if body['type'] == RabbitMQConnector.INBOUND_TYPE_PROCESS_REPORT:
        print("Processing Report...")
        ReportsService.process(body['payload'])
    elif body['type'] == RabbitMQConnector.INBOUND_TYPE_GENERATE_PROMPT_EMBEDDINGS:
        print("Generating prompt embeddings...")
        PromptsService.generate_and_save_prompt_embeddings_by_ids(body['payload'])
        
    ch.basic_ack(delivery_tag=method.delivery_tag)

def run_app():
    dump_config()
    try:
        rabbitmq = RabbitMQConnector()
        rabbitmq.consume_messages(callback)
    except KeyboardInterrupt:
        print('Stopped by user')
        rabbitmq.close_connection()   
            
if __name__ == "__main__":
    run_app()
