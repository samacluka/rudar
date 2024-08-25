from typing import List
from sqlalchemy import Column, Integer, BigInteger, BLOB, Text
from app.utils.db_util import pack_blob_data, unpack_blob_data
from sqlalchemy import event

from app.models.Base import Base
from app.models.Similarity import Similarity
from app.models.Parameter import Parameter

class Prompt(Base):
    __tablename__ = 'prompts'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    search_prompt = Column(Text)
    _search_embedding_blob = Column("search_embedding", BLOB)
    llm_prompt = Column(Text)
    order_number = Column(Integer, nullable=False)
    
    def __init__(self):
        self.similarities: List[Similarity] = []
        self.parameters: List[Parameter] = []
        self._search_embedding = None
    
    @property
    def search_embedding(self):    
        if self._search_embedding is not None:
            return self._search_embedding
        elif self._search_embedding_blob is not None:
            self._search_embedding = unpack_blob_data(self._search_embedding_blob)
            return self._search_embedding
        else:
            return None            

    @search_embedding.setter
    def search_embedding(self, value):
        self._search_embedding = value
        self._search_embedding_blob = pack_blob_data(value)


@event.listens_for(Prompt, 'load')
def receive_load(target, context):
    target._search_embedding = None