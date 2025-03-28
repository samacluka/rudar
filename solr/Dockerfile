FROM solr:9.7

USER root

ARG SOLR_CORE

RUN mkdir -p /var/solr/data/${SOLR_CORE}/conf /tmp/solr-upload

COPY ./solr/jetty-multipart.xml /opt/solr/server/etc/
COPY ./solr/core/conf/* /var/solr/data/${SOLR_CORE}/conf/
COPY ./solr/core/core.properties /var/solr/data/${SOLR_CORE}/core.properties
COPY ./solr/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh

RUN chown solr:solr /tmp/solr-upload && chmod 777 /tmp/solr-upload
RUN chown solr:solr /usr/local/bin/entrypoint.sh && chmod +x /usr/local/bin/entrypoint.sh
RUN chown solr:solr /usr/local/bin/replace_env_vars.sh && chmod +x /usr/local/bin/replace_env_vars.sh

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["solr-foreground", "-c", "-Dsolr.ltr.enabled=true", "-Dsolr.jetty.request.header.size=65536", "-Djava.io.tmpdir=/tmp/solr-upload"]