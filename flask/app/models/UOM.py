from typing import List
from sqlalchemy import Column, BigInteger, ForeignKey, String
from sqlalchemy.dialects.mysql import BOOLEAN
from sqlalchemy.orm import relationship, Session
from flask import g
from app.models.Base import Base

class UOM(Base):
    __tablename__ = 'uoms'
    
    VOID = 1

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100))
    pint_name = Column(String(100))
    symbol = Column(String(50))
    pint_symbol = Column(String(50))
    uom_dimension_id = Column(BigInteger, ForeignKey('uom_dimensions.id'))
    from_pint = Column(BOOLEAN)
    
    uom_dimension = relationship("UOMDimension")
    parameters = relationship('Parameter', back_populates='uom')
    
    def get_unit(self) -> str:
        return self.pint_name or self.name or self.symbol or self.pint_symbol or None
    
    def get_siblings(self) -> List:
        session: Session = g.db_session
        return session.query(UOM).filter(
            UOM.uom_dimension_id == self.uom_dimension_id,
            UOM.id != self.id,
            UOM.deleted_at.is_(None)
        ).all()