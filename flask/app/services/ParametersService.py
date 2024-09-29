import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models import Parameter
from app.utils.db_util import get_db_connection

class ParametersService:

    @staticmethod
    def get_parameters_by_prompt_id(prompt_ids):
        if prompt_ids is None or len(prompt_ids) == 0:
            return []

        connection = get_db_connection()
        if connection is None:
            return []
        
        try:
            placeholders = ', '.join(['%s'] * len(prompt_ids))
            sql = f"""
                SELECT p.*
                FROM parameters p 
                WHERE p.prompt_id IN ({placeholders})
            """

            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, prompt_ids)
            results = cursor.fetchall()

            return Parameter.from_mysql_dict_list(results)
        except Exception as e:
            logger.error(f"Error fetching prompts with unverified derivatives: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
        