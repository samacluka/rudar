FROM mariadb:11.8.1

COPY *.sql /docker-entrypoint-initdb.d/

EXPOSE 3306