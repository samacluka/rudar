FROM mariadb:12.2.1-rc

RUN apt-get update && \
    apt-get install -y --no-install-recommends bash gosu && \
    rm -rf /var/lib/apt/lists/*

COPY ./mysql/*.sql /docker-entrypoint-initdb.d/
COPY ./mysql/my.cnf /etc/mysql/conf.d/my.cnf
COPY ./mysql/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh

RUN chown mysql:mysql /docker-entrypoint-initdb.d/*.sql && chmod 644 /docker-entrypoint-initdb.d/*.sql
RUN chown mysql:mysql /usr/local/bin/entrypoint.sh && chmod +x /usr/local/bin/entrypoint.sh
RUN chown mysql:mysql /usr/local/bin/replace_env_vars.sh && chmod +x /usr/local/bin/replace_env_vars.sh

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["mariadbd"]