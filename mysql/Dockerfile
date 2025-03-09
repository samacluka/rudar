FROM mariadb:11.8.1-rc

COPY *.sql /docker-entrypoint-initdb.d/
COPY ./my.cnf /etc/mysql/my.cnf
