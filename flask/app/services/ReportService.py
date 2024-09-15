from collections import defaultdict
from typing import List
import pandas as pd

from app.models import Report
from app.services.StorageService import for_each_pdf

from app.utils.db_util import get_db_connection

def get_files_in_db(limit, offset):
    connection = get_db_connection()
    if connection is None:
        return None

    try:
        cursor = connection.cursor(dictionary=True)
        files_in_db = defaultdict(set)
        
        query = f"""
            SELECT path, name
            FROM reports
            WHERE deleted_at IS NULL
            LIMIT %s
            OFFSET %s
        """
        cursor.execute(query, (limit, offset))
        rows = cursor.fetchall()
        
        for path, name in rows:
            files_in_db[path].add(name)
        
        return files_in_db
    except Exception as e:
        connection.rollback()
        logging.error(f"An error occured while getting by report and prompt ids from table similarities: {e}")
        return None
    finally:
        cursor.close()
        connection.close()

def rescan_drive():
    limit = 5000
    offset = 0
    while offset < 1_000_000: # unlikely to have a million files
        files_in_db = get_files_in_db(limit, offset)
        if len(files_in_db) > 0:
            break
        for_each_pdf(lambda path, name: handle_file(path, name, files_in_db))
        offset += limit

def handle_file(path, name, files_in_db):
    if path in files_in_db:
        if name not in files_in_db[path]:
            create_new_report(path, name)
    else:
        create_new_report(path, name)
        
def create_new_report(path, name):
    report = Report(path=path, name=name, is_ignored=False)
    return Report.save(report)