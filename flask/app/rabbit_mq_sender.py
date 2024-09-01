import pika
import json
from app import Config

class RabbitMQSender:
    
    MESSAGE_TYPE_EVALUATE = 1
    
    def __init__(self):
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=Config.RABBITMQ_HOST,
                port=Config.RABBITMQ_PORT,
                heartbeat=Config.RABBITMQ_HEARTBEAT,
                blocked_connection_timeout=120,
                retry_delay=5,
                connection_attempts=5,
                credentials=pika.PlainCredentials(
                    username=Config.RABBITMQ_USERNAME,
                    password=Config.RABBITMQ_PASSWORD
                )
            )
        )
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=Config.RABBITMQ_TO_SPRING, durable=True)

    def send_message(self, message_type, payload):
        """
        Sends a message to the RabbitMQ queue defined in Config.RABBITMQ_TO_SPRING.

        Args:
        - message_type (int): The type of message (e.g., process report, generate prompt embeddings).
        - payload (dict or any serializable object): The data to be sent in the message.
        """
        message = {
            'type': message_type,
            'payload': payload
        }
        message_json = json.dumps(message)
        
        self.channel.basic_publish(
            exchange='',
            routing_key=Config.RABBITMQ_TO_SPRING,
            body=message_json,
            properties=pika.BasicProperties(
                delivery_mode=2  # make message persistent
            )
        )
        print(f"Sent message to {Config.RABBITMQ_TO_SPRING}: {message_json}")

    def close_connection(self):
        """
        Closes the connection to RabbitMQ.
        """
        if self.connection and not self.connection.is_closed:
            self.connection.close()
