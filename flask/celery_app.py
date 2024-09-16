# DO NOT PUT OTHER DEPENDENCIES ABOVE THIS LINE
from dotenv import load_dotenv
load_dotenv(verbose=True)
# PUT ALL OTHER DEPENDENCIES BELOW THIS LINE

import logging
from celery import Celery
from celery.signals import after_setup_logger
from kombu import Queue
from app import Config, RabbitMQLogHandler
from app.services import BatchService
from app.services.ReportService import rescan_drive

celery_app = Celery(
    'tasks',
    broker=f'amqp://{Config.RABBITMQ_USERNAME}:{Config.RABBITMQ_PASSWORD}@{Config.RABBITMQ_HOST}:{Config.RABBITMQ_PORT}//',
    broker_connection_retry_on_startup=True
)

@after_setup_logger.connect
def setup_celery_logging(logger, *args, **kwargs):
    log_handler = RabbitMQLogHandler()
    log_handler.setLevel(logging.DEBUG if Config.ENVIRONMENT == 'dev' else logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    log_handler.setFormatter(formatter)
    logger.addHandler(log_handler)
    print("RabbitMQLogHandler attached to Celery logger")

celery_app.conf.update(
    task_queues=[
        Queue('celery', routing_key='celery', queue_arguments={'x-max-priority': 10})
    ],
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_protocol=2,
    worker_hijack_root_logger=False
)

@celery_app.task(name='register_batch')
def register_batch(batch_id=None):
    if batch_id is None:
        logger = logging.getLogger()
        logger.error("Failed to register batch. Batch ID is null")

@celery_app.task(name='process_report')
def process_report(batch_id=None, task_id=None):
    if batch_id is None or task_id is None:
        logger = logging.getLogger()
        logger.error("Failed to run task. Batch ID or Task ID is/are null")
    batch_service = BatchService(batch_id, task_id)
    batch_service.execute()
    
@celery_app.task(name='rescan_drive')
def rescan():
    rescan_drive()

if Config.ENVIRONMENT == 'dev':
    logger = logging.getLogger()
    for key, value in vars(Config).items():
        if not key.startswith('_'):
            print(f"{key} = {value}")