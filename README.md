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

### Application Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| ENVIRONMENT | Application environment | dev / prod |
| SECRET_KEY | Used for authentication | \<string> |

### Domain Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| DOMAIN | Base domain for the application | \<domain> |
| MISSION_CONTROL_SUBDOMAIN | Subdomain for mission control | \<subdomain> |
| SUPERSET_SUBDOMAIN | Subdomain for superset | \<subdomain> |
| RABBIT_MQ_SUBDOMAIN | Subdomain for rabbitmq | \<subdomain> |

### MySQL Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| MYSQL_HOST | MySQL server host | localhost / mysqlapp / \<remote host> |
| MYSQL_PORT | MySQL server port | 3306 / \<custom port> |
| MYSQL_DATABASE | Database name for mission control | rudar / \<database name> |
| MYSQL_USER | Database user with read and write privileges | \<username> |
| MYSQL_PASSWORD | Database user password | \<password> |
| MYSQL_ROOT_PASSWORD | Root password (dev only) | \<password> |

### Superset Metadata Database
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SUPERSET_META_HOST | Superset metadata database host | localhost / mysqlapp / \<remote host> |
| SUPERSET_META_PORT | Superset metadata database port | 3306 / \<custom port> |
| SUPERSET_META_DB | Database name for superset metadata | \<database name> |
| SUPERSET_META_USER | Database user with read and write privileges | \<username> |
| SUPERSET_META_PASSWORD | Database user password | \<password> |

### Superset Application
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SUPERSET_HOST | Superset application host | localhost / supersetapp / \<remote host> |
| SUPERSET_PORT | Superset application port | 8088 |

### Redis Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| REDIS_HOST | Redis server host | localhost / redisapp / \<remote host> |
| REDIS_PORT | Redis server port | 6379 / \<custom port> |
| REDIS_DB | Redis database number | 0 |

### AI/ML Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| EMBEDDING_MODEL | Embedding model name | nomic-ai/nomic-embed-text-v1 |
| OPENAI_API_KEY | OpenAI API key | \<openai api key> |
| OPENAI_API_BASE_URL | Base URL for OpenAI API | \<url> |
| LLM_STANDARD_MODEL | Standard LLM model | gpt-3.5-turbo |
| LLM_STRUCTURED_OUTPUT_MODEL | Structured output LLM model | gpt-4o-mini |

### Python Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| TOKENIZERS_PARALLELISM | Tokenizers parallelism setting | false |
| PYTHONUNBUFFERED | Python unbuffered output | 1 |

### Angular Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| ANGULAR_HOST | Angular application host | localhost / angularapp |
| ANGULAR_PORT | Angular HTTP port | 80 |
| ANGULAR_PORT_HTTPS | Angular HTTPS port | 443 |

### Spring Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SPRING_HOST | Spring application host | localhost / springapp |
| SPRING_PORT | Spring application port | 8080 |

### File System Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| DB_DIRECTORY | Directory for database files | \<path> |
| NLTK_DIRECTORY | Directory for natural language toolkit's cache | \<path> |
| FILE_STORAGE_LOCATION | Directory where PDFs should be saved | \<path> |

### RabbitMQ Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| RABBITMQ_HOST | RabbitMQ server host | localhost / rabbitmqapp |
| RABBITMQ_PORT | RabbitMQ server port | 5672 |
| RABBITMQ_MANAGEMENT_PORT | RabbitMQ management port | 15672 |
| RABBITMQ_DEFAULT_USER | RabbitMQ management user | \<username> |
| RABBITMQ_DEFAULT_PASS | RabbitMQ management password | \<password> |
| RABBITMQ_VHOST | RabbitMQ virtual host | \<vhost> |
| RABBITMQ_HEARTBEAT | RabbitMQ heartbeat interval | 300 |
| RABBITMQ_DIRECTORY | Directory for rabbitmq data | \<path> |
| RABBITMQ_CONNECTION_TIMEOUT | RabbitMQ connection timeout | 1800 |

### Feature Flags
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| ALLOW_STEP_1 | Enable/disable step 1 | true / false |
| ALLOW_STEP_2 | Enable/disable step 2 | true / false |
| ALLOW_STEP_3 | Enable/disable step 3 | true / false |
| ALLOW_STEP_4 | Enable/disable step 4 | true / false |
| ALLOW_STEP_5 | Enable/disable step 5 | true / false |

### Celery Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| CELERY_WORKER_NAME | Name identifier for celery worker | \<worker name> |

### Search & Document Processing
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SOLR_HOST | Solr search server host | localhost |
| SOLR_PORT | Solr search server port | 8983 |
| SOLR_CORE | Solr core name | rudar_core |
| TIKA_HOST | Apache Tika server host | localhost |
| TIKA_PORT | Apache Tika server port | 9998 |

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