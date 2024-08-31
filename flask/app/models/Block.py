from app.models.base import Base, Column
from app.utils.db_util import is_packed, pack, unpack

class Block(Base):
    __tablename__ = 'blocks'

    report_id: int = Column('report_id')
    page_number: int = Column('page_number')
    text: str = Column('text')
    hash: str = Column('hash')
    
    embedding = None
    _embedding_blob = Column('embedding')

    report = None

    def __init__(self, id=None, deleted_at=None, report_id=None, page_number=None, text=None, hash=None, embedding=None): 
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.page_number = page_number
        self.text = text
        self.hash = hash
        self.embedding = embedding

    @property
    def embedding(self):
        if self.embedding is not None:
            return self.embedding
        elif self._embedding_blob is not None:
            return unpack(self._embedding_blob)
        return None

    @embedding.setter
    def embedding(self, value):
        if is_packed(value):
            self.embedding = unpack(value)
            self._embedding_blob = value
        else:
            self.embedding = value
            self._embedding_blob = pack(value)

    @property
    def _embedding_blob(self):
        if self._embedding_blob is not None:
            return self._embedding_blob
        elif self.embedding is not None:
            return pack(self.embedding)
        return None

    @_embedding_blob.setter
    def _embedding_blob(self, value):
        if is_packed(value):
            self.embedding = unpack(value)
            self._embedding_blob = value
        else:
            self.embedding = value
            self._embedding_blob = pack(value)