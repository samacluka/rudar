< [Table of Contents](./technical.md)

# System Design

## Architecture
The system has six main components.
- Angular [v21] (frontend)
- Springboot [3.2.5] | Java [21] (backend)
- MariaDB [11.8.1] (database)
- RabbitMQ [4.0.6] (message broker)
- Celery [5.4.0] | Python [3.11] (LRO executor)
- Apache Superset [Latest]

![System Architecture](./imgs/SystemArchitecture.svg)

## Database UML
![System Architecture](./imgs/UML.svg)