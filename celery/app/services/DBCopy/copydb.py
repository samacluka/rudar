import mysql.connector
import re

from app.config import Config

source = Config.MYSQL_DATABASE

TABLE_NAME_DELIMITER = "#table_name#"
VALUE_COLUMN_DELIMITER = "#value_column#"
FK_DELIMITER = "#FK_Value#"

DATA_TYPE_ID_STRING = 1
DATA_TYPE_ID_DATE = 2
DATA_TYPE_ID_NUMBER = 3
DATA_TYPE_ID_BOOLEAN = 4

def get_db_connection():
    """Connect to MySQL server with provided credentials."""
    try:
        connection = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD
        )
        if connection.is_connected():
            return connection
        else:
            return None
    except Exception as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def get_existing_parameters():
    with get_db_connection() as connection:
        if connection is None:
            print("Couldn't establish database connection")
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(f"SELECT * FROM `{source}`.`parameters`")
            parameters = cursor.fetchall()
            for parameter in parameters:
                parameter["variable_name"] = camel_to_snake(parameter["variable_name"])
            return parameters
        except Exception as e:
            connection.rollback()
            print(f"An error occured while fetching existing parameters: {e}")
            return []
        finally:
            cursor.close()

def get_existing_expressions():
    with get_db_connection() as connection:
        if connection is None:
            print("Couldn't establish database connection")
            return []
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(f"SELECT * FROM `{source}`.`expressions`")
            expressions = cursor.fetchall()
            for expression in expressions:
                expression["variable_name"] = camel_to_snake(expression["variable_name"])
            return expressions
        except Exception as e:
            connection.rollback()
            print(f"An error occured while fetching existing expression: {e}")
            return []
        finally:
            cursor.close()

def fetch_table_names(database):
    """Fetch all table names in a given database."""
    with get_db_connection() as connection:
        if connection is None:
            print("Couldn't establish database connection")
            return []
        
        try:
            cursor = connection.cursor()
            cursor.execute(f"USE {database}")
            cursor.execute("SHOW TABLES")
            return [table[0] for table in cursor.fetchall()]
        except Exception as e:
            connection.rollback()
            print(f"An error occured while fetching table names: {e}")
            return []
        finally:
            cursor.close()

def camel_to_snake(camel_str):
    """ Insert underscores before uppercase letters, then convert the whole string to lowercase """
    snake_str = re.sub(r'(?<!^)(?=[A-Z])', '_', camel_str).lower()
    return snake_str

def execute_queries(connection, queries):
    for query in queries:
        execute_query(connection, query)
    
def execute_query(connection, query):
    print("Now executing:")
    print(f"\n {query}")
    cursor = connection.cursor()
    cursor.execute(query)
    cursor.close()

