import itertools
import pint

# Initialize the UnitRegistry
ureg = pint.UnitRegistry()

# Dictionary where keys are dimensions and values are lists of units
dimension_to_units = {}
unit_to_dimension = {}

# Populate the dictionaries as before
for unit in ureg:
    try:
        dimension_name = str(ureg.get_dimensionality(unit))
        unit_name = str(unit)

        if dimension_name not in dimension_to_units:
            dimension_to_units[dimension_name] = []
        dimension_to_units[dimension_name].append(unit_name)

        unit_to_dimension[unit_name] = dimension_name

    except Exception:
        pass
    
def find_unit_siblings(unit):
    # Get the dimension of the input unit
    dimension = unit_to_dimension.get(unit)
    
    if not dimension:
        print(f"Unit '{unit}' is not recognized or has no associated dimension.")
        return []

    # Get all units for that dimension
    return dimension_to_units.get(dimension, [])

def converter(value: float, from_unit: str, to_unit: str) -> float:
    from_unit = from_unit.replace("^", "**")
    to_unit = to_unit.replace("^", "**")
    
    from_quantity = value * ureg(from_unit)
    to_quantity = from_quantity.to(ureg(to_unit))
    
    return to_quantity.magnitude

def generate_unit_permutations(input_string):
    import re

    # Regular expression to match individual units in the input string
    unit_pattern = re.compile(r'\b\w+\b')
    units_in_string = unit_pattern.findall(input_string)

    # Map units to their dimensions
    dimension_components = []
    for unit in units_in_string:
        dimension = unit_to_dimension.get(unit, None)
        if dimension:
            dimension_components.append((unit, dimension))
        else:
            # If unit is not recognized, use it as-is in the permutation
            dimension_components.append((unit, None))

    # Create permutations by substituting dimensions with available units
    permutations = set()
    component_options = []

    for unit, dimension in dimension_components:
        if dimension and dimension in dimension_to_units:
            # Replace dimension with all corresponding units
            component_options.append(dimension_to_units[dimension])
        else:
            # If the dimension is None, keep the original unit
            component_options.append([unit])

    # Generate all combinations of units
    for combo in itertools.product(*component_options):
        permuted_string = input_string
        for original_unit, new_unit in zip(units_in_string, combo):
            permuted_string = permuted_string.replace(original_unit, new_unit, 1)

        # Check if the combination matches an existing dimension name
        dimensionality_string = str(ureg.get_dimensionality(permuted_string))
        dimensionality_name = dimensionality_string.strip('[]')
        
        if dimensionality_name in dimension_to_units and permuted_string not in dimension_to_units[dimensionality_name]:
            permutations.add(permuted_string)

    # Convert set to list and sort
    return sorted(permutations)
