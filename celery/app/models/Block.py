import logging
logger = logging.getLogger(__name__)

import json
from app.models.base import Base, Column

class Block(Base):
    __tablename__ = 'blocks'

    report_id: int = Column('report_id')
    page_number: int = Column('page_number')
    text: str = Column('text')
    
    embedding_768 = Column('embedding_768', vector_size=768)
    embedding_1024 = Column('embedding_1024', vector_size=1024)
    embedding_4096 = Column('embedding_4096', vector_size=4096)

    report = None

    def __init__(self, id=None, deleted_at=None, report_id=None, page_number=None, text=None, embedding=None, embedding_768=None, embedding_1024=None, embedding_4096=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.page_number = page_number
        self.text = text
        self.embedding = embedding
        self.embedding_768 = embedding_768
        self.embedding_1024 = embedding_1024
        self.embedding_4096 = embedding_4096
            
    def __repr__(self):
        return f"Block(report_id={self.report_id}, page_number={self.page_number}, text={self.text}, embedding_768.length={len(self.embedding_768) if self.embedding_768 else 0}), embedding_1024.length={len(self.embedding_1024) if self.embedding_1024 else 0}), embedding_4096.length={len(self.embedding_4096) if self.embedding_4096 else 0})"
        
    @property
    def embedding(self):
        if hasattr(self, 'embedding_768') and self.embedding_768:
            return self.embedding_768
        elif hasattr(self, 'embedding_1024') and self.embedding_1024:
            return self.embedding_1024
        elif hasattr(self, 'embedding_4096') and self.embedding_4096:
            return self.embedding_4096
        return None

    @embedding.setter
    def embedding(self, value):
        if value is None:
            self.embedding_768 = None
            self.embedding_1024 = None
            self.embedding_4096 = None
        elif len(value) == 768:
            self.embedding_768 = value
        elif len(value) == 1024:
            self.embedding_1024 = value
        elif len(value) == 4096:
            self.embedding_4096 = value
        else:
            raise ValueError('Vector must be of length 768, 1024, or 4096')

    @classmethod
    def beforeInsertHook(cls, connection, insert_instances):
        logger.info(f"Deleting old blocks by report")
        cursor = connection.cursor()
        seen = set()
        update_query = f"CALL _delete_blocks_by_report(%s);"
        for instance in insert_instances:
            values = (instance.report_id,)
            if values in seen or not all(values):
                logger.info(f"Skipping deletion hook for: {values}")
                continue
            seen.add(values)
            cursor.execute(update_query, values)
            
    @classmethod
    def afterInsertOrUpdateHook(cls, connection, instances):
        logger.info(f"Updating report flags")
        cursor = connection.cursor()
        seen = set()
        update_query = f"CALL _update_report_flags(%s);"
        for instance in instances:
            values = (instance.report_id,)
            if values in seen or not all(values):
                logger.info(f"Skipping deletion hook for: {values}")
                continue
            seen.add(values)
            cursor.execute(update_query, values)