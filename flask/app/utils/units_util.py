import itertools
import pint

# Initialize the UnitRegistry
ureg = pint.UnitRegistry()

def converter(value: float, from_unit: str, to_unit: str) -> float:
    from_unit = from_unit.replace("^", "**")
    to_unit = to_unit.replace("^", "**")
    
    from_quantity = value * ureg(from_unit)
    to_quantity = from_quantity.to(ureg(to_unit))
    
    return to_quantity.magnitude
