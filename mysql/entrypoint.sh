#!/bin/bash
set -e

export MYSQL_TCP_PORT="$MYSQL_PORT"

if [ -f "/etc/mysql/conf.d/my.cnf" ]; then
  gosu root chmod 644 /etc/mysql/conf.d/my.cnf
  gosu root chown mysql:mysql /etc/mysql/conf.d/my.cnf
fi

if [ -f "/etc/mysql/conf.d/my.cnf" ]; then
  gosu root /usr/local/bin/replace_env_vars.sh /etc/mysql/conf.d/my.cnf
fi

if [ -f "/docker-entrypoint-initdb.d/01-create.sql" ]; then
  gosu root /usr/local/bin/replace_env_vars.sh /docker-entrypoint-initdb.d/01-create.sql
  gosu root chmod 644 /docker-entrypoint-initdb.d/01-create.sql
  gosu root chown mysql:mysql /docker-entrypoint-initdb.d/01-create.sql
  gosu root cat /docker-entrypoint-initdb.d/01-create.sql # log create script
fi

exec /usr/local/bin/docker-entrypoint.sh "$@"