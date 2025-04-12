import logging
logger = logging.getLogger(__name__)

from typing import Dict, List
import re
import math
from app.models import Evaluation, Expression, Task, Conversion
from collections import deque

class ExpressionsUtil:
    functions = {
        # Trigonometric
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'asin': math.asin,
        'acos': math.acos,
        'atan': math.atan,
        'atan2': math.atan2,

        # Hyperbolic
        'sinh': math.sinh,
        'cosh': math.cosh,
        'tanh': math.tanh,
        'asinh': math.asinh,
        'acosh': math.acosh,
        'atanh': math.atanh,

        # Exponential and Logarithmic
        'exp': math.exp,
        'expm1': math.expm1,
        'log': math.log,
        'log10': math.log10,
        'log2': math.log2,
        'log1p': math.log1p,

        # Power
        'pow': math.pow,
        'sqrt': math.sqrt,

        # Factorial and Combinatorics
        'factorial': math.factorial,
        'comb': math.comb,
        'perm': math.perm,

        # Angle Conversion
        'degrees': math.degrees,
        'radians': math.radians,

        # Special Functions
        'gamma': math.gamma,
        'lgamma': math.lgamma,
        'erf': math.erf,
        'erfc': math.erfc,

        # Rounding and Remainder
        'ceil': math.ceil,
        'floor': math.floor,
        'trunc': math.trunc,
        'fmod': math.fmod,
        'remainder': math.remainder,

        # Absolute and Sign Manipulation
        'fabs': math.fabs,
        'copysign': math.copysign,

        # Utility
        'hypot': math.hypot,
        'nextafter': math.nextafter,
    }

    @staticmethod
    def evaluate_expressions(variables: Dict[str, float], expressions: Dict[str, Expression], task: Task):
        if expressions is None or len(expressions) == 0:
            return []

        evaluated = []

        for variable_name, expression in expressions.items():
            evaluation = Evaluation()
            result = None
            try:
                result = ExpressionsUtil.evaluate(variables, expression.expression)
            except Exception as e:
                evaluation.error_notes = str(e)
                task.save_error_note(str(e))
                logger.error(str(e))

            variables[variable_name] = result
            
            evaluation.expression_id = expression.id
            evaluation.value = result
            evaluation.order_number = expression.order_number
            evaluation.verified = False
            
            evaluated.append(evaluation)

        return evaluated
    
    @staticmethod
    def evaluate_conversions(value: float, expressions: List[Conversion], task: Task):
        if expressions is None or len(expressions) == 0:
            return value

        variables = { "x": value }

        for expression in expressions:
            try:
                variables["x"] = ExpressionsUtil.evaluate(variables, expression)
            except Exception as e:
                task.save_error_note(str(e))
                logger.error(str(e))

        return variables["x"]

    @staticmethod
    def evaluate(variables, expression):
        # Replace variables with their values
        found_variables = ExpressionsUtil.get_variables(expression)
        for var in found_variables:
            value = variables.get(var)
            if value is None:
                raise ValueError(f"Variable {var} not found or invalid")
            expression = expression.replace(f"${var}", str(value))

        return ExpressionsUtil.evaluate_expression(expression)

    @staticmethod
    def get_variables(expression):
        pattern = re.compile(r"\$([a-zA-Z0-9_]+)")
        variables = pattern.findall(expression)
        return sorted(variables, key=len, reverse=True)

    @staticmethod
    def evaluate_expression(expression):
        # Handle functions in the expression
        expression = ExpressionsUtil.handle_functions(expression)

        # Remove spaces
        expression = expression.replace(" ", "")

        values = deque()
        ops = deque()

        i = 0
        while i < len(expression):
            c = expression[i]

            # Handle negative numbers
            if c == '-' and (i == 0 or expression[i - 1] == '(' or ExpressionsUtil.is_operator(expression[i - 1])):
                sb = [c]
                i += 1
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    sb.append(expression[i])
                    i += 1
                values.append(float("".join(sb)))
                continue

            # Handle numbers
            elif c.isdigit() or c == '.':
                sb = []
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    sb.append(expression[i])
                    i += 1
                values.append(float("".join(sb)))
                continue

            # Handle opening bracket
            elif c == '(':
                ops.append(c)

            # Handle closing bracket
            elif c == ')':
                while ops and ops[-1] != '(':
                    values.append(ExpressionsUtil.apply_op(ops.pop(), values.pop(), values.pop()))
                ops.pop()  # pop '('

            # Handle operators
            elif ExpressionsUtil.is_operator(c):
                while ops and ExpressionsUtil.has_precedence(c, ops[-1]):
                    values.append(ExpressionsUtil.apply_op(ops.pop(), values.pop(), values.pop()))
                ops.append(c)

            i += 1

        # Apply remaining operators
        while ops:
            values.append(ExpressionsUtil.apply_op(ops.pop(), values.pop(), values.pop()))

        return values.pop()

    @staticmethod
    def handle_functions(expression):
        for func in ExpressionsUtil.functions.keys():
            pattern = re.compile(rf"{func}\((.*?)\)")
            matches = pattern.finditer(expression)

            for match in matches:
                start, end = match.span()
                args_str = match.group(1)
                args = [ExpressionsUtil.evaluate_expression(arg.strip()) for arg in args_str.split(',')]
                result = ExpressionsUtil.functions[func](*args)
                expression = expression[:start] + str(result) + expression[end:]

        return expression

    @staticmethod
    def is_operator(c):
        return c in '+-*/%^'

    @staticmethod
    def has_precedence(op1, op2):
        if op2 == '(' or op2 == ')':
            return False
        if op1 in '*/%' and op2 in '+-':
            return False
        if op1 == '^' and op2 != '^':
            return False
        return True

    @staticmethod
    def apply_op(op, b, a):
        if op == '+':
            return a + b
        if op == '-':
            return a - b
        if op == '*':
            return a * b
        if op == '/':
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a / b
        if op == '%':
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a % b
        if op == '^':
            return math.pow(a, b)
        return 0
