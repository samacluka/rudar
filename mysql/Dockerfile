FROM mariadb:11.8.1-rc

COPY ./mysql/*.sql /docker-entrypoint-initdb.d/
COPY ./mysql/my.cnf /etc/my.cnf
COPY ./mysql/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh

RUN apt-get update && \
    apt-get install -y --no-install-recommends bash && \
    rm -rf /var/lib/apt/lists/*
RUN chmod +x /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/replace_env_vars.sh

RUN /usr/local/bin/replace_env_vars.sh /etc/my.cnf

RUN chown mysql:mysql /etc/my.cnf
RUN chmod 644 /etc/my.cnf

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["mysqld"]