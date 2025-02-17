# Mission Control
This is an ETL (Extract Transform Load) management tool.

## System Architecture
The system has five main components. 
- Angular [v17] (frontend)
- Springboot [21] (backend)
- MySQL [8] (database)
- RabbitMQ [3.13.7] (message broker)
- Celery [3.11] (LRO executor)

![System Architecture](./docs/SystemArchitecture.png)

## Database UML
![System Architecture](./docs/UML.png)

## Environment Variables
- `ENVIRONMENT`: dev | prod
- `SECRET_KEY`: Used for authentication

- `MYSQL_HOST`: localhost | mysqlapp | \<remote host\>
- `MYSQL_PORT`: 3306 | \<custom port\>
- `MYSQL_DATABASE`: mine | name of database to connect mission control to
- `MYSQL_USER`: database user with read and wriet privledges on the specified database
- `MYSQL_PASSWORD`: 
- `MYSQL_ROOT_PASSWORD`: Only used for dev docker environment

- `EMBEDDING_MODEL`: avsolatorio/GIST-large-Embedding-v0
- `OPENAI_API_KEY`: \<openai api key\>
- `LLM_STANDARD_MODEL`: gpt-3.5-turbo
- `LLM_STRUCTURED_OUTPUT_MODEL`: gpt-4o-mini

- `TOKENIZERS_PARALLELISM`: false
- `PYTHONUNBUFFERED`: 1

- `ANGULAR_HOST`: localhost | angularapp
- `ANGULAR_PORT`: 80
- `ANGULAR_PORT_HTTPS`: 443

- `SPRING_HOST`: localhost | springapp
- `SPRING_PORT`: 8080

- `NLTK_DIRECTORY`: This is a cache directory for something that should only be downloaded once
- `FILE_STORAGE_LOCATION`: This is the directory where PDFs should be saved

- `RABBITMQ_HOST`: localhost | rabbitmqapp
- `RABBITMQ_PORT`: 5672
- `RABBITMQ_MANAGEMENT_PORT`: 15672
- `RABBITMQ_DEFAULT_USER`: \<management user\>
- `RABBITMQ_DEFAULT_PASS`: \<management password\>
- `RABBITMQ_HEARTBEAT`: 300
- `RABBITMQ_CONNECTION_TIMEOUT`: 1800

- `ALLOW_STEP_1`: true | false
- `ALLOW_STEP_2`: true | false
- `ALLOW_STEP_3`: true | false
- `ALLOW_STEP_4`: true | false
- `ALLOW_STEP_5`: true | false

## Special Considerations
### Celery Logs
Logs from celery can be streamed back to the angular frontend via RabbitMQ and a websocket. The Logs are volatile, meaning once read they become inaccessible. However, they are persistent in the sense that each must be read exactly once and until they are read they will linger with the message broker.

### Docker Compose
There are six (6) different docker compose configurations, and of course the possibility to create more.

1. `docker-compose.yml`: 
    - No database service
    - SSL in nginx
    - GPU is available on the host 
2. `docker-compose-cpu.yml`: 
    - The same as `1` but no GPU.
3. `docker-compose-dev.yml`: 
    - Bundled database service
    - No SSL in nginx
    - GPU is available on the host
4. `docker-compose-dev-cpu.yml`:
    - The same as `3` but no GPU.
5. `docker-compose-nossl-nodb.yml`:
    - No database service
    - No SSL in nginx
    - GPU is available on the host
6. `docker-compose-nossl-nodb-cpu.yml`:
    - Same as `5` but no GPU.