#!/bin/bash
set -e

# Wait for database to be ready
echo "Waiting for database at $SUPERSET_META_HOST:$SUPERSET_META_PORT..."
counter=0
max_retries=60
while ! (echo > /dev/tcp/$SUPERSET_META_HOST/$SUPERSET_META_PORT) 2>/dev/null; do
  counter=$((counter+1))
  echo "Database is down. #$counter"

  if [ "$counter" -ge "$max_retries" ]; then
    echo "ERROR: Database did not start within $max_retries seconds. Exiting..."
    exit 1
  fi

  sleep 1
done
echo "Database is up."

# Upgrade the database
echo "Running database migrations..."
superset db upgrade

# Check if an admin user exists, if not, create one
echo "Creating an admin user if not exists..."
superset fab create-admin --username luka --firstname Luka --lastname Samac --email luka.samac@rudar.ca --password luka || true
superset fab create-admin --username max --firstname Max --lastname Hajdecki --email max.hajdecki@rudar.ca --password max || true
superset fab create-admin --username justin --firstname Justin --lastname Ballaro --email justin.ballaro@rudar.ca --password justin || true

# Load example data (optional)
if [ "$SUPERSET_LOAD_EXAMPLES" = "true" ]; then
  echo "Loading example data..."
  superset load_examples
fi

# Initialize roles and permissions
echo "Initializing roles and permissions..."
superset init

# Execute the CMD passed to the container
echo "Starting Superset..."
SUPERSET_PORT=${SUPERSET_PORT:-8088}
exec gunicorn -w 1 -b 0.0.0.0:$SUPERSET_PORT --timeout 60 wsgi:app
