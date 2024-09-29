import logging
logger = logging.getLogger(__name__)

from typing import List, Dict, Any
import pandas as pd
from app.utils.db_util import get_db_connection
from .Column import Column

class Base:
    id = Column('id')
    deleted_at = Column('deleted_at')
    
    _batch_size = 100
    _columns = None

    def __init__(self, id=None, deleted_at=None):
        self.id = id
        self.deleted_at = deleted_at
        
    ###################### SQL ######################
    ###################### SQL ######################
    ###################### SQL ######################

    @classmethod
    def get_columns(cls):
        """
        Get a dictionary of class attributes mapped to their corresponding database column names.
        """
        if cls._columns is not None:
            return cls._columns
        
        columns = {}
        columns['id'] = cls.id.field_name
        columns['deleted_at'] = cls.deleted_at.field_name
        for attribute_name, attribute_value in vars(cls).items():
            if isinstance(attribute_value, Column):
                columns[attribute_value.aliased_name] = attribute_value.field_name
        cls._columns = columns
        return cls._columns

    @classmethod
    def getById(cls, id):
        row = cls.getByIds([id])
        return row[0] if row else None

    @classmethod
    def getByIds(cls, ids: List[int]):
        if not ids:
            return []

        connection = get_db_connection()
        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)
            columns = cls.get_columns()
            column_names = ', '.join(columns.values())
            all_instances = []

            for i in range(0, len(ids), cls._batch_size):
                batch = ids[i:i + cls._batch_size]
                placeholders = ', '.join(['%s'] * len(batch))
                query = f"SELECT {column_names} FROM {cls.__tablename__} WHERE id IN ({placeholders})"
                cursor.execute(query, tuple(batch))
                rows = cursor.fetchall()
                all_instances.extend(cls.from_mysql_dict_list(rows))

            return all_instances
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while getting from table {cls.__tablename__} for ids {batch}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()

    @classmethod
    def getAll(cls, excludeDeleted=True):
        connection = get_db_connection()
        if connection is None:
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            columns = cls.get_columns()
            column_names = ', '.join(columns.values())
            all_instances = []
            
            offset = 0
            rows = [{}] # default to 1 element list to emulate a do-while
            while rows:
                query = f"""
                    SELECT {column_names} 
                    FROM {cls.__tablename__}
                    { "WHERE deleted_at IS NULL" if excludeDeleted else "" }
                    LIMIT {cls._batch_size} OFFSET {offset}
                """
                cursor.execute(query)
                rows = cursor.fetchall()
                all_instances.extend(cls.from_mysql_dict_list(rows))
                offset += cls._batch_size
            
            return all_instances
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while getting all from table {cls.__tablename__}: {e}")
            return []
        finally:
            cursor.close()
            connection.close()

    def save(self):
        saved = self.__class__.saveAll([self])
        return saved[0] if saved is not None and len(saved) > 0 else None

    @classmethod
    def saveAll(cls, all_instances):
        if not all_instances:
            return []

        connection = get_db_connection()
        if connection is None:
            return []

        try:
            cursor = connection.cursor()
            columns = cls.get_columns()
            
            insert_columns = ', '.join(columns.values())
            placeholders = ', '.join(['%s'] * len(columns))
            insert_query = f"INSERT INTO {cls.__tablename__} ({insert_columns}) VALUES ({placeholders})"

            update_columns = ', '.join([f"{col} = %s" for col in columns.values()])
            update_query = f"UPDATE {cls.__tablename__} SET {update_columns} WHERE id = %s"

            if hasattr(cls, 'beforeInsertHook'):
                all_insert_instances = [inst for inst in all_instances if inst.id is None]
                if len(all_insert_instances) > 0:
                    cls.beforeInsertHook(connection, all_insert_instances)

            for i in range(0, len(all_instances), cls._batch_size):
                batch = all_instances[i:i + cls._batch_size]
                insert_values = []
                insert_instances = []
                update_instances = []

                for instance in batch:
                    if instance.id is None:
                        values = tuple(getattr(instance, field) for field in columns.keys())
                        insert_values.append(values)
                        insert_instances.append(instance)
                    else:
                        update_instances.append(instance)

                # Execute single INSERT statement for the batch
                if insert_values:    
                    cursor.executemany(insert_query, insert_values)
                    
                    idx = 0
                    for instance in batch:
                        if instance.id is None:
                            instance.id = cursor.lastrowid + idx
                            idx += 1

                # Execute individual UPDATE statements
                for instance in update_instances:
                    values = tuple(getattr(instance, field) for field in columns.keys()) + (instance.id,)
                    cursor.execute(update_query, values)

                connection.commit()
            return all_instances
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while saving to table {cls.__tablename__}: {e}")
            logger.error(f"Columns: {columns}")
            logger.error(f"First insert: {insert_instances[0] if len(insert_instances) > 0 else None}")
            logger.error(f"First update: {update_instances[0] if len(update_instances) > 0 else None}")
            return []
        finally:
            cursor.close()
            connection.close()

    def delete(self, hard=True):
        self.__class__.deleteById(self.id, hard)
            
    @classmethod
    def deleteAll(cls, all_instances, hard=True):
        ids = [instance.id for instance in all_instances]
        cls.deleteByIds(ids, hard)

    @classmethod
    def deleteById(cls, id, hard=True):
        cls.deleteByIds([id], hard)

    @classmethod
    def deleteByIds(cls, ids, hard=True):
        if not ids:
            return
        
        connection = get_db_connection()
        if connection is None:
            return
        
        try:
            cursor = connection.cursor()
            for i in range(0, len(ids), cls._batch_size):
                batch = ids[i:i + cls._batch_size]
                placeholders = ', '.join(['%s'] * len(batch))
                if hard:
                    query = f"DELETE FROM {cls.__tablename__} WHERE id IN ({placeholders}) AND deleted_at IS NULL"
                else:
                    query = f"UPDATE {cls.__tablename__} SET deleted_at = CURRENT_TIMESTAMP() WHERE id IN ({placeholders}) AND deleted_at IS NULL"
                cursor.execute(query, tuple(batch))
            connection.commit()
        except Exception as e:
            connection.rollback()
            logger.error(f"An error occured while deleting from table {cls.__tablename__} by ids {batch}: {e}")
            return
        finally:
            cursor.close()
            connection.close()

    
    ###################### HELPERS ######################
    ###################### HELPERS ######################
    ###################### HELPERS ######################
    
    def from_mysql_dict(self, data_dict):
        """Populate the model's fields from a dictionary using mapped column names."""
        columns = self.__class__.get_columns()
        field_names = {v: k for k, v in columns.items()}  # Reverse mapping: field_name -> alias
        for key, value in data_dict.items():
            if key in field_names:  # Check if key is a database column name
                model_attr = field_names[key]
                setattr(self, model_attr, value)

    @classmethod
    def from_mysql_dict_list(cls, dict_list):
        """Create a list of model instances from a list of dictionaries using mapped column names."""
        instances = []
        for data_dict in dict_list:
            instance = cls()  # Create a new instance of the model (cls refers to the subclass)
            instance.from_mysql_dict(data_dict)  # Populate the instance
            instances.append(instance)
        return instances
    
    #########################
    ### EMBEDDING HELPERS ###
    #########################
    
    def to_dict(self) -> Dict[str, Any]:
        columns = self.__class__.get_columns() # Mapping: model alias -> attr
        return {field_name: getattr(self, field_name, None) for alias, field_name in columns.items()}
    
    @classmethod
    def from_dict(cls, data_dict: Dict[str, Any]) -> Any:
        columns = cls.get_columns() # Mapping: model alias -> attr
        instance = cls()
        for alias, field_name in columns.items():
            setattr(instance, field_name, data_dict.get(field_name, None))
        return instance
    
    @classmethod
    def to_dict_list(cls, instances: List[Any]) -> List[Dict[str, Any]]:
        return [instance.to_dict() for instance in instances]
    
    @classmethod
    def from_dict_list(cls, data_dicts: List[Dict[str, Any]]) -> List[Any]:
        return [cls.from_dict(dict) for dict in data_dicts]

    @classmethod
    def from_dataframe(cls, df: pd.DataFrame) -> List[Any]:
        return cls.from_dict_list(df.to_dict('records'))
    
    @classmethod
    def to_dataframe(cls, instances: List) -> pd.DataFrame:
        return pd.DataFrame(cls.to_dict_list(instances))
