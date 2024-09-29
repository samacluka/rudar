import pint

ureg = pint.UnitRegistry()

def converter(value: float, from_unit: str, to_unit: str) -> float:
    if value is None or from_unit is None or to_unit is None:
        raise ValueError("Cannot convert None value")

    from_unit = from_unit.replace("^", "**")
    to_unit = to_unit.replace("^", "**")
    
    from_quantity = value * ureg(from_unit)
    to_quantity = from_quantity.to(ureg(to_unit))
    
    return to_quantity.magnitude
