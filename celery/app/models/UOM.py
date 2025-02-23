import logging
logger = logging.getLogger(__name__)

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
        
    @classmethod
    def get_siblings(cls, id) -> List:
        logger.info(f"Getting siblings for UOM with id: {id}")
        
        if id is None:
            return []
        
        connection = get_db_connection()
        if connection is None:
            logger.error("Couldn't establish database connection")
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = f"""SELECT * 
                        FROM uoms 
                        WHERE dimension_id = (SELECT dimension_id FROM uoms WHERE id = %s)
                        AND deleted_at IS NULL
                        """
            cursor.execute(query, (id,))
            siblings = cursor.fetchall()
            return UOM.from_mysql_dict_list(siblings)
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while getting the siblings of uom id:{id}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()