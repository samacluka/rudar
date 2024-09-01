from typing import List
from app.models import Block, Report
from app.services.PDFService import get_blocks_with_embeddings
from app.utils.db_util import get_db_connection

class BlocksService:
    
    @staticmethod
    def get_blocks_by_report_id(report_id: int):            
        connection = get_db_connection()
        if connection is None:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            columns = Block.get_columns()
            column_names = ', '.join(columns.values())
            field_map = {v: k for k, v in columns.items()}
            all_instances = []
            
            offset = 0
            rows = [{}]
            while rows:
                query = f"""
                    SELECT {column_names}
                    FROM {Block.__tablename__}
                    WHERE deleted_at IS NULL AND report_id = %s
                    LIMIT {Block._batch_size}
                    OFFSET {offset}
                """
                cursor.execute(query, (report_id,))
                rows = cursor.fetchall()
                all_instances.extend(Block(**{field_map[col]: val for col, val in row.items()}) for row in rows)
                offset += Block._batch_size
            
            return all_instances
        except Exception as e:
            connection.rollback()
            print(f"An error occured while getting all from table {Block.__tablename__}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    @staticmethod
    def extract_and_save_blocks(report: Report) -> List[Block]:
        blocks = BlocksService.get_blocks_by_report_id(report.id)
        if blocks is None or len(blocks) > 0:
            print(f'Found {len(blocks)} blocks in database skipping PDF processing')
            return blocks
        
        print('Extracting blocks')
        blocks = get_blocks_with_embeddings(report)
        blocks = Block.saveAll(blocks)
        return blocks
        