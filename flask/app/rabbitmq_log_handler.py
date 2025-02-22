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
        ssl_context = ssl.create_default_context(cafile=f"{os.getenv('CA_CERT_PATH')}/ca-cert.pem")
        if ssl_required:
            ssl_context.verify_mode = ssl.CERT_REQUIRED
            ssl_context.check_hostname = True
        else:
            ssl_context.verify_mode = ssl.CERT_NONE
            ssl_context.check_hostname = False

        ssl_options = pika.SSLOptions(ssl_context, Config.RABBITMQ_HOST) if ssl_context else None
        
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=Config.RABBITMQ_HOST,
                port=Config.RABBITMQ_PORT,
                ssl_options=ssl_options,
                heartbeat=Config.RABBITMQ_HEARTBEAT,
                blocked_connection_timeout=Config.RABBITMQ_CONNECTION_TIMEOUT,
                retry_delay=5,
                connection_attempts=5,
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