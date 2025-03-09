#!/bin/bash
set -e

/usr/local/bin/replace_env_vars.sh /etc/my.cnf

exec gosu mysql mariadbd "$@"