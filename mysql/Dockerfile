FROM mysql:8.0

COPY 01-create.sql /docker-entrypoint-initdb.d/
COPY 02-insert.sql /docker-entrypoint-initdb.d/

EXPOSE 3306
