import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.base import Base, Column
from app.models.UOM import UOM

class Dimension(Base):
    __tablename__ = 'dimensions'
    
    VOID = 1

    name = Column('name')
    
    def __init__(self, id=None, deleted_at=None, name=None):
        super().__init__(id, deleted_at)
        self.name = name
        
    @classmethod
    def get_uoms(cls, id) -> List:
        if id is None:
            return []
        
        query = f"SELECT * FROM uoms WHERE dimension_id = %s AND is_deleted = 0"
        return UOM.execute_select_query(query, (id,))