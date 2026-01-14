import logging
logger = logging.getLogger(__name__)

from typing import Any, Dict, List
import datetime

from app.models import Constant, Conversion, DataType, Evaluation, Expression, Report, Task
from app.services import ReportParametersService
from app.services.ExpressionsService import ExpressionsService
from app.utils.eval_env_util import EvalEnvUtil

class EvaluationsService:

    @staticmethod
    def evaluate_expressions(report: Report, task: Task) -> List[Evaluation]:
        variables = {}
        
        constants = Constant.getAll()
        constants = constants if constants is not None else []
        constants_map = {constant.variable_name: constant.value for constant in constants}
        variables.update(constants_map)
        
        report_parameters = ReportParametersService.get_by_report_id(report.id)
        report_parameters = report_parameters if report_parameters is not None else []
        report_parameters_map = {rp.parameter.variable_name: rp.getValue(rp.parameter.data_type_id)
                                    for rp in report_parameters if rp.parameter is not None}
        variables.update(report_parameters_map)

        # Fetch all expressions and create a dictionary of variable names and expressions
        expression_list = ExpressionsService.get_expressions(report.id)
        expression_list = expression_list if expression_list is not None else []
        expressions = {}
        for expression in expression_list:
            if expression.evaluation is not None and expression.evaluation.verified:
                variables.update({expression.variable_name: expression.evaluation.value})
            else:
                expressions.update({expression.variable_name: expression})

        # Evaluate the expressions
        evaluations = EvaluationsService._process_given_expressions(variables, expressions, task)

        # Set reportId for each evaluation and save
        for evaluation in evaluations:
            evaluation.report_id = report.id

        return Evaluation.saveAll(evaluations)
    
    @staticmethod
    def evaluate_conversions(value: float, conversions: List[Conversion], task: Task) -> float:
        if conversions is None or len(conversions) == 0:
            return value

        variables = { "x": value }

        for conversion in conversions:
            try:
                variables["x"] = EvaluationsService._evaluate(variables, conversion.expression)
            except Exception as e:
                task.save_error_note(str(e))
                logger.error(str(e))

        return variables["x"]
    
    @staticmethod
    def _process_given_expressions(variables: Dict[str, float], expressions: Dict[str, Expression], task: Task) -> List[Evaluation]:
        if expressions is None or len(expressions) == 0:
            return []

        evaluated = []

        for variable_name, expression in expressions.items():
            evaluation = Evaluation()
            result = None
            try:
                result = EvaluationsService._evaluate(variables, expression.expression)
            except Exception as e:
                evaluation.error_notes = str(e)
                task.save_error_note(str(e))
                logger.error(str(e))

            variables[variable_name] = result
            
            evaluation.expression_id = expression.id
            evaluation.data_type_id = expression.data_type_id
            evaluation.order_number = expression.order_number
            evaluation.verified = False
            evaluation = EvaluationsService.populate_value(evaluation, expression, result)
            
            evaluated.append(evaluation)

        return evaluated

    @staticmethod
    def _evaluate(variables: Dict[str, float], expression: str) -> float:
        """Evaluate a single expression with variable substitution."""
        variable_names = EvalEnvUtil.extract_variable_names(expression)
        eval_env = EvalEnvUtil.create_eval_environment(variables, variable_names, expression)
        expression = EvalEnvUtil.normalize_expression(expression)
        
        try:
            return eval(expression, eval_env)
        except Exception as e:
            raise ValueError(f"Error evaluating expression '{expression}': {str(e)}")

    @staticmethod
    def populate_value(evaluation: Evaluation, expression: Expression, result: Any) -> Evaluation:
        if expression.data_type_id == DataType.DATE:
            if isinstance(result, (str, datetime.datetime, datetime.date)):
                result = EvalEnvUtil._parse_date(result)
            else:
                logger.warning(f"Expression did not evaluate to a date: {result} | type: {type(result)} | expression: {expression}")
                result = None
                
            evaluation.date_value = result
            
            
        elif expression.data_type_id == DataType.NUMBER:
            if isinstance(result, (int, float)):
                result = float(result)
            else:
                logger.warning(f"Expression did not evaluate to a number: {result} | type: {type(result)} | expression: {expression}")
                result = None
                        
            evaluation.number_value = result
            
            
        elif expression.data_type_id == DataType.STRING:
            if isinstance(result, str):
                result = str(result)
            else:
                logger.warning(f"Expression did not evaluate to a string: {result} | type: {type(result)} | expression: {expression}")
                result = None
                
            evaluation.string_value = result
            
            
        elif expression.data_type_id == DataType.BOOLEAN:
            if isinstance(result, (bool, str)):
                result = bool(result)
            else:
                logger.warning(f"Expression did not evaluate to a boolean: {result} | type: {type(result)} | expression: {expression}")
                result = None
                
            evaluation.boolean_value = result
            
        return evaluation