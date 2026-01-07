# Mission Control
This is an ETL (Extract Transform Load) management tool.

This monolith repository contains everything required to bring the system to life. Using _Docker Compose_ the various components can be launched independently. Once all components are running you can expect to manage the ETL process via a fully loaded web application and analyze the results using _Apache Superset_, all while a distributed network of worker nodes processes furhter ETL processes.

## Usage
To learn how to use this system refer to [usage documentation](./docs/usage/usage.md).

## System Architecture
The system has six main components.
- Angular [v21] (frontend)
- Springboot [3.2.5] | Java [21] (backend)
- MariaDB [11.8.1] (database)
- RabbitMQ [4.0.6] (message broker)
- Celery [5.4.0] | Python [3.11] (LRO executor)
- Apache Superset [Latest]

![System Architecture](./docs/sys/SystemArchitecture.svg)

## Database UML
![System Architecture](./docs/sys/UML.svg)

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
| DEEPSEEK_API_KEY | DeepSeek key | \<deepseek api key> |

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
| ALLOW_STEP_REPORT_DISSECTION | Enable/disable step 1 | true / false |
| ALLOW_STEP_EMBEDDING_GENERATION | Enable/disable step 2 | true / false |
| ALLOW_STEP_ANSWERS_EXTRACTION | Enable/disable step 3 | true / false |
| ALLOW_STEP_EXPRESSION_EVALUATION | Enable/disable step 4 | true / false |

### Celery Configuration
| Env Var Name | Description | Possible Values |
|--------------|-------------|-----------------|
| CELERY_WORKER_NAME | Name identifier for celery worker | \<worker name> |

## Docker Compose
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

## For Nerds
### Margin Detection Algorithm
This application disects PDF documents. Part of that process is detecting and removing the margins of a page to necessarily ignore irrelavent information. The disection is done use computer vision (python cv2). In particular, images of a sample of pages are taken and overlayed on top of eachother until a general shape of the body of the document is visible. Through a series of image filters this shape is refined. Then the edges of shape are detected and a width/height + offsets are defined for both landscape and portrait pages independently. A bleed is also applied providing minimal and standardized margin. A confidence threshold is checked to ensure accuracy and avoid cutting off parts of the body. 

### PDF Table detection + Conversion to HTML
This application uses a ML modles `microsoft/table-transformer-detection` and `microsoft/table-structure-recognition-v1.1-all` for PDF table detection and structure defining. From there a custom algorithm is used to turn the definition into HTML. The algorithm creates a virtual m×n grid where m is the maximum number of vertical cell boundries, and n is maximum number of horizontal cell boundires. The cells are mapped onto the grid using their width/height + position. Finally, the text is from each cell is extracted using `pymupdf`, and if unsuccessfuly using computer vision (cv2) and tesseract OCR. The grid with each cell's contents is then simply converted to HTML with defined colspan/rowspan. 

### Shunting Yard Algorithm
**This has been replaced with python's `eval` method. See:**
- e31d73d3440136077edc3e01e3127d3c3d50a427 (migrating from Java to Python)
- 47861ac03922a48bf8151b4bcb3bb98df4e0d226 (Replacing with `eval` method)

This application can derive further insights from variables found in the PDF. This is done by computing mathematical equations given the found variables. The equations are written as strings with each variable starting with the `$` character (PHP notation). Variables may consist of numbers, letters (case-sensitive), and underscores. Python math library functions are available such as `pow`, `sin`, `log`, etc. These mathematical expressions are written in the user interface, saved to the database, and computed during the `Expression Evaluation` step. An example equation may be: `$x * log($y_2)`. 

### Unit Conversions
In order to achieve data normalization a conversion algorithm has been implemeted for all extracted numeric parameters. The user is expected to provide a desired unit of measurement from the given parameter. The system will attempt to convert all LLM extractions to this unit of measurement. Conversions are defined in a database table using a `from unit` a `to unit` and an `expression`. To convert from one unit to another the system loads all relevant conversion (of the given unit's dimension) into memory. Then it tries to find a path from the LLM's extracted unit of measurement to the desired unit of measurement. Once the path is found the system chains all expressions results together where one's output becomes the input into the next one until the chain is complete and the desired unit of measurement is achieved. If no path can be found an error message is added to the task object.

### System Distribution and Worker Modularity
This system is flexible in its modularity. Using a master-worker architecture the system can have one worker or many. These workers can be defined on a single host or on many hosts. The workers connect to the message borker (RabbitMQ) using the AMQP protocol. From the user interface (UI) the user can select the worker that each batch of tasks will be sent to. The workers provide information on connection/availability and which steps they are capable of performing (some require hardware acceleration) to the UI. See Celery Log Streaming below to learn how currently executing tasks send information to the frontend.

### Celery Log Streaming
Logs from celery can be streamed back to the angular frontend via RabbitMQ and a websocket. The Logs are volatile, meaning once read they become inaccessible. However, they are persistent in the sense that each must be read exactly once and until they are read they will linger with the message broker. A special token sent via this logs is used to tell the frontend to query the backend for the latest data. 

### Vector + Lucene Searching
This application uses both vector searching and lucene to find the most relavent text for a particular question. The same text-chuncks are used for both searchs, and lucene saves index files to the springboot app's disk for lucene searches. Vectors are created in python and saved to the MariaDB database as a vector object. Vector searches are performed directly in MariaDB using a cosine similary. The available vector sizes are `768`, `1024`, `4096`. Bigger is not necessarily better with embeddings.

### Agentic Prompting
This application uses a agentic flow for prompting LLMs. Instead of single-shot RAG prompting, the system gives the LLM a question and two tools (vector and lucene searching) to find the answer. The LLM has a fixed number of allowed attempts before the application gives up on the question. The LLM may choose to use multiple tools in a single message, including multiple usages of a single tool. Thus, the attempt-limit may not be overly prohibitive. 

### Database Data Integrity
The database uses a series of stored procedures, triggers, and constraint definitions to maintain data integrity. For example, soft deletes are hanled via triggers and hard deletes via constraints. The stored procs are used strategically in the codebase to ensure stale data is discarded before new data is inserted (atomically). 

### Custom Python ORM
Frustration with SQLAlchamey led to creating a custom python ORM which provides way faster query executions + more custom query building. Nowhere is this more apparent than in the `block` object which has embeddings fields that require special mapping to and from MariaDB. This ORM is simply a Base class for each model class and a Column defintion class that each model must define (the `id` and `deleted_at` columns are implied for each model). This ORM supports all CRUD operations. Particularly, saving differentiates between insert and update statements. Finally, there is a batch operation functionality which lets you run a method against all entries in a database query in batches to avoid loading the whole database in memory.

### AgGrid Filters/Sorts to SQL Query
To support server-side filtering/sorting while using the AgGrid community edition this application has a complex process of parsing, interpreting, and then converting each applied filter/sort to valid SQL. This is all done in Java, meaning the AgGrid FilterModel and SortModel objects had to be re-created as Java classes. Ultimately, this feature helps make the UI more useful.