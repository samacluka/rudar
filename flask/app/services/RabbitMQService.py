# app/rabbitmq_service.py

import pika
from flask import current_app
import json

from app.services import ReportsService, PromptsService

class RabbitMQService:
    def __init__(self, app=None):
        self.app = app
        self.connection = None
        self.channel = None
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=app.config['RABBITMQ_HOST'],
                port=app.config['RABBITMQ_PORT'],
                credentials=pika.PlainCredentials(
                    username=app.config['RABBITMQ_USER'],
                    password=app.config['RABBITMQ_PASSWORD']
                )
            )
        )
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=app.config['RABBITMQ_QUEUE'], durable=True)
        app.teardown_appcontext(self.teardown)

    def teardown(self, exception):
        if self.connection and not self.connection.is_closed:
            self.connection.close()

    def consume_messages(self, callback):
        self.channel.basic_consume(
            queue=current_app.config['RABBITMQ_QUEUE'],
            on_message_callback=callback,
            auto_ack=True
        )
        print('Waiting for messages. To exit press CTRL+C')
        self.channel.start_consuming()

MESSAGE_TYPE_PROCESS_REPORT = 1
MESSAGE_TYPE_GENERATE_PROMPT_EMBEDDINGS = 2

def callback(ch, method, properties, body):
    print(f"Received {body}")
    body = json.loads(body)
    
    if body['type'] == MESSAGE_TYPE_PROCESS_REPORT:
        print("Processing Report...")
        ReportsService.process(body['payload'])
    elif body['type'] == MESSAGE_TYPE_GENERATE_PROMPT_EMBEDDINGS:
        print("Generating prompt embeddings...")
        PromptsService.generate_and_save_prompt_embeddings_by_ids(body['payload'])
