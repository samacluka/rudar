import logging
logger = logging.getLogger(__name__)

import mysql.connector
from mysql.connector import Error
from app import Config

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host        = Config.MYSQL_HOST,
            database    = Config.MYSQL_DATABASE,
            user        = Config.MYSQL_USER,
            password    = Config.MYSQL_PASSWORD
        )
        return connection
    except Error as e:
        logger.error(f"Error while connecting to MySQL: {e}")
        return None
