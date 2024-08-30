from typing import List
from sqlalchemy import Column, BigInteger, ForeignKey, String
from sqlalchemy.dialects.mysql import BOOLEAN
from sqlalchemy.orm import relationship, Session
from app import get_db_session
from app.models.Base import Base

class UOM(Base):
    __tablename__ = 'uoms'
    
    VOID = 1

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100))
    pint_name = Column(String(100))
    symbol = Column(String(50))
    pint_symbol = Column(String(50))
    dimension_id = Column(BigInteger, ForeignKey('dimensions.id'))
    from_pint = Column(BOOLEAN)
    
    dimension = relationship("Dimension")
    parameters = relationship('Parameter', back_populates='uom')
    
    def get_unit(self) -> str:
        return self.pint_name or self.name or self.symbol or self.pint_symbol or None
    
    def get_siblings(self) -> List:
        session: Session = get_db_session()
        return session.query(UOM).filter(
            UOM.dimension_id == self.dimension_id,
            UOM.id != self.id,
            UOM.deleted_at.is_(None)
        ).all()