from sqlalchemy import Column, ForeignKey, BigInteger, String
from sqlalchemy.orm import relationship
from app.models.Base import Base

class Parameter(Base):
    __tablename__ = 'parameters'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    variable_name = Column(String(75), unique=True)
    display_name = Column(String(100))
    short_description = Column(String(250))
    data_type_id = Column(BigInteger, ForeignKey('data_types.id'), nullable=False)
    uom_id = Column(BigInteger, ForeignKey('uoms.id'), nullable=False)
    prompt_id = Column(BigInteger, ForeignKey('prompts.id'))

    data_type = relationship("DataType")
    uom = relationship('UOM', back_populates='parameters')
    prompt = relationship("Prompt")