def get_init_target_database_queries(target, tables_to_create, tables_to_delete, parameters_map, expressions_map):
    queries = []
    
    create_target_db = f"CREATE DATABASE IF NOT EXISTS `{target}`;"
    create_reports_table = f"""
        CREATE TABLE IF NOT EXISTS `{target}`.`reports` (
            `id` bigint(20) unsigned NOT NULL,
            `name` varchar(100) NOT NULL,
        PRIMARY KEY (`id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
    """
    
    create_parameters_table = f"""
        CREATE TABLE IF NOT EXISTS `{target}`.`parameters` (
            `id` bigint(20) unsigned NOT NULL,
            `variable_name` varchar(75) DEFAULT NULL,
            `display_name` varchar(100) DEFAULT NULL,
            `short_description` varchar(250) DEFAULT NULL,
            `data_type` varchar(50) DEFAULT NULL,
            `unit_name` varchar(100) DEFAULT NULL,
            `unit_symbol` varchar(50) DEFAULT NULL,
            `dimension_name` varchar(100) DEFAULT NULL,
        PRIMARY KEY (`id`) USING BTREE,
        UNIQUE KEY `variable_name` (`variable_name`) USING BTREE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
    """
    
    create_expressions_table = f"""
        CREATE TABLE IF NOT EXISTS `{target}`.`expressions` (
            `id` bigint(20) unsigned NOT NULL,
            `variable_name` varchar(75) DEFAULT NULL,
            `display_name` varchar(100) DEFAULT NULL,
            `short_description` varchar(250) DEFAULT NULL,
            `expression` TEXT NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
            `unit_name` varchar(100) DEFAULT NULL,
            `unit_symbol` varchar(50) DEFAULT NULL,
        PRIMARY KEY (`id`) USING BTREE,
        UNIQUE KEY `variable_name` (`variable_name`) USING BTREE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
    """
    
    create_paramater_results_table = f"""
        CREATE TABLE IF NOT EXISTS `{target}`.`parameter_results` (
        `id` bigint(20) unsigned NOT NULL,
        `report_id` bigint(20) unsigned NOT NULL,
        `parameter_id` bigint(20) unsigned NOT NULL,
        `date_value` TIMESTAMP NULL DEFAULT NULL,
        `string_value` VARCHAR(250) NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
        `number_value` DECIMAL(50,20) NULL DEFAULT NULL,
        `boolean_value` TINYINT UNSIGNED NULL DEFAULT NULL,
        PRIMARY KEY (`id`) USING BTREE,
        KEY `report_id` (`report_id`) USING BTREE,
        KEY `parameter_id` (`parameter_id`) USING BTREE,
        INDEX `date_value` (`date_value`) USING BTREE,
        INDEX `string_value` (`string_value`) USING BTREE,
        INDEX `number_value` (`number_value`) USING BTREE,
        INDEX `boolean_value` (`boolean_value`) USING BTREE,
        CONSTRAINT `FK_parameter_results_parameter` FOREIGN KEY (`parameter_id`) REFERENCES `parameters` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
        CONSTRAINT `FK_parameter_results_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
    """
    
    create_expression_results_table = f"""
        CREATE TABLE IF NOT EXISTS `{target}`.`expression_results` (
        `id` bigint(20) unsigned NOT NULL,
        `report_id` bigint(20) unsigned NOT NULL,
        `expression_id` bigint(20) unsigned NOT NULL,
        `value` decimal(50,20) DEFAULT NULL,
        PRIMARY KEY (`id`) USING BTREE,
        KEY `report_id` (`report_id`) USING BTREE,
        KEY `expression_id` (`expression_id`) USING BTREE,
        KEY `value` (`value`),
        CONSTRAINT `FK_expression_results_expression` FOREIGN KEY (`expression_id`) REFERENCES `expressions` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
        CONSTRAINT `FK_expression_results_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
    """
    
    partial_string_value = "`string_value` AS `value`"
    partial_date_value = "`date_value` AS `value`"
    partial_number_value = "`number_value` AS `value`"
    partial_boolean_value = "`boolean_value` AS `value`"
    create_parameter_results_views = f"""
        CREATE OR REPLACE VIEW `{target}`.`{TABLE_NAME_DELIMITER}` AS
        SELECT
        `id`,
        `report_id`,
        `parameter_id`,
        {VALUE_COLUMN_DELIMITER}
        FROM `{target}`.`parameter_results` AS ter
        WHERE ter.`parameter_id` = {FK_DELIMITER}
    """
    
    create_expression_results_views = f"""
        CREATE OR REPLACE VIEW `{target}`.`{TABLE_NAME_DELIMITER}` AS 
        SELECT
        `id`,
        `report_id`,
        `expression_id`,
        `value`
        FROM `{target}`.`expression_results` AS ter
        WHERE ter.`expression_id` = {FK_DELIMITER}
    """
    
    drop_view = f"DROP VIEW IF EXISTS `{target}`.`{TABLE_NAME_DELIMITER}`;"
    
    queries.append(create_target_db)
    queries.append(create_reports_table)
    queries.append(create_parameters_table)
    queries.append(create_expressions_table)
    queries.append(create_paramater_results_table)
    queries.append(create_expression_results_table)
    
    for table in tables_to_create:
        if table in parameters_map:
            sql = create_parameter_results_views.replace(TABLE_NAME_DELIMITER, table)
            sql = sql.replace(FK_DELIMITER, str(parameters_map[table]['id']))
            
            if parameters_map[table]['data_type_id'] == DATA_TYPE_ID_STRING:
                sql = sql.replace(VALUE_COLUMN_DELIMITER, partial_string_value)
            elif parameters_map[table]['data_type_id'] == DATA_TYPE_ID_DATE:
                sql = sql.replace(VALUE_COLUMN_DELIMITER, partial_date_value)
            elif parameters_map[table]['data_type_id'] == DATA_TYPE_ID_NUMBER:
                sql = sql.replace(VALUE_COLUMN_DELIMITER, partial_number_value)
            elif parameters_map[table]['data_type_id'] == DATA_TYPE_ID_BOOLEAN:
                sql = sql.replace(VALUE_COLUMN_DELIMITER, partial_boolean_value)
            else:
                raise ValueError(f"Missing Data Type: {parameters_map[table]}")
            
        elif table in expressions_map:
            sql = create_expression_results_views.replace(TABLE_NAME_DELIMITER, table)
            sql = sql.replace(FK_DELIMITER, str(expressions_map[table]['id']))
            
        queries.append(sql)
        
        
    for table in tables_to_delete:
        sql = drop_view.replace(TABLE_NAME_DELIMITER, table)
        queries.append(sql)
        
    return queries
    
