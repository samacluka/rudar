#!/bin/bash
set -e

/usr/local/bin/replace_env_vars.sh /etc/nginx/nginx.conf

exec "$@"