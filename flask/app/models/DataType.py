from sqlalchemy import Column, BigInteger, String, Text
from app.models.Base import Base

class DataType(Base):
    __tablename__ = 'data_types'
    
    STRING = 1
    DATE = 2
    NUMBER = 3
    BOOLEAN = 4

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(250))
    abbreviation = Column(String(50))
    description = Column(Text)