import json
from app.models.base import Base, Column

class Prompt(Base):
    __tablename__ = 'prompts'

    name = Column('name')
    text = Column('text')
    order_number = Column('order_number')
    
    similarities = []
    parameters = []
    chained_answers = []
    
    def __init__(self, id=None, deleted_at=None, name=None, text=None, order_number=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.text = text
        self.order_number = order_number
            
    def __repr__(self):
        return f"Prompt(name={self.name}, text={self.text}, order_number={self.order_number})"