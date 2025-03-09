#!/bin/bash
set -e

/usr/local/bin/replace_env_vars.sh /etc/mysql/my.cnf

exec gosu mysql "$@"