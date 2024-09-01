import pika
import time
import threading

from app import Config

class RabbitMQReceiver:
    
    MESSAGE_TYPE_PROCESS_REPORT = 1
    MESSAGE_TYPE_GENERATE_PROMPT_EMBEDDINGS = 2
    
    def __init__(self):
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
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=Config.RABBITMQ_TO_FLASK, durable=True)
        self.start_heartbeat_thread()
        
        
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

    def consume_messages(self, callback):
        self.channel.basic_consume(
            queue=Config.RABBITMQ_TO_FLASK,
            on_message_callback=callback
        )
        print()
        print('Connected to RabbitMQ. Waiting for messages.')
        self.channel.start_consuming()
    
    def close_connection(self):
        if self.connection and not self.connection.is_closed:
            self.connection.close()