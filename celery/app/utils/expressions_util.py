import logging
logger = logging.getLogger(__name__)

from typing import Dict, List, Set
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
    
    _base_safe_env = {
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
        variable_names = ExpressionsUtil._extract_variable_names(expression)
        eval_env = ExpressionsUtil._create_eval_environment(variables, variable_names, expression)
        expression = ExpressionsUtil._normalize_expression(expression)
        
        try:
            result = eval(expression, eval_env)
            if isinstance(result, (int, float)):
                return float(result)
            else:
                raise ValueError(f"Expression did not evaluate to a number: {result} | expression: {expression}")
        except Exception as e:
            raise ValueError(f"Error evaluating expression '{expression}': {str(e)}")

    @staticmethod
    def _extract_variable_names(expression: str) -> Set[str]:
        """Extract all variable names (with $ prefix) from expression."""
        pattern = re.compile(r"\$([a-zA-Z0-9_]+)")
        matches = pattern.findall(expression)
        return set(matches)

    @staticmethod
    def _create_eval_environment(variables: Dict[str, float], variable_names: Set[str], expression: str) -> Dict:
        """Create evaluation environment with variables."""
        eval_env = ExpressionsUtil._base_safe_env.copy()
        
        for var_name in variable_names:
            value = variables.get(var_name)
            if value is not None:
                eval_env[var_name] = float(value)
            else:
                logger.warning(f"Variable {var_name} not available in expression: {expression}")
                eval_env[var_name] = None
        
        return eval_env

    @staticmethod
    def _normalize_expression(expression: str) -> str:
        """
        Normalize expression for evaluation.
        - Convert ^ to ** for exponentiation
        - Remove any `$` which prepend variable names
        """
        return expression.replace("^", "**").replace("$", "")