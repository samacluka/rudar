import logging
logger = logging.getLogger(__name__)

from mysql.connector import Error
from typing import List, Dict, Any
import pandas as pd
from app.utils.db_util import get_db_connection
from .Column import Column

class Base:
    id = Column('id')
    deleted_at = Column('deleted_at', is_date=True)
    
    _batch_size = 100
    
    _all_columns = None
    _db_columns = None

    def __init__(self, id=None, deleted_at=None):
        self.id = id
        self.deleted_at = deleted_at
        
    ###################### SQL ######################
    ###################### SQL ######################
    ###################### SQL ######################

    @classmethod
    def get_columns(cls, include_transient=False) -> Dict[str, Column]:
        """
        Get a dictionary of class attributes mapped to their corresponding database column names.
        """
        if include_transient and cls._all_columns is not None:
            return cls._all_columns
        elif not include_transient and cls._db_columns is not None:
            return cls._db_columns
        
        columns = {
            'id': cls.id,
            'deleted_at': cls.deleted_at
        }
        for name, column in vars(cls).items():
            if isinstance(column, Column) and (not column.transient or include_transient):
                columns[name] = column
                
        if include_transient:
            cls._all_columns = columns
        else:
            cls._db_columns = columns
        
        return columns

    @classmethod
    def _get_columns_str(cls) -> str:
        """
        Helper method to generate a comma-separated string of column names.
        """
        columns = cls.get_columns(include_transient=False)
        return ', '.join([column.from_db_placeholder() for column in columns.values()])

    @classmethod
    def execute_select_query(cls, query: str, params: List[Any], raw: bool=False) -> List['Base'] | List[Dict[str, Any]]:
        """
        Helper method to execute a SQL query and return the results.
        """
        with get_db_connection() as connection:
            if not connection:
                raise ConnectionError("Failed to connect to the database.")
            
            query = query.replace('$columns$', cls._get_columns_str()) \
                        .replace('$table_name$', cls.__tablename__)
            
            try:
                cursor = connection.cursor(dictionary=True)
                cursor.execute(query, params)
                result = cursor.fetchall()
                if raw:
                    return result
                else:
                    return cls.from_mysql_dict_list(result)
            except Error as e:
                logger.error(f"Error executing query: {e}")
            finally:
                cursor.close()

    @classmethod
    def execute_select_query_in_batches(cls, query_template: str, params: List[Any], raw: bool = False) -> List['Base']:
        """
        Executes a SQL query in batches using the class's `_batch_size` for the limit.
        The method loops until no more results are returned, incrementing the offset each time.

        :param query_template: The SQL query template with placeholders.
        :param params: The parameters to replace the `%s` placeholders in the query.
        :return: A list of dictionaries representing all query results.
        """
        
        with get_db_connection() as connection:
            if not connection:
                raise ConnectionError("Failed to connect to the database.")
            
            cursor = connection.cursor(dictionary=True)
            
            results = []
            offset = 0
            
            try:
                while True:
                    # Substitute placeholders in the query template
                    query = query_template.replace('$columns$', cls._get_columns_str()) \
                                        .replace('$table_name$', cls.__tablename__) \
                                        .replace('$limit$', str(cls._batch_size)) \
                                        .replace('$offset$', str(offset))
                    
                    # Execute the query
                    cursor.execute(query, params)
                    batch = cursor.fetchall()
                    if not batch:
                        break  # No more results, exit the loop
                    
                    if raw:
                        results.extend(batch)
                    else:
                        batch = cls.from_mysql_dict_list(batch)
                        results.extend(batch)
                    
                    offset += cls._batch_size  # Increment the offset for the next batch
            except Error as e:
                logger.error(f"Error executing query: {e}")
            finally:
                cursor.close()
            
            return results

    @classmethod
    def getById(cls, id):
        row = cls.getByIds([id])
        return row[0] if row else None

    @classmethod
    def getByIds(cls, ids: List[Any]) -> List['Base']:
        """
        Fetches records from the database by their IDs.

        :param ids: A list of IDs to fetch.
        :return: A list of model instances corresponding to the provided IDs.
        """
        if not ids:
            return []
        
        # Generate the query template
        query_template = f"""
            SELECT $columns$
            FROM $table_name$
            WHERE id IN ({', '.join(['%s'] * len(ids))})
        """
        
        # Execute the query
        return cls.execute_select_query(query_template, ids)

    @classmethod
    def getAll(cls, excludeDeleted: bool = True) -> List['Base']:
        """
        Fetches all records from the database, optionally excluding deleted records.

        :param excludeDeleted: If True, excludes records where `is_deleted = 1`.
        :return: A list of model instances.
        """
        # Generate the query template
        query_template = f"""
            SELECT $columns$
            FROM $table_name$
            {"WHERE is_deleted = 0" if excludeDeleted else ""}
            LIMIT $limit$
            OFFSET $offset$
        """
        
        # Execute the query
        return cls.execute_select_query_in_batches(query_template, [])

    def save(self, skip_hooks: bool = False):
        saved = self.__class__.saveAll([self])
        return saved[0] if saved is not None and len(saved) > 0 else None
    
    @classmethod
    def saveAll(cls, instances: List['Base'], skip_hooks: bool = False) -> List['Base']:
        """
        Save a list of instances to the database. Handles both inserts and updates.
        Returns True if successful, False otherwise.
        """
        if not instances:
            return []  # Nothing to save
        
        def should_be_skipped(instance: 'Base', attr: str, column: Column) -> bool:
            if attr == 'id':
                return True  # Skip id
            value = getattr(instance, attr)
            if value is None and getattr(column, 'nullable', False):
                return True  # Skip NULL values for nullable columns
            if not column.validate(value):
                return True # Skip invalid values
            return False

        with get_db_connection() as connection:
            if not connection:
                logger.error("Failed to get database connection")
                return False

            cursor = connection.cursor()
            try:
                connection.start_transaction()
                
                columns = cls.get_columns(include_transient=False)
                
                if not skip_hooks and hasattr(cls, 'beforeInsertHook'):
                    all_insert_instances = [inst for inst in instances if inst.id is None]
                    if len(all_insert_instances) > 0:
                        cls.beforeInsertHook(connection, all_insert_instances)

                for instance in instances:
                    if instance.id is None:
                        column_names = []
                        placeholders = []
                        values = []
                        for attr, column in columns.items():
                            if should_be_skipped(instance, attr, column):
                                continue
                            value = getattr(instance, attr)
                            column_names.append(column.db_column_name)
                            placeholders.append(column.to_db_placeholder())
                            values.append(column.to_db_mapper(value))

                        sql = f"INSERT INTO {cls.__tablename__} ({', '.join(column_names)}) VALUES ({', '.join(placeholders)})"
                        cursor.execute(sql, values)
                        instance.id = cursor.lastrowid  # Set the generated id
                    else:
                        # Update
                        updates = []
                        values = []
                        for attr, column in columns.items():
                            if should_be_skipped(instance, attr, column):
                                continue
                            value = getattr(instance, attr)
                            updates.append(f"{column.db_column_name} = {column.to_db_placeholder()}")
                            values.append(column.to_db_mapper(value))

                        if updates:  # Only proceed if there are updates to make
                            sql = f"UPDATE {cls.__tablename__} SET {', '.join(updates)} WHERE id = %s"
                            values.append(instance.id)
                            cursor.execute(sql, values)

                if not skip_hooks and hasattr(cls, 'afterInsertOrUpdateHook'):
                    cls.afterInsertOrUpdateHook(connection, instances)

                connection.commit()
                return instances

            except Error as e:
                logger.error(f"An error occurred while saving to table {cls.__tablename__}: {e}")
                logger.error(f"Columns: {columns}")
                logger.error(f"Current instance: {instance}")
                connection.rollback()
                return instances
            finally:
                cursor.close()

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
        
        for i in range(0, len(ids), cls._batch_size):
            batch = ids[i:i + cls._batch_size]
            placeholders = ', '.join(['%s'] * len(batch))
            if hard:
                query = f"DELETE FROM $table_name$ WHERE id IN ({placeholders}) AND is_deleted = 0"
            else:
                query = f"UPDATE $table_name$ SET deleted_at = CURRENT_TIMESTAMP() WHERE id IN ({placeholders}) AND is_deleted = 0"
            cls.execute_select_query(query, tuple(batch))

    @classmethod
    def for_each_in(
        cls,
        query_method: callable,
        query_kwargs: dict,
        task_method: callable,
        task_kwargs: dict,
        batch_size: int = -1,
        results_kw: str = "results"
    ):
        if batch_size < 1:
            batch_size = cls._batch_size
        
        outputs = []
        offset = 0
        while True:
            # Update pagination parameters
            query_kwargs.update({"offset": offset, "limit": batch_size})
            
            # Execute query
            results = query_method(**query_kwargs)
            if not results:  # Handles empty list/None/empty queryset
                break
            
            # Pass results to task
            task_kwargs[results_kw] = results
            output = task_method(**task_kwargs)
            outputs.append(output)
            
            # Stop if batch is smaller than limit (last page)
            if len(results) < batch_size:
                break
            
            offset += batch_size
            
        return outputs
    
    ###################### HELPERS ######################
    ###################### HELPERS ######################
    ###################### HELPERS ######################
    
    @classmethod
    def from_mysql_dict(cls, data: Dict[str, Any]) -> 'Base':
        """
        Converts a single database result dictionary into an instance of the model class.

        :param data: A dictionary representing a single row from the database.
        :return: An instance of the model class.
        """
        if not data:
            return None
        
        # Create an instance of the model class
        instance = cls()
        
        # Map database columns to model attributes
        for column in cls.get_columns().values():
            db_value = data.get(column.model_attr)
            if db_value is not None:
                setattr(instance, column.model_attr, column.from_db_mapper(db_value))
        
        return instance

    @classmethod
    def from_mysql_dict_list(cls, data_list: List[Dict[str, Any]]) -> List['Base']:
        """
        Converts a list of database result dictionaries into a list of model instances.

        :param data_list: A list of dictionaries representing rows from the database.
        :return: A list of instances of the model class.
        """
        return [cls.from_mysql_dict(data) for data in data_list]
    
    #########################
    ### EMBEDDING HELPERS ###
    #########################
    
    def to_dict(self) -> Dict[str, Any]:
        columns = self.__class__.get_columns(include_transient=True)
        return {column.model_attr: getattr(self, column.model_attr, None) for column in columns.values()}
    
    @classmethod
    def from_dict(cls, data_dict: Dict[str, Any]) -> Any:
        columns = cls.get_columns(include_transient=True)
        instance = cls()
        for column in columns.values():
            setattr(instance, column.model_attr, data_dict.get(column.model_attr, None))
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
