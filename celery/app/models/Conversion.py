import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.base import Base, Column

class Conversion(Base):
    __tablename__ = 'conversions'

    from_uom_id = Column('from_uom_id')
    to_uom_id = Column('to_uom_id')
    expression = Column('expression')
    
    def __init__(self, id=None, deleted_at=None, from_uom_id=None, to_uom_id=None, expression=None):
        super().__init__(id, deleted_at)
        self.from_uom_id = from_uom_id
        self.to_uom_id = to_uom_id
        self.expression = expression
        
    @classmethod
    def get_conversions(cls, uom_id) -> List:
        if id is None:
            return []
        
        query = f"""
            SELECT *
            FROM conversions
            WHERE from_uom_id = %s
                AND NOT(is_deleted)
            """
        return Conversion.execute_select_query(query, (uom_id,))