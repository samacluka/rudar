import logging
import pika
import time
import threading
import ssl
import os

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
        if self._initialized:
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

        self.connection = pika.BlockingConnection(url_parameters)
        self.channel = self.connection.channel()
        self.channel.exchange_declare(exchange='logs', exchange_type='fanout', durable=True)
        self.channel.queue_declare(queue='logs_queue', durable=True)
        self.channel.queue_bind(exchange='logs', queue='logs_queue')
        
        self.addFilter(LogFilter())
        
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
        
    def emit(self, record):
        try:
            log_message = self.format(record)

            if "RecursionError" in log_message:
                return

            try:
                self.channel.basic_publish(exchange='logs', routing_key='', body=log_message)
            except Exception as e:
                print(f"[ERROR] Failed to publish RabbitMQ Message: {str(e)}")
                return                
        
        except Exception as e:
            print(f"[ERROR] Failed to format log message: {str(e)}")
    
    def close_connection(self):
        if self.connection and not self.connection.is_closed:
            self.connection.close()