# -*- coding: utf-8 -*-

import os
import mysql.connector
from mysql.connector import Error
import struct
from datetime import datetime

from report_parameters_service import ReportParametersService
from crypto import sha256

def pack_blob_data(data):
    return struct.pack('{}f'.format(len(data)), *data)

def unpack_blob_data(blob):
    if blob is not None:
        try:
            length = len(blob) // struct.calcsize('f')
            format_string = '{}f'.format(length)
            unpacked_data = struct.unpack(format_string, blob)
            return list(unpacked_data)
        except struct.error as e:
            print(f"Error unpacking blob data: {e}")
            return []
    else:
        return []

def get_db_connection():    
    try:
        connection = mysql.connector.connect(
            host = os.getenv('MYSQL_HOST'),
            database = os.getenv('MYSQL_DATABASE'),
            user = os.getenv('MYSQL_USER'),
            password = os.getenv('MYSQL_PASSWORD')
        )
        return connection

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

def insert_blocks(blocks, report_id):
    inserted = []
    batch_size = 100
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)

            sql = "INSERT INTO blocks (report_id, page_number, text, hash, embedding) VALUES (%s, %s, %s, %s, %s)"
            
            # Process blocks in batches
            for i in range(0, len(blocks), batch_size):
                batch = blocks[i:i + batch_size]
                values = [(report_id, block['page_num'], block['text'], sha256(block['text']), pack_blob_data(block['embedding'])) for block in batch]

                cursor.executemany(sql, values)
                
                connection.commit()
                print(cursor.rowcount, "record(s) inserted successfully into blocks table")

                cursor.execute("SELECT id, hash FROM blocks WHERE id >= LAST_INSERT_ID() - %s", (cursor.rowcount,))
                inserted.extend(cursor.fetchall())

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if connection is not None and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    return inserted


def insert_similarities(similarities):
    if not similarities or len(similarities) <= 0:
        print('No similarities to commit')
        return
    
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor()

            sql = "INSERT INTO similarities (block_id, prompt_id, prompt_text, hash, relatedness) VALUES (%s, %s, %s, %s, %s)"
            
            values = [(similarity['block_id'], similarity['prompt_id'], similarity['prompt'], sha256(similarity['prompt']), similarity['relatedness']) for similarity in similarities]

            cursor.executemany(sql, values)

            connection.commit()
            print(cursor.rowcount, "record(s) inserted successfully into similarities table")

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
            
def insert_answers(answers):
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor()

            sql = "INSERT INTO answers (report_id, prompt_id, prompt_text, answer) VALUES (%s, %s, %s, %s)"
            values = [(answer['report_id'], answer['prompt_id'], answer['prompt'], answer['answer']) for answer in answers]
            cursor.executemany(sql, values)

            # Commit changes to the database
            connection.commit()
            print(cursor.rowcount, "record(s) inserted successfully into answers table")

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
            
