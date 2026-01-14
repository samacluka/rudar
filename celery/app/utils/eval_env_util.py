import logging
logger = logging.getLogger(__name__)

import math
import re
import datetime
from typing import Dict, Set

from app.utils.string_util import cut_around

class EvalEnvUtil:
    
    @staticmethod
    def _isnull(var, default):
        """Handle null values with default."""
        if var is None:
            return default
        try:
            return float(var)
        except (ValueError, TypeError):
            return default
        
    @staticmethod
    def _is_numeric_string(s):
        """Check if string can be converted to number."""
        try:
            float(s)
            return True
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def _parse_date(date_str):
        """Parse various date formats."""
        if isinstance(date_str, datetime.date):
            return date_str
        if isinstance(date_str, datetime.datetime):
            return date_str.date()
        
        formats = [
            '%Y-%m-%d', '%Y/%m/%d', '%d-%m-%Y', '%d/%m/%Y',
            '%Y-%m-%d %H:%M:%S', '%Y/%m/%d %H:%M:%S'
        ]
        
        for fmt in formats:
            try:
                if ' ' in fmt:
                    return datetime.datetime.strptime(str(date_str), fmt).date()
                return datetime.datetime.strptime(str(date_str), fmt).date()
            except (ValueError, TypeError):
                continue
        
        try:
            # Try float as timestamp
            timestamp = float(date_str)
            return datetime.datetime.fromtimestamp(timestamp).date()
        except (ValueError, TypeError):
            raise ValueError(f"Cannot parse date: {date_str}")
    
    @staticmethod
    def _date_diff(date1, date2, unit='days'):
        """Calculate difference between two dates."""
        d1 = EvalEnvUtil._parse_date(date1)
        d2 = EvalEnvUtil._parse_date(date2)
        
        delta = abs(d1 - d2)
        
        if unit == 'days':
            return delta.days
        elif unit == 'months':
            return (d1.year - d2.year) * 12 + (d1.month - d2.month)
        elif unit == 'years':
            return d1.year - d2.year
        elif unit == 'weeks':
            return delta.days // 7
        else:
            return delta.days
    
    @staticmethod
    def _date_add(date, value, unit='days'):
        """Add time to a date."""
        d = EvalEnvUtil._parse_date(date)
        
        if unit == 'days':
            return d + datetime.timedelta(days=value)
        elif unit == 'months':
            month = d.month - 1 + value
            year = d.year + month // 12
            month = month % 12 + 1
            day = min(d.day, [31,
                29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
                31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month-1])
            return datetime.date(year, month, day)
        elif unit == 'years':
            try:
                return d.replace(year=d.year + value)
            except ValueError:
                # Handle February 29 on non-leap years
                return datetime.date(d.year + value, d.month, min(d.day, 28))
        else:
            return d + datetime.timedelta(days=value)
    
    @staticmethod
    def _if(condition, true_value, false_value):
        """Conditional if function."""
        return true_value if condition else false_value
    
    @staticmethod
    def _switch(value, *args):
        """
            Switch/case like functionality.
            Usage: switch($product, 'gold', 0.1, 'silver', 0.05, 0)
                    if product is gold = 0.1
                    if product is silver = 0.05
                    else 0
        """
        if len(args) % 2 != 0:
            default = args[-1]
            args = args[:-1]
        else:
            default = None
        
        for i in range(0, len(args), 2):
            if value == args[i]:
                return args[i + 1]
        
        return default
    
    @staticmethod
    def _coalesce(*args):
        """Return first non-null value."""
        for arg in args:
            if arg is not None:
                return arg
        return None
    
    @staticmethod
    def _in(value, *args):
        """Check if value is in list."""
        return value in args
    
    @staticmethod
    def _between(value, low, high):
        """Check if value is between low and high (inclusive)."""
        return low <= value <= high
    
    @staticmethod
    def _string_length(s):
        """Get string length."""
        return len(str(s))
    
    @staticmethod
    def _substring(s, start, length=None):
        """Extract substring."""
        s = str(s)
        if length is None:
            return s[start:]
        return s[start:start + length]
    
    @staticmethod
    def _concat(*args):
        """Concatenate strings."""
        return ''.join(str(arg) for arg in args)
    
    @staticmethod
    def _round(value, decimals=0):
        """Round number to specified decimals."""
        return round(float(value), decimals)
    
    @staticmethod
    def _regex_match(pattern, string):
        """Check if string matches regex pattern."""
        return bool(re.match(pattern, str(string)))
    
    @staticmethod
    def _regex_extract(pattern, string, group=0):
        """Extract regex match group."""
        match = re.search(pattern, str(string))
        if match:
            return match.group(group)
        return None
    
    @staticmethod
    def _list_sum(lst):
        """Sum of list elements."""
        return sum(float(x) for x in lst if EvalEnvUtil._is_numeric_string(x))
    
    @staticmethod
    def _list_avg(lst):
        """Average of list elements."""
        numbers = [float(x) for x in lst if EvalEnvUtil._is_numeric_string(x)]
        return sum(numbers) / len(numbers) if numbers else 0
    
    @staticmethod
    def _list_contains(lst, value):
        """Check if list contains value."""
        return value in lst
    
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
        'round': _round.__func__,

        # Absolute and Sign Manipulation
        'abs': abs,
        'fabs': math.fabs,
        'copysign': math.copysign,

        # Utility
        'hypot': math.hypot,
        'nextafter': math.nextafter,
        
        # Error Handling Functions
        'isnull': _isnull.__func__,
        
        # Date functions
        'date_diff': _date_diff.__func__,
        'date_add': _date_add.__func__,
        'parse_date': _parse_date.__func__,
        'today': datetime.date.today,
        
        # String functions
        'str_len': _string_length.__func__,
        'substr': _substring.__func__,
        'concat': _concat.__func__,
        'upper': str.upper,
        'lower': str.lower,
        'trim': str.strip,
        
        # Logic and control flow
        'if': _if.__func__,
        'switch': _switch.__func__,
        'coalesce': _coalesce.__func__,
        'in': _in.__func__,
        'between': _between.__func__,
        
        # List/array functions
        'list_sum': _list_sum.__func__,
        'list_avg': _list_avg.__func__,
        'list_contains': _list_contains.__func__,
        'len': len,
        'min': min,
        'max': max,
        
        # Regex functions
        'regex_match': _regex_match.__func__,
        'regex_extract': _regex_extract.__func__,
        
        # Type conversion
        'int': int,
        'float': float,
        'str': str,
        'bool': bool,
    }
    
    _base_safe_env = {
        '__builtins__': {
            'True': True,
            'False': False,
            'None': None,
            'bool': bool,
            'int': int,
            'float': float,
            'str': str,
            'list': list,
            'tuple': tuple,
            'dict': dict
        },
        **functions
    }
    
    
    @staticmethod
    def extract_variable_names(expression: str) -> Set[str]:
        """Extract all variable names (with $ prefix) from expression."""
        pattern = re.compile(r"\$([a-zA-Z0-9_]+)")
        matches = pattern.findall(expression)
        return set(matches)

    @staticmethod
    def create_eval_environment(variables: Dict[str, float], variable_names: Set[str], expression: str) -> Dict:
        """Create evaluation environment with variables."""
        eval_env = EvalEnvUtil._base_safe_env.copy()
        
        for var_name in variable_names:
            value = variables.get(var_name)
            eval_env[var_name] = value
            if value is None:
                logger.warning(f"Variable {var_name} not available for expression: {cut_around(expression, var_name)}")
        
        return eval_env

    @staticmethod
    def normalize_expression(expression: str) -> str:
        """
        Normalize expression for evaluation.
        - Convert ^ to ** for exponentiation
        - Remove any `$` which prepend variable names
        """
        return expression.replace("^", "**").replace("$", "")
