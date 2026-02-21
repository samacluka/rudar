< [Table of Contents](./technical.md)

# Environment Variables

## Application Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| ENVIRONMENT | Application environment | dev / prod |
| SECRET_KEY | Used for authentication | \<string> |
| SUPERSET_SECRET_KEY | Used for superset authentication | \<string> |

## Domain Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| DOMAIN | Base domain for the application | \<domain> |
| MISSION_CONTROL_SUBDOMAIN | Subdomain for mission control | \<subdomain> |
| SUPERSET_SUBDOMAIN | Subdomain for superset | \<subdomain> |
| RABBIT_MQ_SUBDOMAIN | Subdomain for rabbitmq | \<subdomain> |

## Network Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| NGINX_PUBLIC_WHITELIST | List of IP addresses allowed to connect to *.rudar.ca | "allow 192.168.1.1; allow 123.456.789.012;" |
| NGINX_WORKER_WHITELIST | List of IP addresses allowed to connect to RabbitMQ | "allow 192.168.1.1; allow 123.456.789.012;" |
| DISABLE_SSL | Turn off SSL if set to any value | any value / empty / unset |

## MySQL Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| MYSQL_HOST | MySQL server host | localhost / mysqlapp / \<remote host> |
| MYSQL_PORT | MySQL server port | 3306 / \<custom port> |
| MYSQL_DATABASE | Database name for mission control | rudar / \<database name> |
| MYSQL_USER | Database user with read and write privileges | \<username> |
| MYSQL_PASSWORD | Database user password | \<password> |
| MYSQL_ROOT_PASSWORD | Root password (dev only) | \<password> |

## Superset Metadata Database
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SUPERSET_META_HOST | Superset metadata database host | localhost / mysqlapp / \<remote host> |
| SUPERSET_META_PORT | Superset metadata database port | 3306 / \<custom port> |
| SUPERSET_META_DB | Database name for superset metadata | \<database name> |
| SUPERSET_META_USER | Database user with read and write privileges | \<username> |
| SUPERSET_META_PASSWORD | Database user password | \<password> |

## Superset Application
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SUPERSET_HOST | Superset application host | localhost / supersetapp / \<remote host> |
| SUPERSET_PORT | Superset application port | 8088 |
| SUPERSET_DATA_USER | User who will have access to BI data | \<username> |
| SUPERSET_DATA_PASSWORD | Password for superset user | \<password> |
| SUPERSET_DATA_DB | Database name for BI data | \<database name> |

## Redis Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| REDIS_HOST | Redis server host | localhost / redisapp / \<remote host> |
| REDIS_PORT | Redis server port | 6379 / \<custom port> |
| REDIS_DB | Redis database number | 0 |

## AI/ML Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| EMBEDDING_MODEL | Embedding model name | nomic-ai/nomic-embed-text-v1 |
| OPENAI_API_KEY | OpenAI API key | \<openai api key> |
| DEEPSEEK_API_KEY | DeepSeek key | \<deepseek api key> |

## Python Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| TOKENIZERS_PARALLELISM | Tokenizers parallelism setting | false |
| PYTHONUNBUFFERED | Python unbuffered output | 1 |

## Angular Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| ANGULAR_HOST | Angular application host | localhost / angularapp |
| ANGULAR_PORT | Angular HTTP port | 80 |
| ANGULAR_PORT_HTTPS | Angular HTTPS port | 443 |

## Spring Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| SPRING_HOST | Spring application host | localhost / springapp |
| SPRING_PORT | Spring application port | 8080 |

## File System Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| NLTK_DIRECTORY | Directory for natural language toolkit's cache | \<path> |
| FILE_STORAGE_LOCATION | Directory where PDFs should be saved | \<path> |
| LUCENE_INDEX_LOCATION | Directory lucene indexes should be saved | \<path> |
| SSL_DIRECTORY | Directory for all ssl certificates | \<path> |
| NGINX_DIRECTORY | Directory for nginx logs | \<path> |

## RabbitMQ Configuration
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

## Feature Flags
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| ALLOW_STEP_REPORT_DISSECTION | Enable/disable step 1 | true / false |
| ALLOW_STEP_EMBEDDING_GENERATION | Enable/disable step 2 | true / false |
| ALLOW_STEP_ANSWERS_EXTRACTION | Enable/disable step 3 | true / false |
| ALLOW_STEP_EXPRESSION_EVALUATION | Enable/disable step 4 | true / false |

## Celery Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| CELERY_WORKER_NAME | Name identifier for celery worker | \<worker name> |

## Tailscale Configuration
- [Tailscale Docs](https://tailscale.com/docs/features/containers/docker#ts_accept_dns)

| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| TS_AUTH_KEY | authentication key for connecting to network | \<string> |
| TS_HOSTNAME | tailscale dns hostname for server | \<string> |