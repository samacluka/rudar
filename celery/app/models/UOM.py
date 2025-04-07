import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.base import Base, Column

class UOM(Base):
    __tablename__ = 'uoms'
    
    VOID = 1

    name = Column('name')
    symbol = Column('symbol')
    dimension_id = Column('dimension_id')
    
    dimension = None
    
    def __init__(self, id=None, deleted_at=None, name=None, symbol=None, dimension_id=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.symbol = symbol
        self.dimension_id = dimension_id
    
    def get_unit(self) -> str:
        return self.name or self.symbol or None
        
    @classmethod
    def get_siblings(cls, id) -> List:
        logger.info(f"Getting siblings for UOM with id: {id}")
        
        if id is None:
            return []
        
        query = f"""SELECT * 
                    FROM uoms 
                    WHERE dimension_id = (SELECT dimension_id FROM uoms WHERE id = %s)
                    AND is_deleted = 0
                    """
        return UOM.execute_select_query(query, (id,))