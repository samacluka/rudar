FROM apache/tika:latest-full

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    tesseract-ocr \
    tesseract-ocr-eng &&\
    rm -rf /var/lib/apt/lists/*

COPY ./tika/tika-config.xml /tika-config.xml

ENTRYPOINT [ "/bin/sh", "-c", "exec java -cp \"/customocr:/tika-server-standard-${TIKA_VERSION}.jar:/tika-extras/*\" org.apache.tika.server.core.TikaServerCli -h 0.0.0.0 $$0 $$@" ]