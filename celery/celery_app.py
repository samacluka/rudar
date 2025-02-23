# DO NOT PUT OTHER DEPENDENCIES ABOVE THIS LINE
from dotenv import load_dotenv
load_dotenv(verbose=True)
# PUT ALL OTHER DEPENDENCIES BELOW THIS LINE

import logging
logger = logging.getLogger(__name__)

from celery import Celery, current_task
from celery.signals import after_setup_logger
from kombu import Queue, Exchange
from app import Config, RabbitMQLogHandler
from app.services import BatchService
from app.services.ReportService import rescan_drive
from app.services.DBCopy.copydb import sync_databases

ssl_required = (Config.RABBITMQ_HOST != "localhost" and Config.RABBITMQ_HOST != "rabbitmqapp")
protocol = "amqps" if ssl_required else "amqp"

celery_app = Celery(
    'tasks',
    broker=f'{protocol}://{Config.RABBITMQ_USERNAME}:{Config.RABBITMQ_PASSWORD}@{Config.RABBITMQ_HOST}:{Config.RABBITMQ_PORT}//',
    broker_connection_retry_on_startup=True
)

@after_setup_logger.connect
def setup_celery_logging(logger, *args, **kwargs):
    log_handler = RabbitMQLogHandler()
    log_handler.setLevel(logging.DEBUG if Config.ENVIRONMENT == 'dev' else logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    log_handler.setFormatter(formatter)
    logger.addHandler(log_handler)
    print("RabbitMQLogHandler attached to Celery logger")
    
allowed_steps = [
    f"{step}{'T' if allowed else 'F'}" for step, allowed in enumerate([
        Config.ALLOW_STEP_1,
        Config.ALLOW_STEP_2, 
        Config.ALLOW_STEP_3, 
        Config.ALLOW_STEP_4, 
        Config.ALLOW_STEP_5
    ], start=1)
]

queues = []
if Config.CELERY_WORKER_NAME:
    steps = ".".join(allowed_steps) or ""
    queue_name = f"celery_{Config.CELERY_WORKER_NAME}:{steps}"
    queues.append(Queue(queue_name, Exchange('celery', delivery_mode=2), routing_key=queue_name, durable=True, exclusive=True))

if Config.IS_DEFAULT_WORKER:
    queues.append(Queue('default_task_queue', Exchange('celery', delivery_mode=2), routing_key='default_task_queue', queue_arguments={'x-max-priority': 10}, durable=True, exclusive=True))
        
if len(queues) == 0:
    raise ValueError("No queues to subscribe to. Set either CELERY_WORKER_NAME or IS_DEFAULT_WORKER")

celery_app.conf.update(
    task_queues=queues,
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_protocol=2,
    worker_hijack_root_logger=False
)

celery_app.conf.broker_heartbeat = Config.RABBITMQ_HEARTBEAT
celery_app.conf.broker_connection_timeout = Config.RABBITMQ_CONNECTION_TIMEOUT

@celery_app.task(name='process_report')
def process_report(batch_id=None, task_id=None):
    if batch_id is None or task_id is None:
        logger.error("Failed to run task. Batch ID or Task ID is/are null")
        return
    
    current_task.batch_id = batch_id
    
    batch_service = BatchService(batch_id, task_id)
    batch_service.execute()
    
    current_task.batch_id = None
    
@celery_app.task(name='rescan_drive')
def rescan():
    rescan_drive()
    
@celery_app.task(name='copydb')
def rescan(target=None):
    if target is None:
        logger.error("No provided target database")
    sync_databases(target)

if Config.ENVIRONMENT == 'dev':
    for key, value in vars(Config).items():
        if not key.startswith('_'):
            print(f"{key} = {value}")