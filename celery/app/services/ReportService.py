import logging
logger = logging.getLogger(__name__)

from collections import defaultdict

from app.models import Report
from app.services.StorageService import for_each_pdf

from app.utils.db_util import get_db_connection

def get_files_in_db(limit, offset):
    with get_db_connection() as connection:
        if connection is None:
            return None

        try:
            cursor = connection.cursor(dictionary=True)
            files_in_db = defaultdict(set)
            
            query = f"""
                SELECT path, name
                FROM reports
                WHERE is_deleted = 0
                LIMIT %s
                OFFSET %s
            """
            cursor.execute(query, (limit, offset))
            rows = cursor.fetchall()
            
            for row in rows:
                files_in_db[row['path']].add(row['name'])
            
            return files_in_db
        except Exception as e:
            connection.rollback()
            logging.error(f"An error occured while getting file paths and names from DB: {e}")
            return None
        finally:
            cursor.close()

def rescan_drive():
    limit = 10_000 # This code will not work properly if there are more than <limit> files
    offset = 0
    files_in_db = get_files_in_db(limit, offset)

    # If the database is empty, we should scan the drive immediately
    if files_in_db is None or len(files_in_db) == 0:
        for_each_pdf(lambda path, name: create_new_report(path, name))
        return

    while True:
        if files_in_db is None or len(files_in_db) == 0:
            break

        for_each_pdf(lambda path, name: handle_file(path, name, files_in_db))
        offset += limit
        files_in_db = get_files_in_db(limit, offset)

def handle_file(path, name, files_in_db):
    if name not in files_in_db.get(path, set()):
        create_new_report(path, name)

def create_new_report(path, name):
    report = Report(path=path, name=name, is_ignored=False)
    return Report.save(report)