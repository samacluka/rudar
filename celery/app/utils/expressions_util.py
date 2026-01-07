import logging
logger = logging.getLogger(__name__)

from typing import Dict, List
import re
import math
from app.models import Evaluation, Expression, Task, Conversion

class ExpressionsUtil:
    
    @staticmethod
    def isnull(var, default):
        if var is None:
            return default
        try:
            return float(var)
        except (ValueError, TypeError):
            return default
    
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
        
        # Set Functions
        'min': min,
        'max': max,

        # Absolute and Sign Manipulation
        'fabs': math.fabs,
        'copysign': math.copysign,

        # Utility
        'hypot': math.hypot,
        'nextafter': math.nextafter,
        
        # Error Handling Functions
        'isnull': isnull.__func__
    }
    
    safe_env = {
        '__builtins__': None,
        "None": None,
        **functions
    }

    @staticmethod
    def evaluate_expressions(variables: Dict[str, float], expressions: Dict[str, Expression], task: Task) -> List[Evaluation]:
        if expressions is None or len(expressions) == 0:
            return []

        evaluated = []

        for variable_name, expression in expressions.items():
            evaluation = Evaluation()
            result = None
            try:
                result = ExpressionsUtil._evaluate(variables, expression.expression)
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
    def evaluate_conversions(value: float, expressions: List[Conversion], task: Task) -> float:
        if expressions is None or len(expressions) == 0:
            return value

        variables = { "x": value }

        for expression in expressions:
            try:
                variables["x"] = ExpressionsUtil._evaluate(variables, expression)
            except Exception as e:
                task.save_error_note(str(e))
                logger.error(str(e))

        return variables["x"]

    @staticmethod
    def _evaluate(variables: Dict[str, float], expression: str) -> float:
        """Evaluate a single expression with variable substitution."""
        expression = ExpressionsUtil._substitute_variables(variables, expression)
        expression = ExpressionsUtil._normalize_syntax(expression)
        
        try:
            result = eval(expression, ExpressionsUtil.safe_env)
            if isinstance(result, (int, float)):
                return float(result)
            else:
                raise ValueError(f"Expression did not evaluate to a number: {result}")
        except Exception as e:
            raise ValueError(f"Error evaluating expression '{expression}': {str(e)}")

    @staticmethod
    def _substitute_variables(variables: Dict[str, float], expression: str) -> str:
        """Replace $variable references with their numeric values."""
        variable_pattern = re.compile(r"\$([a-zA-Z0-9_]+)")
        
        def replace_match(match):
            var_name = match.group(1)
            value = variables.get(var_name)
            if value is None:
                logger.warning(f"Variable {var_name} not avilable to expression {expression}")
                return None
            return str(value)
        
        return variable_pattern.sub(replace_match, expression)

    @staticmethod
    def _normalize_syntax(expression: str) -> str:
        """Convert mathematical expression to Python-compatible syntax."""
        
        # Handle implied multiplication (e.g., 2x, 2(x+1), (x+1)(x-1))
        # 1. Number followed by variable or opening parenthesis
        expression = re.sub(r'(\d)\s*([a-zA-Z\(])', r'\1*\2', expression)
        # 2. Closing parenthesis followed by variable or opening parenthesis
        expression = re.sub(r'([\)])\s*([a-zA-Z0-9\(])', r'\1*\2', expression)
        # 3. Variable followed by variable (e.g., xy -> x*y)
        expression = re.sub(r'([a-zA-Z])\s+([a-zA-Z])', r'\1*\2', expression)
        
        # Replace ^ with ** for exponentiation
        expression = expression.replace("^", "**")
        
        # Remove whitespace
        expression = expression.replace(" ", "")
        
        return expression