import logging
logger = logging.getLogger(__name__)

from app.models.base import Base, Column
from app.utils.db_util import is_packed, pack, unpack, get_db_connection
from app.utils.crypto_util import sha256

class Block(Base):
    __tablename__ = 'blocks'

    report_id: int = Column('report_id')
    page_number: int = Column('page_number')
    _text: str = Column('text', 'text')
    hash: str = Column('hash')
    
    _embedding = None
    _embedding_blob = Column('embedding', 'embedding_blob')

    report = None

    def __init__(self, id=None, deleted_at=None, report_id=None, page_number=None, text=None, hash=None, embedding=None, embedding_blob=None): 
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.page_number = page_number
        
        if text is not None:
            self.text = text
        elif hash is not None:
            self.hash = hash
        else:
            self._text = None
            self.hash = None
        
        if embedding is not None:
            self.embedding = embedding
        elif embedding_blob is not None:
            self.embedding_blob = embedding_blob
        else:
            self._embedding = None
            self._embedding_blob = None
            
    def __repr__(self):
        return f"Block(report_id={self.report_id}, page_number={self.page_number}, text={self.text}, hash={self.hash}, embedding.length={len(self.embedding)})"

    @property
    def embedding(self):
        if self._embedding is not None:
            return self._embedding
        elif self._embedding_blob is not None:
            return unpack(self._embedding_blob)
        return None

    @embedding.setter
    def embedding(self, value):
        if is_packed(value):
            self._embedding = unpack(value)
            self._embedding_blob = value
        else:
            self._embedding = value
            self._embedding_blob = pack(value)

    @property
    def embedding_blob(self):
        if self._embedding_blob is not None:
            return self._embedding_blob
        elif self._embedding is not None:
            return pack(self._embedding)
        return None

    @embedding_blob.setter
    def embedding_blob(self, value):
        if is_packed(value):
            self._embedding = unpack(value)
            self._embedding_blob = value
        else:
            self._embedding = value
            self._embedding_blob = pack(value)
            
    @property
    def text(self):
        return self._text

    @text.setter
    def text(self, value):
        self._text = value
        self.hash = sha256(value)
        
    @classmethod
    def soft_delete_blocks_by_report_id(cls, report_id: int) -> None:
        if(report_id is None):
            return
        
        connection = get_db_connection()
        if connection is None:
            return
        
        try:
            cursor = connection.cursor()
            cursor.execute("CALL _delete_blocks_by_report(%s);", (report_id,))
            connection.commit()
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while calling the _soft_delete_blocks_by_report stored procedure with report_id = {report_id}: {e}")
        finally:
            cursor.close()
            connection.close()