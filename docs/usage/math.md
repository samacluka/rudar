< [Table of Contents](./usage.md)

# Math

The Math page provides a powerful framework for defining constants, parameters, and mathematical expressions that enable sophisticated analysis and computation within the ETL process. This system allows users to extract meaningful insights from report data through mathematical relationships and derived calculations.

## Constants

Constants are predefined, unchanging values that serve as reference points for mathematical calculations and data analysis. They provide stable, reusable values across all reports and expressions.

![Constants Table](./imgs/constants_table.png)

### Purpose and Usage
- **Reference Values**: Standard mathematical and physical constants (π, g, c, etc.)
- **Conversion Factors**: Fixed conversion ratios between units
- **Industry Standards**: Regulatory limits, standard values, benchmarks
- **Configuration**: System-wide settings and parameters

### Constant Properties
- **Variable Name**: Unique identifier used in expressions (e.g., `pi`)
- **Display Name**: Human-readable name for UI display
- **Short Description**: Explanation of the constant's purpose and meaning
- **Value**: Numerical value of the constant
- **Unit**: Associated unit of measurement from the UOM system

### Variable Name Rules
- Can contain letters, numbers, and underscores
- Case-sensitive
- Cannot conflict with other math variables

### Common Examples
```
pi: 3.14159 (dimensionless)
gravity: 9.81 (m/s²)
avogadro: 6.022e23 (mol⁻¹)
boltzmann: 1.381e-23 (J/K)
```

## Parameters

Parameters define specific pieces of information that should be extracted from each report during the ETL process. They serve as the bridge between unstructured document content and structured data analysis.

![Parameters Table](./imgs/parameters_table.png)

### Parameter Types
Parameters support different data types to handle various kinds of extracted information:

#### String Parameters
- **Purpose**: Text-based information, names, descriptions
- **Unit**: Associated with dimensions for categorization
- **Examples**: Material names, equipment types, locations

#### Number Parameters
- **Purpose**: Numerical measurements, quantities, values
- **Unit**: Specific unit of measurement from UOM system
- **Examples**: Temperature, pressure, flow rate, concentration

#### Date Parameters
- **Purpose**: Temporal information, timestamps, durations
- **Unit**: Not applicable (N/A)
- **Examples**: Report dates, expiration dates, maintenance schedules

#### Boolean Parameters
- **Purpose**: Binary states, yes/no conditions
- **Unit**: Not applicable (N/A)
- **Examples**: Compliance status, test results, flags

### Parameter Properties
- **Variable Name**: Unique identifier for use in expressions
- **Display Name**: Human-readable name for reports and UI
- **Short Description**: Detailed description used in LLM prompting
- **Data Type**: String, Number, Date, or Boolean
- **Unit/Dimension**: Associated unit (for numbers) or dimension (for strings)

### LLM Integration
The short description is crucial for guiding LLM extraction:
- **Context**: Provides domain-specific context for accurate extraction
- **Format**: Specifies expected format and units
- **Examples**: May include examples of expected values

### Best Practices
- **Descriptive Names**: Use clear, descriptive variable names
- **Detailed Descriptions**: Provide comprehensive context for LLM
- **Appropriate Types**: Choose data types that match expected values
- **Consistent Units**: Use standard units for numerical parameters
- **Logical Grouping**: Order related parameters together

## Expressions

Expressions define mathematical relationships between parameters and constants, enabling the calculation of derived values and insights from extracted report data. They form the computational engine that transforms raw extracted data into meaningful analysis.

![Expressions Table](./imgs/expressions_table.png)

### Expression System
The expression system uses Python's `eval()` function for mathematical computation, providing powerful and flexible calculation capabilities.

### Variable References
Expressions can reference:
- **Parameters**: Extracted values from reports (e.g., `$temperature`, `$pressure`)
- **Constants**: Predefined constant values (e.g., `$pi`, `$gravity`)
- **Other Expressions**: Previously calculated expressions in order

### Expression Format
- **Variable Prefix**: Use `$` before variable names (PHP notation)
- **Mathematical Operations**: Standard Python operators (+, -, *, /, ^ or **, %)
- **Functions**: Full Python math library available (sin, cos, log, sqrt, etc.)
- **Parentheses**: Standard order of operations
- **Avoid Equalities**: There is no need to add `=` to an expression.

### Expression Examples
```
# Simple calculations
$output_power / $input_power

# Using constants
$mass * $gravity

# Complex calculations
($density * $velocity * $diameter) / $viscosity

# Using math functions
($temperature_celsius * 9/5) + 32

# Conditional calculations
$yield_strength / $applied_stress
```

### Expression Properties
- **Variable Name**: Unique identifier for this calculated value
- **Display Name**: Human-readable name for reports
- **Short Description**: Explanation of the calculation's purpose
- **Expression**: Mathematical formula using $variable notation
- **Unit**: Result unit of measurement

### Advanced Features

#### Expression Chaining
- **Sequential Calculation**: Expressions can use results from previous expressions
- **Complex Derivations**: Multi-step calculations across multiple expressions
- **Dependency Management**: Automatic tracking of expression dependencies
- **Order Optimization**: System suggests optimal expression ordering

#### Error Handling
- **Graceful Failure**: Handles division by zero and mathematical errors
- **Error Reporting**: Detailed error messages for debugging
- **Fallback Values**: Default values for failed calculations
- **Audit Trail**: Tracks calculation errors for analysis

### Best Practices

#### Expression Design
- **Clarity**: Use clear, readable expressions
- **Documentation**: Provide comprehensive descriptions
- **Validation**: Test expressions with sample data
- **Modularity**: Break complex calculations into multiple expressions

#### Variable Management
- **Naming Conventions**: Use consistent, descriptive variable names
- **Organization**: Order expressions logically
- **Dependencies**: Minimize circular dependencies
- **Validation**: Regularly check expression validity

#### Performance Optimization
- **Efficient Calculations**: Avoid unnecessary complex operations
- **Testing**: Validate with realistic data scenarios