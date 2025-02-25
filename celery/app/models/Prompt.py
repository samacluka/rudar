from typing import List
from app.models.base import Base, Column
from app.utils.db_util import pack, unpack, is_packed

class Prompt(Base):
    __tablename__ = 'prompts'

    name = Column('name')
    search_prompt = Column('search_prompt')
    _search_embedding = None
    _search_embedding_blob = Column('search_embedding', 'search_embedding_blob')
    llm_prompt = Column('llm_prompt')
    order_number = Column('order_number')
    
    similarities = []
    parameters = []
    
    def __init__(self, id=None, deleted_at=None, name=None, search_prompt=None, search_embedding=None, search_embedding_blob=None, llm_prompt=None, order_number=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.search_prompt = search_prompt
        self.search_embedding = search_embedding
        self.llm_prompt = llm_prompt
        self.order_number = order_number
        
        if search_embedding is not None:
            self.search_embedding = search_embedding
        elif search_embedding_blob is not None:
            self.search_embedding_blob = search_embedding_blob
        else:
            self._search_embedding = None
            self._search_embedding_blob = None
            
    def __repr__(self):
        return f"Prompt(name={self.name}, search_prompt={self.search_prompt}, llm_prompt={self.llm_prompt}, order_number={self.order_number}, search_embedding.length={len(self.search_embedding) if self.search_embedding else 0})"
    
    @property
    def search_embedding(self):
        if self._search_embedding is not None:
            return self._search_embedding
        elif self._search_embedding_blob is not None:
            return unpack(self._search_embedding_blob)
        return None

    @search_embedding.setter
    def search_embedding(self, value):
        if is_packed(value):
            self._search_embedding = unpack(value)
            self._search_embedding_blob = value
        else:
            self._search_embedding = value
            self._search_embedding_blob = pack(value)

    @property
    def search_embedding_blob(self):
        if self._search_embedding_blob is not None:
            return self._search_embedding_blob
        elif self._search_embedding is not None:
            return pack(self._search_embedding)
        return None

    @search_embedding_blob.setter
    def search_embedding_blob(self, value):
        if is_packed(value):
            self._search_embedding = unpack(value)
            self._search_embedding_blob = value
        else:
            self._search_embedding = value
            self._search_embedding_blob = pack(value)