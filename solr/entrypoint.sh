#!/bin/bash
set -e

export SOLR_HOST="0.0.0.0"

SOLR_DIR=$(find /opt -maxdepth 1 -type d -name "solr-*" | head -n 1)

if [ -z "$SOLR_DIR" ]; then
  echo "Error: Solr installation directory not found in /opt."
  exit 1
fi

cp -r "$SOLR_DIR/server/solr/configsets/_default/conf/"* "/var/solr/data/$SOLR_CORE/conf/"

/usr/local/bin/replace_env_vars.sh "/var/solr/data/$SOLR_CORE/core.properties"

chown -R solr:solr "/var/solr/data/$SOLR_CORE"
chown -R 8983:8983 /data/pdfs

gosu solr solr-precreate "$SOLR_CORE" "/var/solr/data/$SOLR_CORE/conf"

exec gosu solr "$@"