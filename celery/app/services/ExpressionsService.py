import logging
logger = logging.getLogger(__name__)

from typing import List
from app.models import Evaluation, Expression
from app.utils.db_util import get_db_connection

class ExpressionsService:
        
    @staticmethod
    def get_expressions(report_id: int) -> List[Expression]:
        with get_db_connection() as connection:
            if connection is None:
                return []
            
            try:
                cursor = connection.cursor(dictionary=True)
                
                expression_alias = "ex"
                expression_prefix = "expression_"
                expression_columns = Expression.get_columns()
                expression_columns_sql = [f"{expression_alias}.{column.db_column_name} AS {expression_prefix}{column.db_column_name}" for column in expression_columns.values()]
                expression_columns_sql = ', '.join(expression_columns_sql)
                expression_fieldmap = {f"{expression_prefix}{column.db_column_name}": column.model_attr for column in expression_columns.values()}
                
                evaluation_alias = "ev"
                evaluation_prefix = "evaluation_"
                evaluation_columns = Evaluation.get_columns()
                evaluation_columns_sql = [f"{evaluation_alias}.{column.db_column_name} AS {evaluation_prefix}{column.db_column_name}" for column in evaluation_columns.values()]
                evaluation_columns_sql = ', '.join(evaluation_columns_sql)
                evaluation_fieldmap = {f"{evaluation_prefix}{column.db_column_name}": column.model_attr for column in evaluation_columns.values()}
                
                query = f"""
                    SELECT {expression_columns_sql}, {evaluation_columns_sql}
                    FROM expressions AS {expression_alias}
                    LEFT JOIN evaluations AS {evaluation_alias} ON {evaluation_alias}.expression_id = {expression_alias}.id AND {evaluation_alias}.report_id = %s
                    WHERE {expression_alias}.is_deleted = 0
                """
                
                cursor.execute(query, (report_id,))
                rows = cursor.fetchall()
                
                expressions = []
                
                for row in rows:
                    # Create Expression object
                    expression_data = {expression_fieldmap[col]: row[col] for col in expression_fieldmap if col in row}
                    expression = Expression(**expression_data)
                    
                    # Create Evaluation object if evaluation data is present
                    evaluation_data = {evaluation_fieldmap[col]: row[col] for col in evaluation_fieldmap if col in row}
                    if any(evaluation_data.values()):  # Check if there is at least one non-None value because left joined in query
                        evaluation = Evaluation(**evaluation_data)
                        expression.evaluation = evaluation
                        
                    expressions.append(expression)
                
                return expressions
            
            except Exception as e:
                connection.rollback()
                logger.error(f"An error occured while getting Expressions and Evaluations: {e}")
                return []
            finally:
                cursor.close()