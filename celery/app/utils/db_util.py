import logging
logger = logging.getLogger(__name__)

import mysql.connector
from mysql.connector import Error
from app import Config
import struct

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

def pack(data):
    if data == None:
        return None
    else:
        return struct.pack('{}f'.format(len(data)), *data)

def unpack(blob):
    if blob is not None:
        try:
            length = len(blob) // struct.calcsize('f')
            format_string = '{}f'.format(length)
            unpacked_data = struct.unpack(format_string, blob)
            return list(unpacked_data)
        except struct.error as e:
            logger.error(f"Error unpacking blob data: {e}")
            return []
    else:
        return []
    
def is_packed(data):
        try:
            length = len(data) // struct.calcsize('f')
            format_string = '{}f'.format(length)
            struct.unpack(format_string, data)
            return True
        except (struct.error, TypeError):
            return False