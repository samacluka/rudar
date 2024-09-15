import logging
import pika

from app import Config

class RabbitMQLogHandler(logging.Handler):
    
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(RabbitMQLogHandler, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        super().__init__()
        
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=Config.RABBITMQ_HOST,
                port=Config.RABBITMQ_PORT,
                credentials=pika.PlainCredentials(
                    username=Config.RABBITMQ_USERNAME,
                    password=Config.RABBITMQ_PASSWORD
                )
            )
        )
        self.channel = self.connection.channel()
        self.channel.exchange_declare(exchange='logs', exchange_type='fanout', durable=True)
        self.channel.queue_declare(queue='logs_queue', durable=True)
        self.channel.queue_bind(exchange='logs', queue='logs_queue')
        
        self._initialized = True
        
    def emit(self, record):
        try:
            # Safely format the log message
            log_message = self.format(record)

            # Ensure the log message doesn't recursively trigger logging
            if "RecursionError" in log_message:
                return

            try:
                # Publish the log message to the 'logs' exchange
                self.channel.basic_publish(exchange='logs', routing_key='', body=log_message)
            except Exception as e:
                print(f"[ERROR] Failed to publish RabbitMQ Message: {str(e)}")
                return                
        
        except Exception as e:
            # If the log message formatting itself fails, handle it safely
            print(f"[ERROR] Failed to format log message: {str(e)}")
    
    def close_connection(self):
        if self.connection and not self.connection.is_closed:
            self.connection.close()