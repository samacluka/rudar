FROM mysql:8.0

COPY *.sql /docker-entrypoint-initdb.d/
COPY *.cnf /etc/mysql/conf.d/

EXPOSE 3306
