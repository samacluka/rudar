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
        columns['id'] = cls.id.db_column_name
        columns['deleted_at'] = cls.deleted_at.db_column_name
        for attribute_name, attribute_value in vars(cls).items():
            if isinstance(attribute_value, Column):
                if attribute_value.cls_attribute_name is not None:
                    columns[attribute_value.cls_attribute_name] = attribute_value.db_column_name
                else:
                    columns[attribute_name] = attribute_value.db_column_name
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
                field_map = {v: k for k, v in columns.items()}
                all_instances.extend(cls(**{field_map[col]: val for col, val in row.items()}) for row in rows)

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
            field_map = {v: k for k, v in columns.items()}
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
                all_instances.extend(cls(**{field_map[col]: val for col, val in row.items()}) for row in rows)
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
                    if hasattr(cls, 'beforeInsertHook'):
                        cls.beforeInsertHook(connection, insert_instances)
                        
                    insert_query = f"INSERT INTO {cls.__tablename__} ({insert_columns}) VALUES ({placeholders})"
                    cursor.executemany(insert_query, insert_values)
                    
                    idx = 0
                    for instance in batch:
                        if instance.id is None:
                            instance.id = cursor.lastrowid + idx
                            idx += 1

                # Execute individual UPDATE statements
                for instance in update_instances:
                    column_updates = ', '.join([f"{col} = %s" for col in columns.values()])
                    values = tuple(getattr(instance, field) for field in columns.keys()) + (instance.id,)
                    update_query = f"UPDATE {cls.__tablename__} SET {column_updates} WHERE id = %s"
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
    
    def from_dict(self, data_dict):
        """Populate the model's fields from a dictionary using mapped column names."""
        columns = self.__class__.get_columns()
        reverse_columns = {v: k for k, v in columns.items()}  # Reverse mapping: db_column_name -> model attribute
        for key, value in data_dict.items():
            if key in reverse_columns:  # Check if key is a database column name
                model_attr = reverse_columns[key]
                setattr(self, model_attr, value)

    @classmethod
    def from_dict_list(cls, dict_list):
        """Create a list of model instances from a list of dictionaries using mapped column names."""
        instances = []
        for data_dict in dict_list:
            instance = cls()  # Create a new instance of the model (cls refers to the subclass)
            instance.from_dict(data_dict)  # Populate the instance
            instances.append(instance)
        return instances
    
    #########################
    ### EMBEDDING HELPERS ###
    #########################
    
    def to_dict(self) -> Dict[str, Any]:
        columns = self.__class__.get_columns() # Mapping: model attribute -> db_column_name
        return {attr: getattr(self, attr, None) for attr, db_col in columns.items()}
    
    @classmethod
    def from_dict(cls, data_dict: Dict[str, Any]) -> Any:
        columns = cls.get_columns() # Mapping: model attribute -> db_column_name
        instance = cls()
        for attr, db_col in columns.items():
            setattr(instance, attr, data_dict.get(attr, None))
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
