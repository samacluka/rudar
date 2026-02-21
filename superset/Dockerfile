FROM apache/superset:latest

ARG SUPERSET_PORT
ENV SUPERSET_PORT=${SUPERSET_PORT}

USER root

RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        python3-dev \
        default-libmysqlclient-dev \
        pkg-config \
        build-essential && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN update-ca-certificates
RUN /app/.venv/bin/pip install pymysql mysqlclient

COPY ./superset/wsgi.py /app/wsgi.py
COPY ./superset/superset_config.py /app/superset_config.py
COPY ./superset/assets/*.svg /app/superset/static/assets/images/
COPY ./superset/entrypoint.sh /app/entrypoint.sh

RUN chmod +x /app/entrypoint.sh

USER superset

ENTRYPOINT ["/app/entrypoint.sh"]
CMD []
