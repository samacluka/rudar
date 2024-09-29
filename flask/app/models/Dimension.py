import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models.base import Base, Column
from app.models.UOM import UOM
from app.utils.db_util import get_db_connection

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
        
        connection = get_db_connection()
        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            query = f"SELECT * FROM uoms WHERE dimension_id = %s AND deleted_at IS NULL"
            cursor.execute(query, (id,))
            siblings = cursor.fetchall()
            return UOM.from_mysql_dict_list(siblings)
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while getting the uoms of dimension_id: {id}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()