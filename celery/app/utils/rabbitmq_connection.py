import pika
import time
import threading
from app import Config
from app.utils.url_util import get_rabbit_url

class RabbitMQConnection:
    def __init__(self, exchange_name, exchange_type='direct', durable=True):
        self.exchange_name = exchange_name
        self.exchange_type = exchange_type
        self.durable = durable
        self.connection = None
        self.channel = None
        self._connect()

    def _connect(self):
        url = get_rabbit_url(True)
        params = pika.URLParameters(url)
        params.heartbeat = Config.RABBITMQ_HEARTBEAT
        params.blocked_connection_timeout = Config.RABBITMQ_CONNECTION_TIMEOUT
        params.retry_delay = 5
        params.connection_attempts = 5
        
        self.connection = pika.BlockingConnection(params)
        self.channel = self.connection.channel()
        self.channel.exchange_declare(
            exchange=self.exchange_name,
            exchange_type=self.exchange_type,
            durable=self.durable
        )
        self.start_heartbeat_thread()
        print(f"RabbitMQConnection established for exchange '{self.exchange_name}'")

    def start_heartbeat_thread(self):
        if Config.RABBITMQ_HEARTBEAT is None or Config.RABBITMQ_HEARTBEAT <= 5:
            return
                    
        def send_heartbeat():
            while True:
                time.sleep(Config.RABBITMQ_HEARTBEAT - 5)
                try:
                    if not self.connection or self.connection.is_closed:
                        print(f"RabbitMQConnection for '{self.exchange_name}' closed, attempting reconnect...")
                        self._reconnect()
                    self.connection.process_data_events()
                except Exception as e:
                    print(f"Error while sending heartbeat for '{self.exchange_name}': {e}")
                    try:
                        self._reconnect()
                    except Exception as reconnect_error:
                        print(f"Failed to reconnect for '{self.exchange_name}': {reconnect_error}")

        
        heartbeat_thread = threading.Thread(target=send_heartbeat)
        heartbeat_thread.daemon = True
        heartbeat_thread.start()

    def _reconnect(self):
        print(f"RabbitMQConnection reconnecting for exchange '{self.exchange_name}'...")
        self.close()
        self._connect()

    def get_channel(self):
        if not self.connection or self.connection.is_closed or not self.channel or self.channel.is_closed:
            self._reconnect()
        return self.channel

    def close(self):
        if self.connection and not self.connection.is_closed:
            try:
                self.connection.close()
            except:
                pass
