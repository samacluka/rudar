import logging
logger = logging.getLogger(__name__)

from contextlib import contextmanager
import mysql.connector.pooling
from app import Config

dbconfig = {
    "host":     Config.MYSQL_HOST,
    "port":     Config.MYSQL_PORT,
    "database": Config.MYSQL_DATABASE,
    "user":     Config.MYSQL_USER,
    "password": Config.MYSQL_PASSWORD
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
