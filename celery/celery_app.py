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
from app.utils.url_util import get_rabbit_url
from app.models import Step

celery_app = Celery(
    'tasks',
    broker=get_rabbit_url(),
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

queues = []
if Config.CELERY_WORKER_NAME:
    allowed_steps = [
        f"{step}{'T' if allowed else 'F'}" for step, allowed in enumerate([
            Config.ALLOW_STEP_REPORT_DISSECTION,
            Config.ALLOW_STEP_EMBEDDING_GENERATION,
            Config.ALLOW_STEP_ANSWERS_EXTRACTION,
            Config.ALLOW_STEP_EXPRESSION_EVALUATION
        ], start=1)
    ]
    steps = ".".join(allowed_steps) or ""
    queue_name = f"celery_{Config.CELERY_WORKER_NAME}:{steps}"
    queues.append(Queue(queue_name, Exchange('celery', delivery_mode=2), routing_key=queue_name, durable=True))

# Add step-specific queues using the Step model constants
step_config_map = {
    Step.REPORT_DISSECTION: 'ALLOW_STEP_REPORT_DISSECTION',
    Step.EMBEDDING_GENERATION: 'ALLOW_STEP_EMBEDDING_GENERATION',
    Step.ANSWERS_EXTRACTION: 'ALLOW_STEP_ANSWERS_EXTRACTION',
    Step.EXPRESSION_EVALUATION: 'ALLOW_STEP_EXPRESSION_EVALUATION',
}

for step_id, queue_name in Step.STEP_QUEUE_MAP.items():
    config_attr = step_config_map.get(step_id)
    if config_attr:
        allowed = getattr(Config, config_attr, False)
        if allowed:
            queues.append(Queue(queue_name, Exchange('celery', delivery_mode=2),
                                routing_key=queue_name, durable=True))

if not queues:
    raise ValueError("No queues to subscribe to. Set CELERY_WORKER_NAME or enable at least one ALLOW_STEP_*")

celery_app.conf.update(
    task_queues=queues,
    timezone='UTC',
    enable_utc=True,
    task_protocol=2,
    worker_hijack_root_logger=False,
    broker_heartbeat=Config.RABBITMQ_HEARTBEAT,
    broker_connection_timeout=Config.RABBITMQ_CONNECTION_TIMEOUT,
    broker_connection_retry_on_startup=True,
    broker_connection_retry=True
)

@celery_app.task(name='process_report')
def process_report(batch_id=None, task_id=None):
    if batch_id is None or task_id is None:
        logger.error("Failed to run task. Batch ID or Task ID is/are null")
        return
    
    current_task.batch_id = batch_id
    
    batch_service = BatchService(batch_id, task_id)
    batch_service.execute()
    
    current_task.batch_id = None

if Config.ALLOW_STEP_REPORT_DISSECTION:
    @celery_app.task(name='process_step_1_report_dissection')
    def process_step_1_report_dissection(batch_id=None, task_id=None):
        _process_step(batch_id, task_id, Step.REPORT_DISSECTION)

if Config.ALLOW_STEP_EMBEDDING_GENERATION:
    @celery_app.task(name='process_step_2_embedding_generation')
    def process_step_2_embedding_generation(batch_id=None, task_id=None):
        _process_step(batch_id, task_id, Step.EMBEDDING_GENERATION)

if Config.ALLOW_STEP_ANSWERS_EXTRACTION:
    @celery_app.task(name='process_step_3_answers_extraction')
    def process_step_3_answers_extraction(batch_id=None, task_id=None):
        _process_step(batch_id, task_id, Step.ANSWERS_EXTRACTION)

if Config.ALLOW_STEP_EXPRESSION_EVALUATION:
    @celery_app.task(name='process_step_4_expression_evaluation')
    def process_step_4_expression_evaluation(batch_id=None, task_id=None):
        _process_step(batch_id, task_id, Step.EXPRESSION_EVALUATION)

def _process_step(batch_id, task_id, step_id):
    if batch_id is None or task_id is None or step_id is None:
        logger.error(f"Failed to run step {step_id}: missing batch_id or task_id")
        return

    current_task.batch_id = batch_id
    try:
        batch_service = BatchService(batch_id, task_id)
        batch_service.execute_step(step_id)
    finally:
        current_task.batch_id = None

if Config.ENVIRONMENT == 'dev':
    for key, value in vars(Config).items():
        if not key.startswith('_'):
            print(f"{key} = {value}")