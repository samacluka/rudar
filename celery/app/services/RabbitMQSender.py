import json
import pika
from app import Config
from app.models import Step
from app.utils.rabbitmq_connection import RabbitMQConnection

class RabbitMQSender:
    def __init__(self):
        self.exchange = 'celery'
        self.connection = RabbitMQConnection(exchange_name=self.exchange, exchange_type='direct', durable=True)

    def send_to_step_queue(self, step_id, batch_id, task_id):
        queue_name = Step.get_queue_name(step_id)
        task_name = Step.get_task_name(step_id)
        if not queue_name or not task_name:
            raise ValueError(f"Invalid step_id: {step_id}")

        headers = {
            "lang": "py",
            "task": task_name,
            "id": f"Batch#{batch_id}_Report#{task_id}"
        }
        properties = pika.BasicProperties(
            content_type="application/json",
            content_encoding="utf-8",
            delivery_mode=2,   # persistent
            priority=1,
            headers=headers
        )
        message_body = {
            "args": [],
            "kwargs": {"batch_id": batch_id, "task_id": task_id}
        }
        channel = self.connection.get_channel()
        channel.basic_publish(
            exchange=self.exchange,
            routing_key=queue_name,
            body=json.dumps(message_body),
            properties=properties
        )
