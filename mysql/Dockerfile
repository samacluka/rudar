FROM mariadb:11.8.1-rc

COPY *.sql /docker-entrypoint-initdb.d/
COPY ./my.cnf ~/.my.cnf

EXPOSE 3306