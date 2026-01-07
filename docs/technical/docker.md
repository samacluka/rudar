< [Table of Contents](./technical.md)

# Docker Compose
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

Simply run `docker-compose -f <compose file name>.yml`