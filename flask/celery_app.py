# DO NOT PUT OTHER DEPENDENCIES ABOVE THIS LINE
from dotenv import load_dotenv
load_dotenv(verbose=True)
# PUT ALL OTHER DEPENDENCIES BELOW THIS LINE

import logging
from celery import Celery
from kombu import Queue
from celery.signals import after_setup_logger, after_setup_task_logger
from app import Config
from app.services import BatchService
from app.services.ReportService import rescan_drive

celery_app = Celery(
    'tasks',
    broker=f'amqp://{Config.RABBITMQ_USERNAME}:{Config.RABBITMQ_PASSWORD}@{Config.RABBITMQ_HOST}:{Config.RABBITMQ_PORT}//'
)

@after_setup_logger.connect
def setup_loggers(logger, *args, **kwargs):
    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

@after_setup_task_logger.connect
def setup_task_logger(logger, *args, **kwargs):
    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

celery_app.conf.update(
    Queue('celery', routing_key='celery', queue_arguments={'x-max-priority': 10}),
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    # worker_task_log_format="[%(asctime)s: %(levelname)s/%(processName)s] Task %(name)s[%(id)s] %(message)s",
    task_protocol=2
)

@celery_app.task(name='register_batch')
def register_batch(batch_id=None):
    if batch_id is None:
        print("Failed to register batch. Batch ID is null")

@celery_app.task(name='process_report')
def process_report(batch_id=None, task_id=None):
    if batch_id is None or task_id is None:
        print("Failed to run task. Batch ID or Task ID is/are null")
    batch_service = BatchService(batch_id, task_id)
    batch_service.execute()
    
@celery_app.task(name='rescan_drive')
def rescan():
    rescan_drive()

if Config.ENVIRONMENT == 'dev':
    for key, value in vars(Config).items():
        if not key.startswith('_'):
            print(f"{key} = {value}")