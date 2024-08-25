from sqlalchemy import Column, BigInteger, String
from sqlalchemy.dialects.mysql import BOOLEAN
from app.models.Base import Base

class UOMDimension(Base):
    __tablename__ = 'uom_dimensions'
    
    VOID = 1

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100))
    pint_name = Column(String(100))
    from_pint = Column(BOOLEAN)