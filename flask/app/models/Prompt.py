from typing import List
from app.models.base import Base, Column
from app.utils.db_util import pack, unpack, is_packed

class Prompt(Base):
    __tablename__ = 'prompts'

    search_prompt = Column('search_prompt')
    search_embedding = None
    _search_embedding_blob = Column('search_embedding')
    llm_prompt = Column('llm_prompt')
    order_number = Column('order_number')
    
    similarities = []
    parameters = []
    
    def __init__(self, id=None, deleted_at=None, search_prompt=None, search_embedding=None, llm_prompt=None, order_number=None):
        super().__init__(id, deleted_at)
        self.search_prompt = search_prompt
        self.search_embedding = search_embedding
        self.llm_prompt = llm_prompt
        self.order_number = order_number
    
    @property
    def search_embedding(self):
        if self.search_embedding is not None:
            return self.search_embedding
        elif self._search_embedding_blob is not None:
            return unpack(self._search_embedding_blob)
        return None

    @search_embedding.setter
    def search_embedding(self, value):
        if is_packed(value):
            self.search_embedding = unpack(value)
            self._search_embedding_blob = value
        else:
            self.search_embedding = value
            self._search_embedding_blob = pack(value)

    @property
    def _search_embedding_blob(self):
        if self._search_embedding_blob is not None:
            return self._search_embedding_blob
        elif self.search_embedding is not None:
            return pack(self.search_embedding)
        return None

    @_search_embedding_blob.setter
    def _search_embedding_blob(self, value):
        if is_packed(value):
            self.search_embedding = unpack(value)
            self._search_embedding_blob = value
        else:
            self.search_embedding = value
            self._search_embedding_blob = pack(value)