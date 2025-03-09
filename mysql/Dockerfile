FROM mariadb:11.8.1-rc

COPY ./mysql/*.sql /docker-entrypoint-initdb.d/
COPY ./mysql/my.cnf /etc/mysql/my.cnf
COPY ./mysql/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh

RUN apt-get update && \
    apt-get install -y --no-install-recommends bash && \
    rm -rf /var/lib/apt/lists/*
RUN chmod +x /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/replace_env_vars.sh

RUN chown mysql:mysql /etc/mysql/my.cnf
RUN chmod 644 /etc/mysql/my.cnf

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["mariadbd", "--defaults-file=/etc/mysql/my.cnf"]