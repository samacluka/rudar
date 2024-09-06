import pika
import time
import json
import threading

from app import Config

class RabbitMQConnector:
    
    _instance = None
    
    INBOUND_TYPE_PROCESS_REPORT = 1
    INBOUND_TYPE_GENERATE_PROMPT_EMBEDDINGS = 2
    INBOUND_TYPE_RUN_PROMPT_AGAINST_REPORT = 3
    
    OUTBOUND_TYPE_EVALUATE = 1
    
    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(RabbitMQConnector, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=Config.RABBITMQ_HOST,
                port=Config.RABBITMQ_PORT,
                heartbeat=Config.RABBITMQ_HEARTBEAT,
                blocked_connection_timeout=1800,
                retry_delay=5,
                connection_attempts=5,
                credentials=pika.PlainCredentials(
                    username=Config.RABBITMQ_USERNAME,
                    password=Config.RABBITMQ_PASSWORD
                )
            )
        )
        self.inbound_channel = self.connection.channel()
        self.inbound_channel.queue_declare(queue=Config.RABBITMQ_TO_FLASK, durable=True)
        
        self.outbound_channel = self.connection.channel()
        self.outbound_channel.queue_declare(queue=Config.RABBITMQ_TO_SPRING, durable=True)
        
        self.start_heartbeat_thread()
        
        self._initialized = True
        
    def start_heartbeat_thread(self):
        def send_heartbeat():
            while True:
                time.sleep(Config.RABBITMQ_HEARTBEAT - 5)
                try:
                    self.connection.process_data_events()
                except Exception as e:
                    print(f"Error while sending heartbeat: {e}")

        heartbeat_thread = threading.Thread(target=send_heartbeat)
        heartbeat_thread.daemon = True
        heartbeat_thread.start()
        
    def send_message(self, message_type, payload):
        message = {
            'type': message_type,
            'payload': payload
        }
        message_json = json.dumps(message)
        
        self.outbound_channel.basic_publish(
            exchange='',
            routing_key=Config.RABBITMQ_TO_SPRING,
            body=message_json,
            properties=pika.BasicProperties(
                delivery_mode=2  # make message persistent
            )
        )
        print()
        print(f"Sent message to {Config.RABBITMQ_TO_SPRING}: {message_json}")

    def consume_messages(self, callback):
        self.inbound_channel.basic_consume(
            queue=Config.RABBITMQ_TO_FLASK,
            on_message_callback=callback
        )
        print()
        print('Connected to RabbitMQ. Waiting for messages.')
        self.inbound_channel.start_consuming()
    
    def close_connection(self):
        if self.connection and not self.connection.is_closed:
            self.connection.close()