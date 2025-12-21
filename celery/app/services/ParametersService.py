import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models import Parameter, Prompt, Report
from app.utils.db_util import get_db_connection

class ParametersService:

    @staticmethod
    def get_unverified_parameters_for_prompt(report: Report, prompt: Prompt) -> List[Parameter]:
        if report is None or prompt is None:
            return []
        
        logger.info(f"Getting unverified parameters for report {report.name} | for prompt {prompt.name}")

        with get_db_connection() as connection:
            if connection is None:
                logger.error("Couldn't establish database connection")
                return []
            
            try:
                placeholders = ', '.join(['%s'] * len(prompt.id))
                sql = f"""
                    SELECT p.*
                    FROM parameters p
                    LEFT JOIN report_parameters rp ON rp.parameter_id = p.id AND rp.report_id = %s
                    WHERE p.is_deleted = 0
                    AND (rp.id IS NULL OR rp.verified = 0)
                    AND p.prompt_id IN ({placeholders})
                """

                params = [report.id, *prompt.id]
                
                cursor = connection.cursor(dictionary=True)
                cursor.execute(sql, params)
                results = cursor.fetchall()

                return Parameter.from_mysql_dict_list(results)
            except Exception as e:
                logger.error(f"Error fetching unverified parameters for prompt. {e}")
                return []
            finally:
                cursor.close()
        