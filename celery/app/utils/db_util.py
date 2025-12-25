import logging
logger = logging.getLogger(__name__)

from contextlib import contextmanager
import mysql.connector.pooling
from app import Config

dbconfig = {
    "host":     getattr(Config, "MYSQL_HOST", "localhost"),
    "port":     int(getattr(Config, "MYSQL_PORT", 3306) or 3306),
    "database": getattr(Config, "MYSQL_DATABASE", "rudar"),
    "user":     getattr(Config, "MYSQL_USER", None),
    "password": getattr(Config, "MYSQL_PASSWORD", None)
}

connection_pool = mysql.connector.pooling.MySQLConnectionPool(
    pool_name="rudar_pool",
    pool_size=5,
    **dbconfig
)

@contextmanager
def get_db_connection():
    connection = None
    try:
        connection = connection_pool.get_connection()
        yield connection
    except mysql.connector.Error as e:
        logger.error(f"Error while connecting to MySQL: {e}")
        raise
    finally:
        if connection:
            connection.close()
