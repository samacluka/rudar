from typing import List
from app.models.base import Base, Column
from app.utils.db_util import get_db_connection

class UOM(Base):
    __tablename__ = 'uoms'
    
    VOID = 1

    name = Column('name')
    pint_name = Column('pint_name')
    symbol = Column('symbol')
    pint_symbol = Column('pint_symbol')
    dimension_id = Column('dimension_id')
    from_pint = Column('from_pint')
    
    dimension = None
    
    def __init__(self, id=None, deleted_at=None, name=None, pint_name=None, symbol=None, pint_symbol=None, dimension_id=None, from_pint=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.pint_name = pint_name
        self.symbol = symbol
        self.pint_symbol = pint_symbol
        self.dimension_id = dimension_id
        self.from_pint = from_pint
    
    def get_unit(self) -> str:
        return self.pint_name or self.name or self.symbol or self.pint_symbol or None
        
    def get_siblings(self) -> List:
        if self.id is None:
            return []
        
        connection = get_db_connection()
        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = f"SELECT * FROM uoms WHERE dimension_id = %s AND id != %s AND deleted_at IS NULL"
            cursor.execute(query, (self.dimension_id, self.id))
            siblings = cursor.fetchall()
            return UOM.from_dict_list(siblings)
        except Exception as e:
            connection.rollback()
            logging.error(f"An error occured while getting the siblings of uom id:{self.id}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()