import logging
import pika
import time
import threading

from celery import current_task
from app import Config

class LogFilter(logging.Filter):
    def filter(self, record):
        return record.name.startswith('app')

class RabbitMQLogHandler(logging.Handler):
    
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(RabbitMQLogHandler, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized') and self._initialized:
            print("Already initialized RabbitMQLogHandler")
            return
        
        super().__init__()
        
        ssl_required = (Config.RABBITMQ_HOST != "localhost" and Config.RABBITMQ_HOST != "rabbitmqapp")        
        protocol = "amqps" if ssl_required else "amqp"
        vhost = "%2f"
        url = f'{protocol}://{Config.RABBITMQ_USERNAME}:{Config.RABBITMQ_PASSWORD}@{Config.RABBITMQ_HOST}:{Config.RABBITMQ_PORT}/{vhost}'
        
        url_parameters = pika.URLParameters(url)
        url_parameters.heartbeat = Config.RABBITMQ_HEARTBEAT
        url_parameters.blocked_connection_timeout = Config.RABBITMQ_CONNECTION_TIMEOUT
        url_parameters.retry_delay = 5
        url_parameters.connection_attempts = 5

        self.exchange_name = 'logs'

        print("Connecting/Declaring Logs Queue")
        self.connection = pika.BlockingConnection(url_parameters)
        self.channel = self.connection.channel()
        self.channel.exchange_declare(exchange=self.exchange_name, exchange_type='direct', durable=True)
        
        self.addFilter(LogFilter())
        
        self.start_heartbeat_thread()        
        self._initialized = True
        print("Initialized RabbitMQLogHandler")
        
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
        
    def emit(self, record):
        try:
            log_message = self.format(record)

            if "RecursionError" in log_message:
                return

            try:
                batch_id = getattr(current_task, 'batch_id', None)
                if batch_id is not None:
                    self.channel.basic_publish(exchange=self.exchange_name, routing_key=f"B{batch_id}", body=log_message)
            except Exception as e:
                print(f"[ERROR] Failed to publish RabbitMQ Message: {str(e)}")
                return                
        
        except Exception as e:
            print(f"[ERROR] Failed to format log message: {str(e)}")
    
    def close_connection(self):
        if self.connection and not self.connection.is_closed:
            self.connection.close()