def get_copy_source_data_to_target_queries(target):
    queries = []
    
    insert_reports = f"""
        INSERT INTO `{target}`.`reports`
        SELECT `id`, `name` 
        FROM `{source}`.`reports` AS r
        WHERE r.`is_deleted` = 0
        ON DUPLICATE KEY UPDATE
            `id` = VALUES(`id`),
            `name` = VALUES(`name`);
    """
    
    delete_reports = f"""
        DELETE FROM `{target}`.`reports`
        WHERE id NOT IN (
            SELECT id FROM `{source}`.`reports` WHERE is_deleted = 0
        );
    """
    
    insert_parameters = f"""
        INSERT INTO `{target}`.`parameters`
        SELECT 
            sp.`id`,
            sp.`variable_name`,
            sp.`display_name`,
            sp.`short_description`,
            sdt.name AS data_type,
            su.name AS unit_name,
            su.symbol AS unit_symbol,
            sd.name AS dimension_name
        FROM `{source}`.`parameters` AS sp
        LEFT JOIN `{source}`.`data_types` AS sdt ON sdt.id = sp.data_type_id
        LEFT JOIN `{source}`.`uoms` AS su ON su.id = sp.uom_id
        LEFT JOIN `{source}`.`dimensions` AS sd ON sd.id = sp.dimension_id
        WHERE sp.`is_deleted` = 0
        ON DUPLICATE KEY UPDATE
            `id` = VALUES(`id`),
            `variable_name` = VALUES(`variable_name`),
            `display_name` = VALUES(`display_name`),
            `short_description` = VALUES(`short_description`),
            `data_type` = VALUES(`data_type`),
            `unit_name` = VALUES(`unit_name`),
            `unit_symbol` = VALUES(`unit_symbol`),
            `dimension_name` = VALUES(`dimension_name`);
    """
    
    delete_parameters = f"""
        DELETE FROM `{target}`.`parameters`
        WHERE id NOT IN (
            SELECT id FROM `{source}`.`parameters` WHERE is_deleted = 0
        );
    """
    
    insert_expressions = f"""
        INSERT INTO `{target}`.`expressions`
        SELECT 
            se.`id`,
            se.`variable_name`,
            se.`display_name`,
            se.`short_description`,
            se.`expression`,
            su.name AS unit_name,
            su.symbol AS unit_symbol
        FROM `{source}`.`expressions` AS se
        LEFT JOIN `{source}`.`uoms` AS su ON su.id = se.uom_id
        WHERE se.`is_deleted` = 0
        ON DUPLICATE KEY UPDATE
            `id` = VALUES(`id`),
            `variable_name` = VALUES(`variable_name`),
            `display_name` = VALUES(`display_name`),
            `short_description` = VALUES(`short_description`),
            `expression` = VALUES(`expression`),
            `unit_name` = VALUES(`unit_name`),
            `unit_symbol` = VALUES(`unit_symbol`);
    """
    
    delete_expressions = f"""
        DELETE FROM `{target}`.`expressions`
        WHERE id NOT IN (
            SELECT id FROM `{source}`.`expressions` WHERE is_deleted = 0
        );
    """
    
    insert_parameter_results = f"""
        INSERT INTO `{target}`.`parameter_results`
        SELECT 
            srp.`id`,
            srp.`report_id`,
            srp.`parameter_id`,
            srp.`string_value`,
            srp.`date_value`,
            srp.`number_value`,
            srp.`boolean_value`
        FROM `{source}`.`report_parameters` AS srp
        LEFT JOIN `{source}`.`parameters` AS sp ON sp.id = srp.parameter_id
        WHERE srp.`is_deleted` = 0 AND srp.`verified` = 1
        ON DUPLICATE KEY UPDATE
            `id` = VALUES(`id`),
            `report_id` = VALUES(`report_id`),
            `parameter_id` = VALUES(`parameter_id`),
            `string_value` = VALUES(`string_value`),
            `date_value` = VALUES(`date_value`),
            `number_value` = VALUES(`number_value`),
            `boolean_value` = VALUES(`boolean_value`);
    """
        
    delete_parameter_results = f"""
        DELETE FROM `{target}`.`parameter_results`
        WHERE id NOT IN (
            SELECT id FROM `{source}`.`report_parameters` 
            WHERE is_deleted = 0 AND verified = 1
        );
    """
    
    insert_expression_results = f"""
        INSERT INTO `{target}`.`expression_results`
        SELECT 
            se.`id`,
            se.`report_id`,
            se.`expression_id`,
            se.`value`
        FROM `{source}`.`evaluations` AS se
        WHERE se.`is_deleted` = 0 AND se.`verified` = 1
        ON DUPLICATE KEY UPDATE
            `id` = VALUES(`id`),
            `report_id` = VALUES(`report_id`),
            `expression_id` = VALUES(`expression_id`),
            `value` = VALUES(`value`);
    """
    
    delete_expression_results = f"""
        DELETE FROM `{target}`.`expression_results`
        WHERE id NOT IN (
            SELECT id FROM `{source}`.`evaluations` 
            WHERE is_deleted = 0 AND verified = 1
        );
    """
    
    queries.append(insert_reports)
    queries.append(delete_reports)
    queries.append(insert_parameters)
    queries.append(delete_parameters)
    queries.append(insert_expressions)
    queries.append(delete_expressions)
    queries.append(insert_parameter_results)
    queries.append(delete_parameter_results)
    queries.append(insert_expression_results)
    queries.append(delete_expression_results)
        
    return queries

