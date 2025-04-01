import json
from app.models.base import Base, Column

class Prompt(Base):
    __tablename__ = 'prompts'

    name = Column('name')
    search_prompt = Column('search_prompt')
    llm_prompt = Column('llm_prompt')
    order_number = Column('order_number')
    
    embedding_768 = Column('embedding_768', to_db_placeholder=lambda: r"Vec_FromText(%s)", from_db_placeholder=lambda: r"VEC_ToText(`embedding_768`) AS embedding_768", to_db_mapper=json.dumps, from_db_mapper=json.loads, nullable=True)
    embedding_1024 = Column('embedding_1024', to_db_placeholder=lambda: r"Vec_FromText(%s)", from_db_placeholder=lambda: r"VEC_ToText(`embedding_1024`) AS embedding_1024", to_db_mapper=json.dumps, from_db_mapper=json.loads, nullable=True)
    embedding_4096 = Column('embedding_4096', to_db_placeholder=lambda: r"Vec_FromText(%s)", from_db_placeholder=lambda: r"VEC_ToText(`embedding_4096`) AS embedding_4096", to_db_mapper=json.dumps, from_db_mapper=json.loads, nullable=True)
    
    similarities = []
    parameters = []
    
    def __init__(self, id=None, deleted_at=None, name=None, search_prompt=None, llm_prompt=None, embedding=None, embedding_768=None, embedding_1024=None, embedding_4096=None, order_number=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.search_prompt = search_prompt
        self.llm_prompt = llm_prompt
        self.embedding = embedding
        self.embedding_768 = embedding_768
        self.embedding_1024 = embedding_1024
        self.embedding_4096 = embedding_4096
        self.order_number = order_number
            
    def __repr__(self):
        return f"Prompt(name={self.name}, search_prompt={self.search_prompt}, llm_prompt={self.llm_prompt}, order_number={self.order_number}, embedding_768.length={len(self.embedding_768) if self.embedding_768 else 0}), embedding_1024.length={len(self.embedding_1024) if self.embedding_1024 else 0}), embedding_4096.length={len(self.embedding_4096) if self.embedding_4096 else 0})"
        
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