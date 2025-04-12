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
            WITH RECURSIVE connected_uoms(uom_id) AS (
                SELECT id 
                FROM uoms 
                WHERE id = %s AND NOT(is_deleted)
                
                UNION
                
                SELECT u_to.id
                FROM conversions c
                JOIN connected_uoms cu ON c.from_uom_id = cu.uom_id
                JOIN uoms u_to ON u_to.id = c.to_uom_id AND NOT(u_to.is_deleted)
                WHERE NOT(c.is_deleted)
                
                UNION
                
                SELECT u_from.id
                FROM conversions c
                INNER JOIN connected_uoms cu ON c.to_uom_id = cu.uom_id
                INNER JOIN uoms u_from ON u_from.id = c.from_uom_id AND u_from.deleted_at IS NULL
                WHERE c.deleted_at IS NULL
            )
            
            SELECT c.*
            FROM conversions c
            WHERE NOT(c.is_deleted)
            AND ( c.from_uom_id IN (SELECT uom_id FROM connected_uoms) OR c.to_uom_id IN (SELECT uom_id FROM connected_uoms) );
            """
        return Conversion.execute_select_query(query, (uom_id,))