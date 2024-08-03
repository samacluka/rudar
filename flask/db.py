# -*- coding: utf-8 -*-

import os
import mysql.connector
from mysql.connector import Error
from crypto import sha256
import struct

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

def insert_blocks(data, report_id):
    inserted = []
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)

            sql = "INSERT INTO blocks (report_id, page_number, text, hash, embedding) VALUES (%s, %s, %s, %s, %s)"
            
            values = [(report_id, item['page_num'], item['text'], sha256(item['text']), pack_blob_data(item['embedding'])) for item in data]

            cursor.executemany(sql, values)

            # Commit changes to the database
            connection.commit()
            print(cursor.rowcount, "record(s) inserted successfully into blocks table")

            # Retrieve IDs of the inserted rows
            cursor.execute("SELECT id, hash FROM blocks WHERE id >= LAST_INSERT_ID() - %s", (cursor.rowcount,))
            inserted = cursor.fetchall()

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    return inserted

def insert_similarities(data):
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor()

            sql = "INSERT INTO similarities (block_id, prompt_id, prompt_text, hash, relatedness) VALUES (%s, %s, %s, %s, %s)"
            
            values = [(item['block_id'], item['prompt_id'], item['prompt'], sha256(item['prompt']), item['relatedness']) for item in data]

            cursor.executemany(sql, values)

            # Commit changes to the database
            connection.commit()
            print(cursor.rowcount, "record(s) inserted successfully into similarities table")

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
            
def insert_answers(data):
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor()

            sql = "INSERT INTO answers (report_id, prompt_id, prompt_text, answer) VALUES (%s, %s, %s, %s)"
            values = [(item['report_id'], item['prompt_id'], item['prompt'], item['answer']) for item in data]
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

def get_blocks_by_report_id(report_id):
    blocks = []
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT id, page_number AS page_num, text, hash, embedding FROM blocks WHERE deleted_at IS NULL AND report_id = %s", (report_id,))
            blocks = cursor.fetchall()
            
            for block in blocks:
                block['embedding'] = unpack_blob_data(block['embedding'])

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    return blocks
            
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

def get_similarities_by_prompt(report_id):
    prompts = []
    try:
        connection = get_db_connection()

        if connection is not None and connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute("SELECT id, llm_prompt AS prompt, llm_output_format AS output_format FROM prompts WHERE deleted_at IS NULL")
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
            for prompt in prompts:
                cursor.execute(similarity_sql, (prompt['id'], report_id))
                blocks = cursor.fetchall()
                prompt['blocks'] = [block['text'] for block in blocks]
                

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")

    finally:
        if (connection is not None and connection.is_connected()):
            cursor.close()
            connection.close()
            print("MySQL connection is closed")
    
    # {'id': <integer>, 'prompt': <string>, 'blocks': [<string>, <string>, ...]}
    return prompts
 