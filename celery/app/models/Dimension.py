import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.base import Base, Column
from app.models.UOM import UOM

class Dimension(Base):
    __tablename__ = 'dimensions'
    
    VOID = 1

    name = Column('name')
    pint_name = Column('pint_name')
    from_pint = Column('from_pint')
    
    def __init__(self, id=None, deleted_at=None, name=None, pint_name=None, from_pint=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.pint_name = pint_name
        self.from_pint = from_pint
        
    @classmethod
    def get_uoms(cls, id) -> List:
        if id is None:
            return []
        
        query = f"SELECT * FROM uoms WHERE dimension_id = %s AND is_deleted = 0"
        return UOM.execute_select_query(query, (id,))