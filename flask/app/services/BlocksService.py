from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select
from flask import g
from app.models import Block, Report
from app.services.PDFService import get_blocks_with_embeddings
from app.utils.crypto_util import sha256

class BlocksService:
    
    @staticmethod
    def get_blocks_by_report_id(report_id: int):
        all_blocks = []
        batch_size = 100
        offset = 0
        more_records = True
        
        session: Session = g.db_session
                
        try:
            while more_records:
                query = select(Block).filter_by(report_id=report_id, deleted_at=None).limit(batch_size).offset(offset)
                batch = session.execute(query).scalars().all()

                if not batch:
                    more_records = False
                else:
                    all_blocks.extend(batch)
                    offset += batch_size
                    
        except Exception as e:
            session.rollback()
            print(f"Error while inserting blocks: {e}")
        
        return all_blocks
    
    @staticmethod
    def insert_blocks(blocks: List[Block], report_id: int) -> List[Block]:
        inserted: List[Block] = []
        batch_size: int = 100
        
        session: Session = g.db_session
        
        for block in blocks:
            block.report_id = report_id
            block.hash = sha256(block.text)

        try:
            for i in range(0, len(blocks), batch_size):
                batch: List[Block] = blocks[i:i + batch_size]
                session.add_all(batch)
                session.flush()
                inserted.extend(batch)
            
            session.commit()
            print(f"{len(blocks)} record(s) inserted successfully into blocks table")

        except Exception as e:
            session.rollback()
            print(f"Error while inserting blocks: {e}")
        
        return inserted
    
    @staticmethod
    def extract_and_save_blocks(report: Report):
        blocks = BlocksService.get_blocks_by_report_id(report.id)
        if blocks is None or len(blocks) > 0:
            print(f'Found {len(blocks)} blocks in database skipping PDF processing')
            return blocks
        
        print('Extracting blocks')
        blocks = get_blocks_with_embeddings(report.name)
        blocks = BlocksService.insert_blocks(blocks, report.id)
        return blocks
        