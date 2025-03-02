import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models import Parameter
from app.utils.db_util import get_db_connection

class ParametersService:

    @staticmethod
    def get_unverified_parameters_by_prompt_id(report_id, prompt_ids):
        logger.info(f"Getting unverified parameters for report {report_id} | for prompts [{report_id}]")
        
        if prompt_ids is None or len(prompt_ids) == 0:
            return []

        with get_db_connection() as connection:
            if connection is None:
                logger.error("Couldn't establish database connection")
                return []
            
            try:
                placeholders = ', '.join(['%s'] * len(prompt_ids))
                sql = f"""
                    SELECT p.*
                    FROM parameters p
                    LEFT JOIN report_parameters rp ON rp.parameter_id = p.id AND rp.report_id = %s
                    WHERE p.is_deleted = 0
                    AND (rp.id IS NULL OR rp.verified = 0)
                    AND p.prompt_id IN ({placeholders})
                """

                params = [report_id, *prompt_ids]
                
                cursor = connection.cursor(dictionary=True)
                cursor.execute(sql, params)
                results = cursor.fetchall()

                return Parameter.from_mysql_dict_list(results)
            except Exception as e:
                logger.error(f"Error fetching unverified parameters by prompt id: {e}")
                return []
            finally:
                cursor.close()
        