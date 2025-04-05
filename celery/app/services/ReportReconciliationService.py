from pathlib import Path
from typing import Iterator, Set

from app.config import Config
from app.utils.db_util import get_db_connection

class ReportReconciliationService:
    BATCH_SIZE = 1000

    def reconcile(self) -> None:
        if not Config.FILE_STORAGE_LOCATION:
            return

        root_path = Path(Config.FILE_STORAGE_LOCATION)
        disk_file_iterator = self._scan_disk(root_path)
        db_file_iterator = self._fetch_database_files()

        missing_in_db: Set[str] = set()
        missing_on_disk: Set[str] = set()

        disk_files_batch: Set[str] = set()
        for file_path in disk_file_iterator:
            disk_files_batch.add(file_path)
            if len(disk_files_batch) >= self.BATCH_SIZE:
                self._process_batch(disk_files_batch, db_file_iterator, missing_in_db, missing_on_disk)
                disk_files_batch.clear()
        if disk_files_batch:
            self._process_batch(disk_files_batch, db_file_iterator, missing_in_db, missing_on_disk)

        print(f"Files missing in DB: {len(missing_in_db)}")
        self._insert_missing_reports(missing_in_db)

        print(f"Files missing on Disk: {len(missing_on_disk)}")
        self._soft_delete_missing_reports(missing_on_disk)

    def _process_batch(self, disk_batch: Set[str], db_file_iterator: Iterator[str],
                       missing_in_db: Set[str], missing_on_disk: Set[str]) -> None:
        db_batch: Set[str] = set()
        for _ in range(self.BATCH_SIZE):
            try:
                db_file = next(db_file_iterator)
                db_batch.add(db_file)
            except StopIteration:
                break

        missing_in_db.update(disk_batch)
        missing_in_db.difference_update(db_batch)

        missing_on_disk.update(db_batch)
        missing_on_disk.difference_update(disk_batch)

    def _scan_disk(self, root_path: Path) -> Iterator[str]:
        file_list = []
        for path in root_path.rglob('*'):
            if path.is_file() and path.suffix.lower() == '.pdf':
                file_list.append(str(path.absolute()))
        return iter(file_list)

    def _fetch_database_files(self) -> Iterator[str]:
        db_files = []
        offset = 0
        with get_db_connection() as conn:  # Single connection for all batches
            while True:
                with conn.cursor() as cursor:
                    query = """
                        SELECT path, name
                        FROM reports
                        WHERE is_deleted = 0 AND name LIKE %s
                        LIMIT %s
                        OFFSET %s
                    """
                    cursor.execute(query, ('%.pdf', self.BATCH_SIZE, offset))
                    results = cursor.fetchall()
                    if not results:
                        break
                    for path, name in results:
                        full_path = Path(path) / name
                        db_files.append(str(full_path.absolute()))
                    offset += self.BATCH_SIZE
        return iter(db_files)

    def _insert_missing_reports(self, missing_in_db: Set[str]) -> None:
        if not missing_in_db:
            return

        insert_query = """
            INSERT INTO reports (path, name)
            VALUES (%s, %s)
        """
        params = []
        for file_path in missing_in_db:
            path = Path(file_path)
            params.append((str(path.parent), path.name))

        with get_db_connection() as conn:
            with conn.cursor() as cursor:
                cursor.executemany(insert_query, params)
                conn.commit()

    def _soft_delete_missing_reports(self, missing_on_disk: Set[str]) -> None:
        if not missing_on_disk:
            return

        update_query = """
            UPDATE reports
            SET deleted_at = NOW()
            WHERE path = %s AND name = %s
        """
        params = []
        for file_path in missing_on_disk:
            path = Path(file_path)
            params.append((str(path.parent), path.name))

        with get_db_connection() as conn:
            with conn.cursor() as cursor:
                cursor.executemany(update_query, params)
                conn.commit()