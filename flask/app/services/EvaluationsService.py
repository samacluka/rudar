from typing import List
from app.models import Constant, Evaluation, Expression, Report
from app.services import ReportParametersService
from app.utils.expressions_util import ExpressionsUtil

def evaluate_expressions(report: Report) -> List[Evaluation]:
    variables = {}
    
    constants = Constant.getAll()
    constants = constants if constants is not None else []
    constants_map = {constant.variable_name: constant.value for constant in constants}
    variables.update(constants_map)
    
    report_parameters = ReportParametersService.get_number_types_by_report_id_with_parameters(report.id)
    report_parameters = report_parameters if report_parameters is not None else []
    report_parameters_map = {rp.parameter.variable_name: rp.number_value
                                for rp in report_parameters if rp.parameter is not None}
    variables.update(report_parameters_map)
    
    # Fetch all expressions and create a dictionary of variable names and expressions
    expression_list = Expression.getAll()
    expression_list = expression_list if expression_list is not None else []
    expressions = {expression.variable_name: expression for expression in expression_list}

    # Evaluate the expressions
    evaluations = ExpressionsUtil.evaluate_expressions(variables, expressions, report)

    # Set reportId for each evaluation and save
    for evaluation in evaluations:
        evaluation.report_id = report.id

    return Evaluation.saveAll(evaluations)
        