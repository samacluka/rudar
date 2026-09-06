import logging

from celery import current_task
from app.utils.rabbitmq_connection import RabbitMQConnection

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
        
        print("Initializing RabbitMQLogHandler")
        self.connection = RabbitMQConnection('logs', exchange_type='direct', durable=True)
        
        self.addFilter(LogFilter())
        self._initialized = True
        print("Initialized RabbitMQLogHandler")
        
    def emit(self, record):
        try:
            log_message = self.format(record)

            if "RecursionError" in log_message:
                return

            try:
                batch_id = getattr(current_task, 'batch_id', None)
                if batch_id is not None:
                    channel = self.connection.get_channel()
                    channel.basic_publish(
                        exchange=self.connection.exchange_name,
                        routing_key=f"B{batch_id}",
                        body=log_message
                    )
            except Exception as e:
                print(f"[ERROR] Failed to publish RabbitMQ Message: {str(e)}")
                return                
        
        except Exception as e:
            print(f"[ERROR] Failed to format log message: {str(e)}")
    
    def close_connection(self):
        self.connection.close()