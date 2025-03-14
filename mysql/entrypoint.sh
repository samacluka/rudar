#!/bin/bash
set -e

export MYSQL_TCP_PORT="$MYSQL_PORT"

# Ensure correct ownership of .my.cnf before running replace_env_vars.sh
if [ -f "/etc/mysql/conf.d/my.cnf" ]; then
  gosu root chmod 644 /etc/mysql/conf.d/my.cnf
  gosu root chown mysql:mysql /etc/mysql/conf.d/my.cnf
fi

# Run replace_env_vars.sh (no changes needed in this script)
echo "Running replace_env_vars.sh"
if [ -f "/etc/mysql/conf.d/my.cnf" ]; then
  gosu root /usr/local/bin/replace_env_vars.sh /etc/mysql/conf.d/my.cnf
fi

# Execute the command passed to the container
exec /usr/local/bin/docker-entrypoint.sh "$@"