# Units

The Units page provides a comprehensive framework for handling unit conversions in the ETL process. This system ensures that data extracted by LLMs can be normalized to consistent units of measurement, enabling accurate analysis and comparison across different reports.

## Dimensions

Dimensions represent categories or types of measurements that group related units together. They provide the organizational structure for the unit system and ensure that conversions only occur between compatible units.

### Purpose
- **Categorization**: Groups units by measurement type (length, weight, temperature, etc.)
- **Validation**: Prevents invalid conversions between incompatible measurement types
- **Organization**: Provides a hierarchical structure for unit management

### Common Dimensions
- **Length**: meters, feet, inches, kilometers, miles
- **Weight/Mass**: kilograms, pounds, grams, ounces
- **Temperature**: Celsius, Fahrenheit, Kelvin
- **Volume**: liters, gallons, cubic meters, fluid ounces
- **Pressure**: Pascal, bar, PSI, atmospheres
- **Energy**: Joules, calories, kilowatt-hours
- **Time**: seconds, minutes, hours, days

### Management
- **Create**: Add new dimensions for specialized measurement types
- **Edit**: Modify dimension names as needed
- **Delete**: Remove dimensions (only if no units are assigned)
- **Validation**: System prevents deletion of dimensions with associated units

## Units 

Units of Measurement (UOM) are the specific measurement values within each dimension. They define the actual units that the LLM can extract from documents and the target units for normalization.

### Unit Properties
- **Name**: Full descriptive name (e.g., "kilometer", "pound per square inch")
- **Symbol**: Short notation (e.g., "km", "psi")
- **Dimension**: Parent dimension that categorizes the unit type

### Usage in Application
- **LLM Extraction**: Units are used as targets for LLM parameter extraction
- **Data Normalization**: Extracted values are converted to standard units
- **Display**: Units are shown in reports and analysis interfaces
- **Validation**: Ensures extracted data matches expected unit types

### Unit Types
#### Base Units
- Fundamental units within a dimension (e.g., meter, kilogram, second)
- Used as reference points for conversions
- Typically SI units for scientific consistency

#### Derived Units
- Combinations of base units (e.g., Newton = kg⋅m/s²)
- Complex measurements like velocity, acceleration
- May have special conversion rules

#### Common Units
- Frequently used units in specific domains
- Industry-standard measurements
- Regional variations (imperial vs metric)

### Management Features
- **Add**: Create new units with name, symbol, and dimension
- **Edit**: Modify unit properties while maintaining data integrity
- **Delete**: Remove units (with validation for existing data)
- **Search**: Filter units by dimension, name, or symbol
- **Validation**: Prevents duplicate symbols within dimensions

## Conversions

Conversions define the mathematical relationships between units within the same dimension. This system enables automatic conversion from LLM-extracted units to user-preferred units during the ETL process.

### Conversion Process
1. **Extraction**: LLM extracts values with their detected units
2. **Path Finding**: System finds conversion path from extracted to target unit
3. **Chain Execution**: Applies conversion expressions in sequence
4. **Normalization**: Final value expressed in desired unit

### Conversion Expression Format
- **Variable**: Use `$x` to represent the input value
- **Mathematical Operations**: Standard Python math expressions
- **Functions**: Available Python math functions (sin, cos, log, sqrt, etc.)
- **Examples**:
  - Celsius to Fahrenheit: `($x * 9/5) + 32`
  - Kilometers to miles: `$x * 0.621371`
  - PSI to Pascal: `$x * 6894.76`

### Conversion Path Algorithm
The system uses intelligent path finding to handle complex conversions:

#### Direct Conversion
- Single-step conversion between related units
- Most efficient and accurate method
- Example: kilometers → miles

#### Multi-step Conversion
- Chain of intermediate conversions when direct path unavailable
- System automatically finds optimal path
- Example: inches → centimeters → meters → kilometers

#### Conversion Validation
- **Dimension Check**: Ensures units belong to same dimension
- **Path Existence**: Verifies conversion path exists
- **Circular Reference**: Prevents infinite loops
- **Expression Validation**: Tests conversion expressions for validity

### Advanced Features

#### Bidirectional Conversions
- System can automatically calculate reverse conversions
- Still requires explicit definition for accuracy
- Manual definition preferred for precision

#### Compound Conversions
- Handles complex units with multiple dimensions
- Example: converting fuel efficiency (L/100km to mpg)
- Maintains dimensional consistency

#### Temperature Conversions
- Special handling for non-linear conversions
- Celsius, Fahrenheit, Kelvin with proper offsets
- Preserves absolute vs relative temperature distinctions

### Error Handling
- **No Path Found**: Clear error when conversion impossible
- **Invalid Expression**: Syntax error reporting for expressions
- **Dimension Mismatch**: Prevents cross-dimension conversions
- **Division by Zero**: Protection against mathematical errors

### Best Practices

#### Conversion Design
- **Precision**: Use appropriate precision for conversions
- **Standards**: Follow international standards where applicable
- **Testing**: Verify conversions with known values
- **Documentation**: Comment complex conversion expressions

#### Unit Organization
- **Consistency**: Use standard naming conventions
- **Hierarchy**: Place related units in logical groups
- **Symbols**: Use internationally recognized symbols
- **Completeness**: Ensure comprehensive coverage for each dimension

#### Performance Considerations
- **Caching**: System caches conversion paths for efficiency
- **Optimization**: Prefer direct conversions over multi-step
- **Validation**: Minimal overhead for common conversions
- **Scalability**: Handles large conversion graphs efficiently

### Integration with ETL Process

#### Parameter Extraction
- Units guide LLM extraction process
- Context provided for unit identification
- Validation of extracted unit types

#### Data Processing
- Automatic conversion during expression evaluation
- Consistent units for mathematical calculations
- Error tracking for conversion failures

#### Reporting
- Display in user-preferred units
- Option to show original extracted values
- Conversion metadata for audit trails