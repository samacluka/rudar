import pika
from flask import current_app
import json
import time
import threading

from app.services import ReportsService, PromptsService

class RabbitMQConnector:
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
                heartbeat=app.config['RABBITMQ_HEARTBEAT'],
                credentials=pika.PlainCredentials(
                    username=app.config['RABBITMQ_USERNAME'],
                    password=app.config['RABBITMQ_PASSWORD']
                )
            )
        )
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=app.config['RABBITMQ_QUEUE'], durable=True)
        app.teardown_appcontext(self.teardown)
        self.start_heartbeat_thread(app)
        
    def start_heartbeat_thread(self, app):
        def send_heartbeat():
            while True:
                time.sleep(app.config['RABBITMQ_HEARTBEAT']-5)
                try:
                    self.connection.process_data_events()
                except Exception as e:
                    print(f"Error while sending heartbeat: {e}")

        heartbeat_thread = threading.Thread(target=send_heartbeat)
        heartbeat_thread.daemon = True
        heartbeat_thread.start()

    def teardown(self, exception):
        if self.connection and not self.connection.is_closed:
            self.connection.close()

    def consume_messages(self, callback):
        self.channel.basic_consume(
            queue=current_app.config['RABBITMQ_QUEUE'],
            on_message_callback=callback,
            auto_ack=True
        )
        print()
        print('Connected to RabbitMQ. Waiting for messages.')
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
