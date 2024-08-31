from app.models.base import Base, Column

class DataType(Base):
    __tablename__ = 'data_types'
    
    STRING = 1
    DATE = 2
    NUMBER = 3
    BOOLEAN = 4

    name = Column('name')
    abbreviation = Column('abbreviation')
    description = Column('description')
    
    def __init__(self, id=None, deleted_at=None, name=None, abbreviation=None, description=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.abbreviation = abbreviation
        self.description = description