from sqlalchemy import Column, ForeignKey, BigInteger, VARCHAR, BLOB
from sqlalchemy.dialects.mysql import INTEGER, MEDIUMTEXT
from sqlalchemy.orm import relationship
from app.utils.db_util import pack_blob_data, unpack_blob_data
from app.models.Base import Base
from sqlalchemy import event

class Block(Base):
    __tablename__ = 'blocks'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    report_id = Column(BigInteger, ForeignKey('reports.id'), nullable=False)
    page_number = Column(INTEGER(unsigned=True))
    text = Column(MEDIUMTEXT)
    hash = Column(VARCHAR(64))
    _embedding_blob = Column("embedding", BLOB)

    report = relationship("Report")

    def __init__(self, report_id=None, page_number=None, text=None, hash=None, embedding=None): 
        self.report_id = report_id
        self.page_number = page_number
        self.text = text
        self.hash = hash
        self.embedding = embedding

    @property
    def embedding(self):
        if self._embedding is not None:
            return self._embedding
        elif self._embedding_blob is not None:
            self._embedding = unpack_blob_data(self._embedding_blob)
            return self._embedding
        else:
            return None            

    @embedding.setter
    def embedding(self, value):
        self._embedding = value
        self._embedding_blob = pack_blob_data(value)
        
@event.listens_for(Block, 'load')
def receive_load(target, context):
    target._embedding = None