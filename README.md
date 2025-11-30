# Mission Control
This is an ETL (Extract Transform Load) management tool.

## System Architecture
The system has six main components. 
- Angular [v17] (frontend)
- Springboot [21] (backend)
- MySQL [8] (database)
- RabbitMQ [3.13.7] (message broker)
- Celery [3.11] (LRO executor)
- Apache Superset [Latest]

![System Architecture](./docs/SystemArchitecture.svg)

## Database UML
![System Architecture](./docs/UML.png)

## Environment Variables
- `ENVIRONMENT`: dev | prod
- `SECRET_KEY`: Used for authentication

- `DOMAIN`: Base domain for the application
- `MISSION_CONTROL_SUBDOMAIN`: Subdomain for mission control
- `SUPERSET_SUBDOMAIN`: Subdomain for superset
- `RABBIT_MQ_SUBDOMAIN`: Subdomain for rabbitmq

- `MYSQL_HOST`: localhost | mysqlapp | <remote host>
- `MYSQL_PORT`: 3306 | <custom port>
- `MYSQL_DATABASE`: rudar | name of database to connect mission control to
- `MYSQL_USER`: database user with read and wriet privledges on the specified database
- `MYSQL_PASSWORD`: 
- `MYSQL_ROOT_PASSWORD`: Only used for dev docker environment

- `SUPERSET_META_HOST`: localhost | mysqlapp | <remote host>
- `SUPERSET_META_PORT`: 3306 | <custom port>
- `SUPERSET_META_DB`: Database name for superset metadata
- `SUPERSET_META_USER`: Database user with read and wriet privledges on the specified database
- `SUPERSET_META_PASSWORD`: 

- `SUPERSET_HOST`: localhost | supersetapp | <remote host>
- `SUPERSET_PORT`: 8088

- `REDIS_HOST`: localhost | redisapp | <remote host> 
- `REDIS_PORT`: 6379 | <custom port>
- `REDIS_DB`: 0

- `EMBEDDING_MODEL`: nomic-ai/nomic-embed-text-v1
- `OPENAI_API_KEY`: <openai api key>
- `OPENAI_API_BASE_URL`: Base URL for OpenAI API
- `LLM_STANDARD_MODEL`: gpt-3.5-turbo
- `LLM_STRUCTURED_OUTPUT_MODEL`: gpt-4o-mini

- `TOKENIZERS_PARALLELISM`: false
- `PYTHONUNBUFFERED`: 1

- `ANGULAR_HOST`: localhost | angularapp
- `ANGULAR_PORT`: 80
- `ANGULAR_PORT_HTTPS`: 443

- `SPRING_HOST`: localhost | springapp
- `SPRING_PORT`: 8080

- `DB_DIRECTORY`: Directory for database files
- `NLTK_DIRECTORY`: Directory for natural language toolkit's cache
- `FILE_STORAGE_LOCATION`: This is the directory where PDFs should be saved

- `RABBITMQ_HOST`: localhost | rabbiDtmqapp
- `RABBITMQ_PORT`: 5672
- `RABBITMQ_MANAGEMENT_PORT`: 15672
- `RABBITMQ_DEFAULT_USER`: <management user>
- `RABBITMQ_DEFAULT_PASS`: <management password>
- `RABBITMQ_VHOST`: RabbitMQ virtual host
- `RABBITMQ_HEARTBEAT`: 300
- `RABBITMQ_DIRECTORY`: Directory for rabbitmq data
- `RABBITMQ_CONNECTION_TIMEOUT`: 1800

- `ALLOW_STEP_1`: true | false
- `ALLOW_STEP_2`: true | false
- `ALLOW_STEP_3`: true | false
- `ALLOW_STEP_4`: true | false
- `ALLOW_STEP_5`: true | false

- `CELERY_WORKER_NAME`: Name identifier for celery worker

- `SOLR_HOST`: localhost
- `SOLR_PORT`: 8983
- `SOLR_CORE`: rudar_core
- `TIKA_HOST`: localhost
- `TIKA_PORT`: 9998

## Special Considerations
### Celery Logs
Logs from celery can be streamed back to the angular frontend via RabbitMQ and a websocket. The Logs are volatile, meaning once read they become inaccessible. However, they are persistent in the sense that each must be read exactly once and until they are read they will linger with the message broker.

### Docker Compose
There are four (4) different docker compose configurations, and of course the possibility to create more.

1. `docker-compose-mc.yml`: 
    - database
    - message broker
    - frontend
    - backend
2. `docker-compose-bi.yml`: 
    - Apache Superset for business inteligence
3. `docker-compose-worker.yml`:
    - Python-based task executor (hardware accelerated)
4. `docker-compose-worker-cpu.yml`:
    - Same as above but no GPU