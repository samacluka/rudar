FROM apache/superset:latest

USER root

RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends \
        python3-dev \
        default-libmysqlclient-dev \
        pkg-config \
        build-essential && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN pip install pymysql mysqlclient

COPY ./assets/*.svg /app/superset/static/assets/images/

USER superset
