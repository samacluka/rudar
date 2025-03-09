FROM mariadb:11.8.1-rc

COPY *.sql /docker-entrypoint-initdb.d/
COPY ./my.cnf /etc/my.cnf

RUN chown mysql:mysql /etc/my.cnf
RUN chmod 644 /etc/my.cnf