def logg(target, expressions, parameters, expressions_map, parameters_map, desired_tables, existing_tables, tables_to_create, tables_to_delete, init_queries, copy_queries):
    print("Target DB: ", target)
    
    print("expressions: ")
    for exp in expressions:
        print(f"EXP: {exp}")
        
    print("parameters: ")
    for param in parameters:
        print(f"PARAM: {param}")
        
    print("expressions_map: ", expressions_map)
    print("parameters_map: ", parameters_map)
    print("desired_tables: ", desired_tables)
    print("existing_tables: ", existing_tables)
    print("tables_to_create: ", repr(tables_to_create))
    print("tables_to_delete: ", repr(tables_to_delete))
    
    print("=================================== ")
    print("======== START ALL QUERIES ======== ")
    print("=================================== ")
    
    for query in [*init_queries, *copy_queries]:
        print(f"\n {query}")
        
    print("================================= ")
    print("======== END ALL QUERIES ======== ")
    print("================================= ")
    
def sync_databases(target):
    with get_db_connection() as connection:
        if connection is None:
            print("Couldn't establish database connection")
            return []
        
        # collect required data
        expressions = get_existing_expressions()
        parameters = get_existing_parameters()
        expressions_map = {expression['variable_name']: expression for expression in expressions}
        parameters_map = {parameter['variable_name']: parameter for parameter in parameters}
        desired_tables = set([elem['variable_name'] for elem in [*expressions, *parameters]])
        permanent_tables = set(['reports', 'parameters', 'expressions', 'parameter_results', 'expression_results'])
        existing_tables = set(fetch_table_names(target)) - permanent_tables
        
        # tranform into useful data
        tables_to_create = desired_tables - existing_tables
        tables_to_update = desired_tables & existing_tables
        tables_to_delete = existing_tables - desired_tables
        
        # build queries
        init_queries = get_init_target_database_queries(target, tables_to_create, tables_to_delete, parameters_map, expressions_map)
        copy_queries = get_copy_source_data_to_target_queries(target)
        
        # debug
        logg(target, expressions, parameters, expressions_map, parameters_map, desired_tables, existing_tables, tables_to_create, tables_to_delete, init_queries, copy_queries)
        
        # execute queries in order
        try:
            execute_queries(connection, init_queries)
            execute_queries(connection, copy_queries)
            connection.commit()
        except Exception as e:
            connection.rollback()
            print(f"Failed to execute querries: {e}")
        