def insert_report_parameters(report_id, parameters):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        # Create a list to hold the batch insert values
        insert_values = []

        # Fetch all necessary fields for each parameter in a batch
        parameter_data = {}
        parameter_ids = tuple(param['parameter_id'] for param in parameters)
        if parameter_ids:
            query = (
                f"SELECT id, variable_name, display_name, uom_id FROM parameters "
                f"WHERE id IN ({','.join(['%s'] * len(parameter_ids))})"
            )
            cursor.execute(query, parameter_ids)            
            parameter_data = {row[0]: row[1:] for row in cursor.fetchall()}

        for param in parameters:
            parameter_id = param['parameter_id']
            data_type_id = param['data_type_id']
            value = param['value']

            # Prepare values based on data_type
            date_value = None
            string_value = None
            number_value = None
            boolean_value = None

            if data_type_id == ReportParametersService.DATA_TYPE_DATE:                
                date_value = datetime.strptime(value, "%Y-%m-%d")
            elif data_type_id == ReportParametersService.DATA_TYPE_STRING:                
                string_value = value
            elif data_type_id == ReportParametersService.DATA_TYPE_NUMBER:
                try:
                    number_value = float(value)
                except ValueError as e:
                    print(f"Error while parsing number value: {e}")
            elif data_type_id == ReportParametersService.DATA_TYPE_BOOLEAN:
                if value == True or (isinstance(value, str) and value.lower() == 'true'):
                    boolean_value = 1
                elif value == False or (isinstance(value, str) and value.lower() == 'false'):
                    boolean_value = 0

            # Get the additional fields from the fetched data
            variable_name, display_name, uom_id = parameter_data.get(parameter_id, (None, None, 1))

            # Append the values to the list for batch insert
            insert_values.append((
                report_id, 
                parameter_id, 
                data_type_id, 
                uom_id,
                variable_name,
                display_name,
                date_value, 
                string_value, 
                number_value, 
                boolean_value
            ))

        # Insert all values in a batch
        query = """
        INSERT INTO report_parameters (report_id, parameter_id, data_type_id, uom_id, variable_name, display_name, date_value, string_value, number_value, boolean_value)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.executemany(query, insert_values)

        # Commit the transaction
        connection.commit()

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if connection is not None and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")


def get_blocks_by_report_id(report_id):
    all_blocks = []
    batch_size = 100
    offset = 0
    more_records = True
    
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            
            while more_records:
                cursor.execute("""
                    SELECT id, page_number AS page_num, text, hash, embedding
                    FROM blocks
                    WHERE deleted_at IS NULL AND report_id = %s
                    LIMIT %s OFFSET %s
                """, (report_id, batch_size, offset))
                
                batch = cursor.fetchall()
                if not batch:
                    more_records = False
                else:
                    for block in batch:
                        block['embedding'] = unpack_blob_data(block['embedding'])
                        
                    all_blocks.extend(batch)
                    offset += batch_size
            
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
    
    finally:
        if connection is not None and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    return all_blocks
            
def get_all_prompts():
    prompts = []
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT id, search_prompt, search_embedding, llm_prompt FROM prompts WHERE deleted_at IS NULL")
            prompts = cursor.fetchall()
            
            for prompt in prompts:
                prompt['search_embedding'] = unpack_blob_data(prompt['search_embedding'])

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    return prompts

def save_prompt_embeddings(prompts):
    success = False
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor()

            sql = "UPDATE prompts SET search_embedding = %s WHERE id = %s"
            values = [(pack_blob_data(prompt['search_embedding']), prompt['id']) for prompt in prompts]
            cursor.executemany(sql, values)

            # Commit changes to the database
            connection.commit()
            print(cursor.rowcount, "record(s) inserted successfully into prompts table")
                
            success = True
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    return success

def get_prompts_with_similarities_text_by_report_id(report_id):
    prompts = []
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute("SELECT id, llm_prompt FROM prompts WHERE deleted_at IS NULL")
            prompts = cursor.fetchall()
            
            similarity_sql = '''
                SELECT b.text
                FROM similarities s
                LEFT JOIN blocks b ON s.block_id = b.id
                WHERE s.deleted_at IS NULL 
                AND b.deleted_at IS NULL
                AND s.prompt_id = %s
                AND b.report_id = %s
                ORDER BY s.relatedness DESC
            '''
            
            parameters_sql = '''
                SELECT 
                    p.id AS parameter_id,
                    p.variable_name, 
                    p.display_name, 
                    p.short_description, 
                    dt.id AS data_type_id, 
                    dt.name AS data_type_name, 
                    uom.id AS uom_id,
                    uom.name AS uom_name, 
                    uom.abbreviation AS uom_abbreviation,
                    uom.description AS uom_description
                FROM parameters p
                LEFT JOIN data_types dt ON dt.id = p.data_type_id
                LEFT JOIN uoms uom ON uom.id = p.uom_id
                WHERE p.prompt_id = %s
            '''
            
            for prompt in prompts:
                cursor.execute(similarity_sql, (prompt['id'], report_id))
                blocks = cursor.fetchall()
                prompt['blocks'] = [block['text'] for block in blocks]
                
                cursor.execute(parameters_sql, (prompt['id'],))
                parameters = cursor.fetchall()
                prompt['parameters'] = parameters

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    # {'id': <integer>, 'prompt': <string>, 'blocks': [<string>, <string>, ...]}
    return prompts
 