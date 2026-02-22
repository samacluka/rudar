-- Insert into data_types if table is empty
INSERT INTO `data_types` (`id`, `name`)
SELECT 1, 'String' UNION ALL
SELECT 2, 'Date' UNION ALL
SELECT 3, 'Number' UNION ALL
SELECT 4, 'Boolean'
WHERE NOT EXISTS (SELECT 1 FROM `data_types`);

-- Insert into dimensions if table is empty
INSERT INTO `dimensions` (`name`)
SELECT 'Dimensionless' UNION ALL
SELECT 'Length' UNION ALL
SELECT 'Time' UNION ALL
SELECT 'Mass' UNION ALL
SELECT 'Temperature' UNION ALL
SELECT 'Area' UNION ALL
SELECT 'Volume' UNION ALL
SELECT 'Frequency' UNION ALL
SELECT 'Speed' UNION ALL
SELECT 'Flow Rate' UNION ALL
SELECT 'Acceleration' UNION ALL
SELECT 'Force' UNION ALL
SELECT 'Energy' UNION ALL
SELECT 'Power' UNION ALL
SELECT 'Momentum' UNION ALL
SELECT 'Density' UNION ALL
SELECT 'Pressure' UNION ALL
SELECT 'Torque' UNION ALL
SELECT 'Viscosity' UNION ALL
SELECT 'Fluidity' UNION ALL
SELECT 'Concentration' UNION ALL
SELECT 'Cost Frequency'
WHERE NOT EXISTS (SELECT 1 FROM `dimensions`);

-- Insert into uoms if table is empty
INSERT INTO `uoms` (`name`, `symbol`, `dimension_id`)
SELECT 'Each', 'ea', (SELECT id FROM dimensions WHERE name = 'Dimensionless') UNION ALL
SELECT 'Dozen', 'doz', (SELECT id FROM dimensions WHERE name = 'Dimensionless') UNION ALL
SELECT 'Percent', '%', (SELECT id FROM dimensions WHERE name = 'Dimensionless') UNION ALL
SELECT 'Meter', 'm', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Centimeter', 'cm', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Kilometer', 'km', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Inch', 'in', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Foot', 'ft', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Mile', 'mi', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Millimeter', 'mm', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Yard', 'yd', (SELECT id FROM dimensions WHERE name = 'Length') UNION ALL
SELECT 'Millisecond', 'ms', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Second', 's', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Minute', 'min', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Hour', 'hr', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Day', 'day', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Week', 'week', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Month', 'month', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Year', 'year', (SELECT id FROM dimensions WHERE name = 'Time') UNION ALL
SELECT 'Milligram', 'mg', (SELECT id FROM dimensions WHERE name = 'Mass') UNION ALL
SELECT 'Gram', 'g', (SELECT id FROM dimensions WHERE name = 'Mass') UNION ALL
SELECT 'Kilogram', 'kg', (SELECT id FROM dimensions WHERE name = 'Mass') UNION ALL
SELECT 'Tonne', 't', (SELECT id FROM dimensions WHERE name = 'Mass') UNION ALL
SELECT 'Ounce', 'oz', (SELECT id FROM dimensions WHERE name = 'Mass') UNION ALL
SELECT 'Pound', 'lb', (SELECT id FROM dimensions WHERE name = 'Mass') UNION ALL
SELECT 'Degree Celsius', '°C', (SELECT id FROM dimensions WHERE name = 'Temperature') UNION ALL
SELECT 'Degree Fahrenheit', '°F', (SELECT id FROM dimensions WHERE name = 'Temperature') UNION ALL
SELECT 'Kelvin', 'K', (SELECT id FROM dimensions WHERE name = 'Temperature') UNION ALL
SELECT 'Square meter', 'm²', (SELECT id FROM dimensions WHERE name = 'Area') UNION ALL
SELECT 'Square kilometer', 'km²', (SELECT id FROM dimensions WHERE name = 'Area') UNION ALL
SELECT 'Square foot', 'sq ft', (SELECT id FROM dimensions WHERE name = 'Area') UNION ALL
SELECT 'Hectare', 'ha', (SELECT id FROM dimensions WHERE name = 'Area') UNION ALL
SELECT 'Acre', 'acre', (SELECT id FROM dimensions WHERE name = 'Area') UNION ALL
SELECT 'Cubic meter', 'm³', (SELECT id FROM dimensions WHERE name = 'Volume') UNION ALL
SELECT 'Liter', 'L', (SELECT id FROM dimensions WHERE name = 'Volume') UNION ALL
SELECT 'Milliliter', 'mL', (SELECT id FROM dimensions WHERE name = 'Volume') UNION ALL
SELECT 'Gallon', 'gal', (SELECT id FROM dimensions WHERE name = 'Volume') UNION ALL
SELECT 'Cubic foot', 'cu ft', (SELECT id FROM dimensions WHERE name = 'Volume') UNION ALL
SELECT 'Hertz', 'Hz', (SELECT id FROM dimensions WHERE name = 'Frequency') UNION ALL
SELECT 'Kilohertz', 'kHz', (SELECT id FROM dimensions WHERE name = 'Frequency') UNION ALL
SELECT 'Revolutions per minute', 'rpm', (SELECT id FROM dimensions WHERE name = 'Frequency') UNION ALL
SELECT 'Meter per second', 'm/s', (SELECT id FROM dimensions WHERE name = 'Speed') UNION ALL
SELECT 'Kilometer per hour', 'km/h', (SELECT id FROM dimensions WHERE name = 'Speed') UNION ALL
SELECT 'Mile per hour', 'mph', (SELECT id FROM dimensions WHERE name = 'Speed') UNION ALL
SELECT 'Meter per year', 'm/y', (SELECT id FROM dimensions WHERE name = 'Speed') UNION ALL
SELECT 'Foot per second', 'ft/s', (SELECT id FROM dimensions WHERE name = 'Speed') UNION ALL
SELECT 'Knot', 'kn', (SELECT id FROM dimensions WHERE name = 'Speed') UNION ALL
SELECT 'Cubic meter per second', 'm³/s', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Cubic meter per hour', 'm³/h', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Cubic foot per second', 'ft³/s', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Liter per minute', 'L/min', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Liter per second', 'L/s', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Megaliter per day', 'ML/d', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'US Gallon per minute', 'gal/min', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Tonnes per hour', 't/h', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Kilotonnes per year', 'kt/y', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Megatonnes per year', 'Mt/y', (SELECT id FROM dimensions WHERE name = 'Flow Rate') UNION ALL
SELECT 'Meter per second squared', 'm/s²', (SELECT id FROM dimensions WHERE name = 'Acceleration') UNION ALL
SELECT 'Gal', 'Gal', (SELECT id FROM dimensions WHERE name = 'Acceleration') UNION ALL
SELECT 'Newton', 'N', (SELECT id FROM dimensions WHERE name = 'Force') UNION ALL
SELECT 'Pound-force', 'lbf', (SELECT id FROM dimensions WHERE name = 'Force') UNION ALL
SELECT 'Joule', 'J', (SELECT id FROM dimensions WHERE name = 'Energy') UNION ALL
SELECT 'Kilowatt-hour', 'kWh', (SELECT id FROM dimensions WHERE name = 'Energy') UNION ALL
SELECT 'Calorie', 'cal', (SELECT id FROM dimensions WHERE name = 'Energy') UNION ALL
SELECT 'Watt', 'W', (SELECT id FROM dimensions WHERE name = 'Power') UNION ALL
SELECT 'Kilowatt', 'kW', (SELECT id FROM dimensions WHERE name = 'Power') UNION ALL
SELECT 'Horsepower', 'hp', (SELECT id FROM dimensions WHERE name = 'Power') UNION ALL
SELECT 'Kilogram meter per second', 'kg·m/s', (SELECT id FROM dimensions WHERE name = 'Momentum') UNION ALL
SELECT 'Kilogram per cubic meter', 'kg/m³', (SELECT id FROM dimensions WHERE name = 'Density') UNION ALL
SELECT 'Gram per cubic centimeter', 'g/cm³', (SELECT id FROM dimensions WHERE name = 'Density') UNION ALL
SELECT 'Pascal', 'Pa', (SELECT id FROM dimensions WHERE name = 'Pressure') UNION ALL
SELECT 'Bar', 'bar', (SELECT id FROM dimensions WHERE name = 'Pressure') UNION ALL
SELECT 'Pound per square inch', 'psi', (SELECT id FROM dimensions WHERE name = 'Pressure') UNION ALL
SELECT 'Newton-meter', 'N·m', (SELECT id FROM dimensions WHERE name = 'Torque') UNION ALL
SELECT 'Pound-foot', 'lb·ft', (SELECT id FROM dimensions WHERE name = 'Torque') UNION ALL
SELECT 'Pascal-second', 'Pa·s', (SELECT id FROM dimensions WHERE name = 'Viscosity') UNION ALL
SELECT 'Poise', 'P', (SELECT id FROM dimensions WHERE name = 'Viscosity') UNION ALL
SELECT 'Reciprocal pascal-second', '1/(Pa·s)', (SELECT id FROM dimensions WHERE name = 'Fluidity') UNION ALL
SELECT 'Rhe', 'rhe', (SELECT id FROM dimensions WHERE name = 'Fluidity') UNION ALL
SELECT 'Parts per million', 'ppm', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Percent', '%', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Kilogram per kilogram', 'kg/kg', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Grams per Tonne', 'g/t', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Kilogram per Tonne', 'kg/t', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Kilogram per Megaton', 'kg/Mt', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Cost per Hour', 'cost/h', (SELECT id FROM dimensions WHERE name = 'Cost Frequency') UNION ALL
SELECT 'Cost per Shift', 'cost/shift', (SELECT id FROM dimensions WHERE name = 'Cost Frequency')
WHERE NOT EXISTS (SELECT 1 FROM `uoms`);

-- Insert into conversions if table is empty
INSERT INTO `conversions` (`from_uom_id`, `to_uom_id`, `expression`)

-- Dimensionless conversions
SELECT (SELECT id FROM uoms WHERE name = 'Each'), (SELECT id FROM uoms WHERE name = 'Dozen'), '($x / 12)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Dozen'), (SELECT id FROM uoms WHERE name = 'Each'), '($x * 12)' UNION ALL

-- Length conversions
SELECT (SELECT id FROM uoms WHERE name = 'Millimeter'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Yard'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x * 0.9144)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter'), (SELECT id FROM uoms WHERE name = 'Yard'), '($x / 0.9144)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter'), (SELECT id FROM uoms WHERE name = 'Centimeter'), '($x * 100)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Centimeter'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x / 100)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter'), (SELECT id FROM uoms WHERE name = 'Kilometer'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter'), (SELECT id FROM uoms WHERE name = 'Inch'), '($x / 0.0254)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Inch'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x * 0.0254)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Foot'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x * 0.3048)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter'), (SELECT id FROM uoms WHERE name = 'Foot'), '($x / 0.3048)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Mile'), (SELECT id FROM uoms WHERE name = 'Meter'), '($x * 1609.34)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter'), (SELECT id FROM uoms WHERE name = 'Mile'), '($x / 1609.34)' UNION ALL

-- Time conversions
SELECT (SELECT id FROM uoms WHERE name = 'Second'), (SELECT id FROM uoms WHERE name = 'Minute'), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Minute'), (SELECT id FROM uoms WHERE name = 'Second'), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hour'), (SELECT id FROM uoms WHERE name = 'Minute'), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Minute'), (SELECT id FROM uoms WHERE name = 'Hour'), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hour'), (SELECT id FROM uoms WHERE name = 'Day'), '($x / 24)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Day'), (SELECT id FROM uoms WHERE name = 'Hour'), '($x * 24)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Week'), (SELECT id FROM uoms WHERE name = 'Day'), '($x * 7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Day'), (SELECT id FROM uoms WHERE name = 'Week'), '($x / 7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Month'), (SELECT id FROM uoms WHERE name = 'Year'), '($x / 12)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Year'), (SELECT id FROM uoms WHERE name = 'Month'), '($x * 12)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Day'), (SELECT id FROM uoms WHERE name = 'Year'), '($x / 365)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Year'), (SELECT id FROM uoms WHERE name = 'Day'), '($x * 365)' UNION ALL

-- Mass conversions
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram'), (SELECT id FROM uoms WHERE name = 'Gram'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Gram'), (SELECT id FROM uoms WHERE name = 'Kilogram'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pound'), (SELECT id FROM uoms WHERE name = 'Kilogram'), '($x * 0.453592)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram'), (SELECT id FROM uoms WHERE name = 'Pound'), '($x / 0.453592)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Milligram'), (SELECT id FROM uoms WHERE name = 'Gram'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Ounce'), (SELECT id FROM uoms WHERE name = 'Kilogram'), '($x * 0.0283495)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram'), (SELECT id FROM uoms WHERE name = 'Ounce'), '($x / 0.0283495)' UNION ALL

-- Temperature conversions
SELECT (SELECT id FROM uoms WHERE name = 'Degree Celsius'), (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit'), '($x * 1.8) + 32' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit'), (SELECT id FROM uoms WHERE name = 'Degree Celsius'), '($x - 32) / 1.8' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Degree Celsius'), (SELECT id FROM uoms WHERE name = 'Kelvin'), '$x + 273.15' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kelvin'), (SELECT id FROM uoms WHERE name = 'Degree Celsius'), '$x - 273.15' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit'), (SELECT id FROM uoms WHERE name = 'Kelvin'), '(($x - 32) * 5/9) + 273.15' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kelvin'), (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit'), '(($x - 273.15) * 9/5) + 32' UNION ALL

-- Area conversions
SELECT (SELECT id FROM uoms WHERE name = 'Square meter'), (SELECT id FROM uoms WHERE name = 'Hectare'), '($x / 10000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hectare'), (SELECT id FROM uoms WHERE name = 'Square meter'), '($x * 10000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Acre'), (SELECT id FROM uoms WHERE name = 'Square meter'), '($x * 4046.86)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Square meter'), (SELECT id FROM uoms WHERE name = 'Acre'), '($x / 4046.86)' UNION ALL

-- Volume conversions
SELECT (SELECT id FROM uoms WHERE name = 'Liter'), (SELECT id FROM uoms WHERE name = 'Cubic meter'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter'), (SELECT id FROM uoms WHERE name = 'Liter'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Gallon'), (SELECT id FROM uoms WHERE name = 'Liter'), '($x * 3.78541)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter'), (SELECT id FROM uoms WHERE name = 'Gallon'), '($x / 3.78541)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Milliliter'), (SELECT id FROM uoms WHERE name = 'Liter'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter'), (SELECT id FROM uoms WHERE name = 'Milliliter'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic foot'), (SELECT id FROM uoms WHERE name = 'Cubic meter'), '($x * 0.0283168)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter'), (SELECT id FROM uoms WHERE name = 'Cubic foot'), '($x / 0.0283168)' UNION ALL

-- Force conversions
SELECT (SELECT id FROM uoms WHERE name = 'Newton'), (SELECT id FROM uoms WHERE name = 'Pound-force'), '($x / 4.44822)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pound-force'), (SELECT id FROM uoms WHERE name = 'Newton'), '($x * 4.44822)' UNION ALL

-- Speed conversions
SELECT (SELECT id FROM uoms WHERE name = 'Mile per hour'), (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), '($x * 1.60934)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), (SELECT id FROM uoms WHERE name = 'Mile per hour'), '($x / 1.60934)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter per second'), (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), '($x * 3.6)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), (SELECT id FROM uoms WHERE name = 'Meter per second'), '($x / 3.6)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter per year'), (SELECT id FROM uoms WHERE name = 'Meter per second'), '($x / 31536000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter per second'), (SELECT id FROM uoms WHERE name = 'Meter per year'), '($x * 31536000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Foot per second'), (SELECT id FROM uoms WHERE name = 'Meter per second'), '($x * 0.3048)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter per second'), (SELECT id FROM uoms WHERE name = 'Foot per second'), '($x / 0.3048)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Foot per second'), (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), '($x * 1.09728)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), (SELECT id FROM uoms WHERE name = 'Foot per second'), '($x / 1.09728)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Knot'), (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), '($x * 1.852)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer per hour'), (SELECT id FROM uoms WHERE name = 'Knot'), '($x / 1.852)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Knot'), (SELECT id FROM uoms WHERE name = 'Meter per second'), '($x * 0.514444)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter per second'), (SELECT id FROM uoms WHERE name = 'Knot'), '($x / 0.514444)' UNION ALL

-- Flow Rate conversions
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), (SELECT id FROM uoms WHERE name = 'Liter per minute'), '($x * 60000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), '($x * 3600)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), '($x / 3600)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), (SELECT id FROM uoms WHERE name = 'Liter per minute'), '($x * 1000 / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per minute'), (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), '($x / 60000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per minute'), (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), '($x * 60 / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per second'), (SELECT id FROM uoms WHERE name = 'Liter per minute'), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per minute'), (SELECT id FROM uoms WHERE name = 'Liter per second'), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per second'), (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), '($x * 0.001)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), (SELECT id FROM uoms WHERE name = 'Liter per second'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per second'), (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), '($x * 3.6)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), (SELECT id FROM uoms WHERE name = 'Liter per second'), '($x / 3.6)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'US Gallon per minute'), (SELECT id FROM uoms WHERE name = 'Liter per minute'), '($x * 3.78541)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per minute'), (SELECT id FROM uoms WHERE name = 'US Gallon per minute'), '($x / 3.78541)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'US Gallon per minute'), (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), '($x * 0.2271246)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per hour'), (SELECT id FROM uoms WHERE name = 'US Gallon per minute'), '($x / 0.2271246)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic foot per second'), (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), '($x * 0.0283168)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), (SELECT id FROM uoms WHERE name = 'Cubic foot per second'), '($x / 0.0283168)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic foot per second'), (SELECT id FROM uoms WHERE name = 'Liter per minute'), '($x * 1699.008)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per minute'), (SELECT id FROM uoms WHERE name = 'Cubic foot per second'), '($x / 1699.008)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Megaliter per day'), (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), '($x * 0.01157407)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter per second'), (SELECT id FROM uoms WHERE name = 'Megaliter per day'), '($x * 86.4)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Megaliter per day'), (SELECT id FROM uoms WHERE name = 'Liter per minute'), '($x * 694.4444)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter per minute'), (SELECT id FROM uoms WHERE name = 'Megaliter per day'), '($x / 694.4444)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilotonnes per year'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), '($x * 1000 / 8760)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), (SELECT id FROM uoms WHERE name = 'Kilotonnes per year'), '($x * 8760 / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Megatonnes per year'), (SELECT id FROM uoms WHERE name = 'Kilotonnes per year'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilotonnes per year'), (SELECT id FROM uoms WHERE name = 'Megatonnes per year'), '($x / 1000)' UNION ALL

-- Energy conversions
SELECT (SELECT id FROM uoms WHERE name = 'Kilowatt-hour'), (SELECT id FROM uoms WHERE name = 'Joule'), '($x * 3600000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Calorie'), (SELECT id FROM uoms WHERE name = 'Joule'), '($x * 4184)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Joule'), (SELECT id FROM uoms WHERE name = 'Calorie'), '($x / 4184)' UNION ALL

-- Pressure conversions
SELECT (SELECT id FROM uoms WHERE name = 'Bar'), (SELECT id FROM uoms WHERE name = 'Pascal'), '($x * 100000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pound per square inch'), (SELECT id FROM uoms WHERE name = 'Pascal'), '($x * 6894.76)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pascal'), (SELECT id FROM uoms WHERE name = 'Pound per square inch'), '($x / 6894.76)' UNION ALL

-- Viscosity conversions
SELECT (SELECT id FROM uoms WHERE name = 'Poise'), (SELECT id FROM uoms WHERE name = 'Pascal-second'), '($x / 10)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pascal-second'), (SELECT id FROM uoms WHERE name = 'Poise'), '($x * 10)' UNION ALL

-- Frequency conversions
SELECT (SELECT id FROM uoms WHERE name = 'Revolutions per minute'), (SELECT id FROM uoms WHERE name = 'Hertz'), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hertz'), (SELECT id FROM uoms WHERE name = 'Revolutions per minute'), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilohertz'), (SELECT id FROM uoms WHERE name = 'Hertz'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hertz'), (SELECT id FROM uoms WHERE name = 'Kilohertz'), '($x / 1000)' UNION ALL

-- Density conversions
SELECT (SELECT id FROM uoms WHERE name = 'Gram per cubic centimeter'), (SELECT id FROM uoms WHERE name = 'Kilogram per cubic meter'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per cubic meter'), (SELECT id FROM uoms WHERE name = 'Gram per cubic centimeter'), '($x / 1000)' UNION ALL

-- Power conversions
SELECT (SELECT id FROM uoms WHERE name = 'Horsepower'), (SELECT id FROM uoms WHERE name = 'Watt'), '($x * 745.7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Watt'), (SELECT id FROM uoms WHERE name = 'Horsepower'), '($x / 745.7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Watt'), (SELECT id FROM uoms WHERE name = 'Kilowatt'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilowatt'), (SELECT id FROM uoms WHERE name = 'Watt'), '($x * 1000)' UNION ALL

-- Concentration conversions
SELECT (SELECT id FROM uoms WHERE name = 'Percent' and dimension_id = (SELECT id FROM dimensions WHERE name = 'Concentration')), (SELECT id FROM uoms WHERE name = 'Parts per million'), '($x * 1000000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Parts per million'), (SELECT id FROM uoms WHERE name = 'Percent' and dimension_id = (SELECT id FROM dimensions WHERE name = 'Concentration')), '($x / 1000000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per kilogram'), (SELECT id FROM uoms WHERE name = 'Grams per Tonne'), '($x * 1000000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per kilogram'), (SELECT id FROM uoms WHERE name = 'Kilogram per Tonne'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Grams per Tonne'), (SELECT id FROM uoms WHERE name = 'Kilogram per Megaton'), '($x)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Grams per Tonne'), (SELECT id FROM uoms WHERE name = 'Kilogram per kilogram'), '($x / 1000000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Grams per Tonne'), (SELECT id FROM uoms WHERE name = 'Kilogram per Tonne'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per Tonne'), (SELECT id FROM uoms WHERE name = 'Kilogram per kilogram'), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per Tonne'), (SELECT id FROM uoms WHERE name = 'Grams per Tonne'), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per Megaton'), (SELECT id FROM uoms WHERE name = 'Grams per Tonne'), '($x)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per Megaton'), (SELECT id FROM uoms WHERE name = 'Kilogram per Tonne'), '($x / 1000000)' UNION ALL

-- Cost Frequency conversions
SELECT (SELECT id FROM uoms WHERE name = 'Cost per Hour'), (SELECT id FROM uoms WHERE name = 'Cost per Shift'), '($x * 8)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cost per Shift'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), '($x / 8)'

WHERE NOT EXISTS (SELECT 1 FROM `conversions`);

-- Insert into constants if table is empty
INSERT INTO `constants` (`variable_name`, `display_name`, `value`, `uom_id`, `order_number`)
SELECT 'pi', 'PI', 3.14159265358979323846, NULL, 1 UNION ALL
SELECT 'e', 'Eulers number', 2.71828182845904523536, NULL, 2
WHERE NOT EXISTS (SELECT 1 FROM `constants`);

-- Insert into prompt_groups if table is empty
INSERT INTO `prompt_groups` (`name`, `order_number`)
SELECT 'Equipment', 1 UNION ALL
SELECT 'LG Opt', 2
WHERE NOT EXISTS (SELECT 1 FROM `prompt_groups`);

-- Insert into prompts if table is empty
INSERT INTO `prompts` (`name`, `prompt_group_id`, `text`, `order_number`)
SELECT 'Project Name', NULL, 'What is the projects name?', 1 UNION ALL
SELECT 'Open Pit or Underground', NULL, 'Is the project open pit or underground?', 2 UNION ALL
SELECT 'Underground Mining Method', NULL, 'If the project is underground, what mining method is being utilized?', 3 UNION ALL
SELECT 'Project Stage', NULL, 'What stage is the project at? (Exploration, construction, operation, closure)', 4 UNION ALL
SELECT 'Primary Commodity', NULL, 'What is the primary product or commodity produced at the mine?', 5 UNION ALL
SELECT 'Secondary Commodities', NULL, 'What other products or commodities produced at the mine?', 6 UNION ALL
SELECT 'Company Name', NULL, 'What companies are involved in this project?', 7 UNION ALL
SELECT 'Ownership Structure', NULL, 'What is the ownership structure of the project?', 8 UNION ALL
SELECT 'Location', NULL, 'What country is the project located in?', 9 UNION ALL
SELECT 'History of Mining', NULL, 'What is the history of mining and exploration in the project area?', 10 UNION ALL
SELECT 'Project Claims', NULL, 'What are the details of the mining claims, licenses, and agreements?', 11 UNION ALL
SELECT 'Mining Start Date', NULL, 'What is the expected or actual start date of mining?', 12 UNION ALL
SELECT 'Mining End Date', NULL, 'What is the expected or actual end date of mining?', 13 UNION ALL
SELECT 'Milling End Date', NULL, 'What is the expected or actual end date of milling ore on site?', 14 UNION ALL
SELECT 'Life of mine', NULL, 'What is the expected or actual life of the mine?', 15 UNION ALL
SELECT 'Primary Product Recovery', NULL, 'What is the expected or actual recovery of the mines primary product?', 16 UNION ALL
SELECT 'Secondary Product Recovery', NULL, 'What are the recoveries of the other products or commodities produced at the mine?', 17 UNION ALL
SELECT 'Mineral Inventory', NULL, 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 18 UNION ALL
SELECT 'Processing methods', NULL, 'What processing methods are used and is the deposit open to gravity separation?', 19 UNION ALL
SELECT 'Type of tailings', NULL, 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 20 UNION ALL
SELECT 'Tailings dam type', NULL, 'What is the construction method of the tailings dam? Upstream, downstream, or centerline?', 21 UNION ALL
SELECT 'Tailings plans', NULL, 'Are there any detailed tailings deposition plans available?', 22 UNION ALL
SELECT 'History', NULL, 'What is the mining history of the area in which mining is planned or occurring?', 23 UNION ALL
SELECT 'poly-metallic', NULL, 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 24 UNION ALL
SELECT 'Mining Cost', (SELECT id FROM prompt_groups WHERE name = 'LG Opt'), 'What is the mining cost associated with the pit shell optimization?', 25 UNION ALL
SELECT 'Processing Cost', (SELECT id FROM prompt_groups WHERE name = 'LG Opt'), 'What is the processing cost associated with the pit shell optimization?', 26 UNION ALL
SELECT 'Sustaining Cost', (SELECT id FROM prompt_groups WHERE name = 'LG Opt'), 'What sustaining costs are associated with the LG optimization parameters?', 27 UNION ALL
SELECT 'Commodity Price', (SELECT id FROM prompt_groups WHERE name = 'LG Opt'), 'What is the price of the primary commodity used?', 28 UNION ALL
SELECT 'Truck Models', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What and how many models of haul trucks does the mine utilize?', 29 UNION ALL
SELECT 'Truck Model Costs', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly operating costs of the haul truck models for this mine?', 30 UNION ALL
SELECT 'Truck Model Productivity', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What is the hourly productivity (tonnes per hour) for each model of haul truck utilized in the mine plan?', 31 UNION ALL
SELECT 'Shovel Models', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What and how many models of shovels and excavators does the mine plan utilize?', 32 UNION ALL
SELECT 'Shovel Model Costs', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly operating costs of the shovel models for this mine?', 33 UNION ALL
SELECT 'Shovel Model Productivity', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What is the hourly productivity (tonnes per hour) for each model of shovel utilized in the mine plan?', 34 UNION ALL
SELECT 'Drill Models', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What and how many models of production drills does the mine plan utilize?', 35 UNION ALL
SELECT 'Drill Model Costs', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly operating costs of the drill models for this mine?', 36 UNION ALL
SELECT 'Drill Model Productivity', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly productivities (feet per hour or meters per hour) of the drill models for this mine?', 37
WHERE NOT EXISTS (SELECT 1 FROM `prompts`);

-- Insert into prompt_chains if table is empty
INSERT INTO `prompt_chains` (`prompt_id`, `chained_prompt_id`)
SELECT (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM prompts WHERE name = 'Truck Models') UNION ALL
SELECT (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM prompts WHERE name = 'Truck Models') UNION ALL
SELECT (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM prompts WHERE name = 'Shovel Models') UNION ALL
SELECT (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM prompts WHERE name = 'Shovel Models') UNION ALL
SELECT (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM prompts WHERE name = 'Drill Models') UNION ALL
SELECT (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM prompts WHERE name = 'Drill Models')
WHERE NOT EXISTS (SELECT 1 FROM `prompt_chains`);

-- Insert into parameters if table is empty
INSERT INTO `parameters` (`variable_name`, `display_name`, `short_description`, `data_type_id`, `prompt_id`, `uom_id`, `dimension_id`, `order_number`)
SELECT 'CAT_797F', 'CAT 797F', 'Number of CAT (Caterpillar) 797F haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 1 UNION ALL
SELECT 'CAT_793F', 'CAT 793F', 'Number of CAT (Caterpillar) 793F haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 2 UNION ALL
SELECT 'CAT_785D', 'CAT 785D', 'Number of CAT (Caterpillar) 785D haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 3 UNION ALL
SELECT 'CAT_777G', 'CAT 777G', 'Number of CAT (Caterpillar) 777G haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 4 UNION ALL
SELECT 'CAT_776G', 'CAT 776G', 'Number of CAT (Caterpillar) 776G haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 5 UNION ALL
SELECT 'CAT_789D', 'CAT 789D', 'Number of CAT (Caterpillar) 789D haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 6 UNION ALL
SELECT 'CAT_775G', 'CAT 775G', 'Number of CAT (Caterpillar) 775G haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 7 UNION ALL
SELECT 'KOM_980E', 'KOM 980E', 'Number of KOM (Komatsu) 980E haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 8 UNION ALL
SELECT 'KOM_930E', 'KOM 930E', 'Number of KOM (Komatsu) 930E haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 9 UNION ALL
SELECT 'KOM_HD1500', 'KOM HD1500', 'Number of KOM (Komatsu) HD1500 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 10 UNION ALL
SELECT 'KOM_960E', 'KOM 960E', 'Number of KOM (Komatsu) 960E haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 11 UNION ALL
SELECT 'KOM_980E_5', 'KOM 980E-5', 'Number of KOM (Komatsu) 980E-5 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 12 UNION ALL
SELECT 'KOM_960E_2k', 'KOM 960E-2K', 'Number of KOM (Komatsu) 960E-2K haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 13 UNION ALL
SELECT 'KOM_930E_5', 'KOM 930E-5', 'Number of KOM (Komatsu) 930E-5 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 14 UNION ALL
SELECT 'KOM_830E_5', 'KOM 830E-5', 'Number of KOM (Komatsu) 830E-5 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 15 UNION ALL
SELECT 'KOM_785', 'KOM 785', 'Number of KOM (Komatsu) 785 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 16 UNION ALL
SELECT 'KOM_777', 'KOM 777', 'Number of KOM (Komatsu) 777 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 17 UNION ALL
SELECT 'Liebherr_T284', 'Liebherr T 284', 'Number of Liebherr T 284 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 18 UNION ALL
SELECT 'Liebherr_T264', 'Liebherr T 264', 'Number of Liebherr T 264 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 19 UNION ALL
SELECT 'liebherr_T282C', 'Liebherr T 282 C', 'Number of Liebherr T 282 C haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 20 UNION ALL
SELECT 'liebherr_T236', 'Liebherr T 236', 'Number of Liebherr T 236 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 21 UNION ALL
SELECT 'Hitachi_EH_5000ac', 'Hitachi EH 5000AC', 'Number of Hitachi EH 5000AC haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 22 UNION ALL
SELECT 'Hitachi_EH_3500ac', 'Hitachi EH 3500AC', 'Number of Hitachi EH 3500AC haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 23 UNION ALL
SELECT 'Hitachi_EH_5000ac3', 'Hitachi EH 5000AC3', 'Number of Hitachi EH 5000AC3 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 24 UNION ALL
SELECT 'Hitachi_EH_4000ac3', 'Hitachi EH 4000AC3', 'Number of Hitachi EH 4000AC3 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 25 UNION ALL
SELECT 'Hitachi_EH_3500ac3', 'Hitachi EH 3500AC3', 'Number of Hitachi EH 3500AC3 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 26 UNION ALL
SELECT 'Hitachi_EH_3000ac3', 'Hitachi EH 3000AC3', 'Number of Hitachi EH 3000AC3 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 27 UNION ALL
SELECT 'Volvo_R100E', 'Volvo R100E', 'Number of Volvo R100E haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 28 UNION ALL
SELECT 'Belaz_75710', 'BelAZ 75710', 'Number of BelAZ 75710 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 29 UNION ALL
SELECT 'Belaz_75605', 'BelAZ 75605', 'Number of BelAZ 75605 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 30 UNION ALL
SELECT 'Belaz_75473', 'BelAZ 75473', 'Number of BelAZ 75473 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 31 UNION ALL
SELECT 'Terex_Mt6300ac', 'Terex MT6300AC', 'Number of Terex MT6300AC haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 32 UNION ALL
SELECT 'Terex_Mt5500ac', 'Terex MT5500AC', 'Number of Terex MT5500AC haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 33 UNION ALL
SELECT 'Bucyrus_Mt3700ac', 'Bucyrus MT3700AC', 'Number of Bucyrus MT3700AC haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 34 UNION ALL
SELECT 'Sany_Srt95c', 'SANY SRT95C', 'Number of SANY SRT95C haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 35 UNION ALL
SELECT 'Sany_Srt55d', 'SANY SRT55D', 'Number of SANY SRT55D haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 36 UNION ALL
SELECT 'Xcmg_Xde440', 'XCMG XDE440', 'Number of XCMG XDE440 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 37 UNION ALL
SELECT 'Xcmg_Xde240', 'XCMG XDE240', 'Number of XCMG XDE240 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 38 UNION ALL
SELECT 'Xcmg_Xde120', 'XCMG XDE120', 'Number of XCMG XDE120 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 39 UNION ALL
SELECT 'Tonly_Tle_Series', 'Tonly TLE Series', 'Number of Tonly TLE Series haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 40 UNION ALL
SELECT 'Beml_Bh205e', 'BEML BH205E', 'Number of BEML BH205E haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 41 UNION ALL
SELECT 'Beml_Bh100', 'BEML BH100', 'Number of BEML BH100 haul trucks in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 42 UNION ALL
SELECT 'CAT_6090_FS', 'CAT 6090 FS', 'Number of CAT (Caterpillar) 6090 FS shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 43 UNION ALL
SELECT 'CAT_6060_FS', 'CAT 6060 FS', 'Number of CAT (Caterpillar) 6060 FS shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 44 UNION ALL
SELECT 'CAT_6040_FS', 'CAT 6040 FS', 'Number of CAT (Caterpillar) 6040 FS shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 45 UNION ALL
SELECT 'KOM_PC8000', 'KOM PC8000', 'Number of KOM (Komatsu) PC8000 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 46 UNION ALL
SELECT 'KOM_PC7000', 'KOM PC7000', 'Number of KOM (Komatsu) PC7000 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 47 UNION ALL
SELECT 'KOM_PC5500', 'KOM PC5500', 'Number of KOM (Komatsu) PC5500 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 48 UNION ALL
SELECT 'Liebherr_R_9800', 'Liebherr R 9800', 'Number of Liebherr R 9800 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 49 UNION ALL
SELECT 'Liebherr_R_9600', 'liebherr R 9600', 'Number of liebherr R 9600 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 50 UNION ALL
SELECT 'Liebherr_R_9400', 'liebherr R 9400', 'Number of liebherr R 9400 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 51 UNION ALL
SELECT 'Liebherr_R_9150', 'liebherr R 9150', 'Number of liebherr R 9150 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 52 UNION ALL
SELECT 'Hitachi_EX8000_7', 'Hitachi EX8000-7', 'Number of Hitachi EX8000-7 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 53 UNION ALL
SELECT 'Hitachi_EX5600_7', 'Hitachi EX5600-7', 'Number of Hitachi EX5600-7 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 54 UNION ALL
SELECT 'Hitachi_EX3600_7', 'Hitachi EX3600-7', 'Number of Hitachi EX3600-7 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 55 UNION ALL
SELECT 'Hyundai_HX900L', 'Hyundai HX900L', 'Number of Hyundai HX900L shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 56 UNION ALL
SELECT 'Volvo_EC950E', 'Volvo EC950E', 'Number of Volvo EC950E shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 57 UNION ALL
SELECT 'XCMG_XE7000', 'XCMG XE7000', 'Number of XCMG XE7000 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 58 UNION ALL
SELECT 'Doosan_DX800LC', 'Doosan DX800LC', 'Number of Doosan DX800LC shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 59 UNION ALL
SELECT 'Bucyrus_RH400', 'Bucyrus RH400', 'Number of Bucyrus RH400 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 60 UNION ALL
SELECT 'Bucyrus_RH340', 'Bucyrus RH340', 'Number of Bucyrus RH340 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 61 UNION ALL
SELECT 'OK_RH200', 'O&K RH200', 'Number of O&K RH200 shovels in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 62 UNION ALL
SELECT 'CAT_MD6310', 'CAT MD6310', 'Number of CAT (Caterpillar) MD6310 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 63 UNION ALL
SELECT 'CAT_MD6200', 'CAT MD6200', 'Number of CAT (Caterpillar) MD6200 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 64 UNION ALL
SELECT 'CAT_MD6250', 'CAT MD6250', 'Number of CAT (Caterpillar) MD6250 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 65 UNION ALL
SELECT 'CAT_MD6640', 'CAT MD6640', 'Number of CAT (Caterpillar) MD6640 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 66 UNION ALL
SELECT 'Liebherr_PR776', 'Liebherr PR776', 'Number of Liebherr PR776 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 67 UNION ALL
SELECT 'Epiroc_Pit_Viper_351', 'Epiroc Pit Viper 351', 'Number of Epiroc Pit Viper 351 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 68 UNION ALL
SELECT 'Epiroc_Pit_Viper_316', 'Epiroc Pit Viper 316', 'Number of Epiroc Pit Viper 316 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 69 UNION ALL
SELECT 'Epiroc_DM30_II', 'Epiroc_DM30_II', 'Number of Epiroc_DM30_II drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 70 UNION ALL
SELECT 'Sandvik_DR416i', 'Sandvik DR416i', 'Number of Sandvik DR416i drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 71 UNION ALL
SELECT 'Sandvik_DR412i', 'Sandvik DR412i', 'Number of Sandvik DR412i drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 72 UNION ALL
SELECT 'Sandvik_DI650i', 'Sandvik DI650i', 'Number of Sandvik DI650i drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 73 UNION ALL
SELECT 'KOM_PV_275', 'KOM PV-275', 'Number of KOM (Komatsu) PV-275 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 74 UNION ALL
SELECT 'KOM_PV_310', 'KOM PV-310', 'Number of KOM (Komatsu) PV-310 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 75 UNION ALL
SELECT 'Furukawa_DCR22', 'Furukawa DCR22', 'Number of Furukawa DCR22 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 76 UNION ALL
SELECT 'Furukawa_HCR1800_ED', 'Furukawa HCR1800-ED', 'Number of Furukawa HCR1800-ED drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 77 UNION ALL
SELECT 'XCMG_XSC45_55', 'XCMG XSC45/55', 'Number of XCMG XSC45/55 drills in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 78 UNION ALL
SELECT 'CAT_797F_Cost', 'CAT 797F Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 797F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 79 UNION ALL
SELECT 'CAT_793F_Cost', 'CAT 793F Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 793F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 80 UNION ALL
SELECT 'CAT_785D_Cost', 'CAT 785D Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 785D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 81 UNION ALL
SELECT 'CAT_777G_Cost', 'CAT 777G Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 777G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 82 UNION ALL
SELECT 'CAT_776G_Cost', 'CAT 776G Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 776G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 83 UNION ALL
SELECT 'CAT_789D_Cost', 'CAT 789D Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 789D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 84 UNION ALL
SELECT 'CAT_775G_Cost', 'CAT 775G Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 775G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 85 UNION ALL
SELECT 'KOM_980E_Cost', 'KOM 980E Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 980E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 86 UNION ALL
SELECT 'KOM_930E_Cost', 'KOM 930E Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 930E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 87 UNION ALL
SELECT 'KOM_HD1500_Cost', 'KOM HD1500 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) HD1500 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 88 UNION ALL
SELECT 'KOM_960E_Cost', 'KOM 960E Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 960E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 89 UNION ALL
SELECT 'KOM_980E_5_Cost', 'KOM 980E-5 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 980E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 90 UNION ALL
SELECT 'KOM_960E_2k_Cost', 'KOM 960E-2K Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 960E-2K haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 91 UNION ALL
SELECT 'KOM_930E_5_Cost', 'KOM 930E-5 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 930E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 92 UNION ALL
SELECT 'KOM_830E_5_Cost', 'KOM 830E-5 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 830E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 93 UNION ALL
SELECT 'KOM_7857_Cost', 'KOM 7857 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 7857 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 94 UNION ALL
SELECT 'KOM_777_Cost', 'KOM 777 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) 777 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 95 UNION ALL
SELECT 'Liebherr_T284_Cost', 'Liebherr T 284 Cost', 'Operating cost per hour ($/hr) of a Liebherr T 284 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 96 UNION ALL
SELECT 'Liebherr_T264_Cost', 'Liebherr T 264 Cost', 'Operating cost per hour ($/hr) of a Liebherr T 264 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 97 UNION ALL
SELECT 'liebherr_T282C_Cost', 'Liebherr T 282 C Cost', 'Operating cost per hour ($/hr) of a Liebherr T 282 C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 98 UNION ALL
SELECT 'liebherr_T236_Cost', 'Liebherr T 236 Cost', 'Operating cost per hour ($/hr) of a Liebherr T 236 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 99 UNION ALL
SELECT 'Hitachi_EH_5000ac_Cost', 'Hitachi EH 5000AC Cost', 'Operating cost per hour ($/hr) of a Hitachi EH 5000AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 100 UNION ALL
SELECT 'Hitachi_EH_3500ac_Cost', 'Hitachi EH 3500AC Cost', 'Operating cost per hour ($/hr) of a Hitachi EH 3500AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 101 UNION ALL
SELECT 'Hitachi_EH_5000ac3_Cost', 'Hitachi EH 5000AC3 Cost', 'Operating cost per hour ($/hr) of a Hitachi EH 5000AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 102 UNION ALL
SELECT 'Hitachi_EH_4000ac3_Cost', 'Hitachi EH 4000AC3 Cost', 'Operating cost per hour ($/hr) of a Hitachi EH 4000AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 103 UNION ALL
SELECT 'Hitachi_EH_3500ac3_Cost', 'Hitachi EH 3500AC3 Cost', 'Operating cost per hour ($/hr) of a Hitachi EH 3500AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 104 UNION ALL
SELECT 'Hitachi_EH_3000ac3_Cost', 'Hitachi EH 3000AC3 Cost', 'Operating cost per hour ($/hr) of a Hitachi EH 3000AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 105 UNION ALL
SELECT 'Volvo_R100E_Cost', 'Volvo R100E Cost', 'Operating cost per hour ($/hr) of a Volvo R100E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 106 UNION ALL
SELECT 'Belaz_75710_Cost', 'BelAZ 75710 Cost', 'Operating cost per hour ($/hr) of a BelAZ 75710 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 107 UNION ALL
SELECT 'Belaz_75605_Cost', 'BelAZ 75605 Cost', 'Operating cost per hour ($/hr) of a BelAZ 75605 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 108 UNION ALL
SELECT 'Belaz_75473_Cost', 'BelAZ 75473 Cost', 'Operating cost per hour ($/hr) of a BelAZ 75473 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 109 UNION ALL
SELECT 'Terex_Mt6300ac_Cost', 'Terex MT6300AC Cost', 'Operating cost per hour ($/hr) of a Terex MT6300AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 110 UNION ALL
SELECT 'Terex_Mt5500ac_Cost', 'Terex MT5500AC Cost', 'Operating cost per hour ($/hr) of a Terex MT5500AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 111 UNION ALL
SELECT 'Bucyrus_Mt3700ac_Cost', 'Bucyrus MT3700AC Cost', 'Operating cost per hour ($/hr) of a Bucyrus MT3700AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 112 UNION ALL
SELECT 'Sany_Srt95c_Cost', 'SANY SRT95C Cost', 'Operating cost per hour ($/hr) of a SANY SRT95C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 113 UNION ALL
SELECT 'Sany_Srt55d_Cost', 'SANY SRT55D Cost', 'Operating cost per hour ($/hr) of a SANY SRT55D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 114 UNION ALL
SELECT 'Xcmg_Xde440_Cost', 'XCMG XDE440 Cost', 'Operating cost per hour ($/hr) of a XCMG XDE440 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 115 UNION ALL
SELECT 'Xcmg_Xde240_Cost', 'XCMG XDE240 Cost', 'Operating cost per hour ($/hr) of a XCMG XDE240 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 116 UNION ALL
SELECT 'Xcmg_Xde120_Cost', 'XCMG XDE120 Cost', 'Operating cost per hour ($/hr) of a XCMG XDE120 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 117 UNION ALL
SELECT 'Tonly_Tle_Series_Cost', 'Tonly TLE Series Cost', 'Operating cost per hour ($/hr) of a Tonly TLE Series haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 118 UNION ALL
SELECT 'Beml_Bh205e_Cost', 'BEML BH205E Cost', 'Operating cost per hour ($/hr) of a BEML BH205E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 119 UNION ALL
SELECT 'Beml_Bh100_Cost', 'BEML BH100 Cost', 'Operating cost per hour ($/hr) of a BEML BH100 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 120 UNION ALL
SELECT 'CAT_6090_FS_Cost', 'CAT 6090 FS Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 6090 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 121 UNION ALL
SELECT 'CAT_6060_FS_Cost', 'CAT 6060 FS Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 6060 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 122 UNION ALL
SELECT 'CAT_6040_FS_Cost', 'CAT 6040 FS Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) 6040 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 123 UNION ALL
SELECT 'KOM_PC8000_Cost', 'KOM PC8000 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) PC8000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 124 UNION ALL
SELECT 'KOM_PC7000_Cost', 'KOM PC7000 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) PC7000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 125 UNION ALL
SELECT 'KOM_PC5500_Cost', 'KOM PC5500 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) PC5500 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 126 UNION ALL
SELECT 'Liebherr_R_9800_Cost', 'Liebherr R 9800 Cost', 'Operating cost per hour ($/hr) of a Liebherr R 9800 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 127 UNION ALL
SELECT 'Liebherr_R_9600_Cost', 'liebherr R 9600 Cost', 'Operating cost per hour ($/hr) of a liebherr R 9600 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 128 UNION ALL
SELECT 'Liebherr_R_9400_Cost', 'liebherr R 9400 Cost', 'Operating cost per hour ($/hr) of a liebherr R 9400 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 129 UNION ALL
SELECT 'Liebherr_R_9150_Cost', 'liebherr R 9150 Cost', 'Operating cost per hour ($/hr) of a liebherr R 9150 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 130 UNION ALL
SELECT 'Hitachi_EX8000_7_Cost', 'Hitachi EX8000-7 Cost', 'Operating cost per hour ($/hr) of a Hitachi EX8000-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 131 UNION ALL
SELECT 'Hitachi_EX5600_7_Cost', 'Hitachi EX5600-7 Cost', 'Operating cost per hour ($/hr) of a Hitachi EX5600-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 132 UNION ALL
SELECT 'Hitachi_EX3600_7_Cost', 'Hitachi EX3600-7 Cost', 'Operating cost per hour ($/hr) of a Hitachi EX3600-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 133 UNION ALL
SELECT 'Hyundai_HX900L_Cost', 'Hyundai HX900L Cost', 'Operating cost per hour ($/hr) of a Hyundai HX900L shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 134 UNION ALL
SELECT 'Volvo_EC950E_Cost', 'Volvo EC950E Cost', 'Operating cost per hour ($/hr) of a Volvo EC950E shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 135 UNION ALL
SELECT 'XCMG_XE7000_Cost', 'XCMG XE7000 Cost', 'Operating cost per hour ($/hr) of a XCMG XE7000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 136 UNION ALL
SELECT 'Doosan_DX800LC_Cost', 'Doosan DX800LC Cost', 'Operating cost per hour ($/hr) of a Doosan DX800LC shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 137 UNION ALL
SELECT 'Bucyrus_RH400_Cost', 'Bucyrus RH400 Cost', 'Operating cost per hour ($/hr) of a Bucyrus RH400 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 138 UNION ALL
SELECT 'Bucyrus_RH340_Cost', 'Bucyrus RH340 Cost', 'Operating cost per hour ($/hr) of a Bucyrus RH340 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 139 UNION ALL
SELECT 'OK_RH200_Cost', 'O&K RH200 Cost', 'Operating cost per hour ($/hr) of a O&K RH200 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 140 UNION ALL
SELECT 'CAT_MD6310_Cost', 'CAT MD6310 Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) MD6310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 141 UNION ALL
SELECT 'CAT_MD6200_Cost', 'CAT MD6200 Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) MD6200 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 142 UNION ALL
SELECT 'CAT_MD6250_Cost', 'CAT MD6250 Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) MD6250 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 143 UNION ALL
SELECT 'CAT_MD6640_Cost', 'CAT MD6640 Cost', 'Operating cost per hour ($/hr) of a CAT (Caterpillar) MD6640 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 144 UNION ALL
SELECT 'Liebherr_PR776_Cost', 'Liebherr PR776 Cost', 'Operating cost per hour ($/hr) of a Liebherr PR776 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 145 UNION ALL
SELECT 'Epiroc_Pit_Viper_351_Cost', 'Epiroc Pit Viper 351 Cost', 'Operating cost per hour ($/hr) of a Epiroc Pit Viper 351 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 146 UNION ALL
SELECT 'Epiroc_Pit_Viper_316_Cost', 'Epiroc Pit Viper 316 Cost', 'Operating cost per hour ($/hr) of a Epiroc Pit Viper 316 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 147 UNION ALL
SELECT 'Epiroc_DM30_II_Cost', 'Epiroc_DM30_II Cost', 'Operating cost per hour ($/hr) of a Epiroc_DM30_II drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 148 UNION ALL
SELECT 'Sandvik_DR416i_Cost', 'Sandvik DR416i Cost', 'Operating cost per hour ($/hr) of a Sandvik DR416i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 149 UNION ALL
SELECT 'Sandvik_DR412i_Cost', 'Sandvik DR412i Cost', 'Operating cost per hour ($/hr) of a Sandvik DR412i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 150 UNION ALL
SELECT 'Sandvik_DI650i_Cost', 'Sandvik DI650i Cost', 'Operating cost per hour ($/hr) of a Sandvik DI650i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 151 UNION ALL
SELECT 'KOM PV_275_Cost', 'KOM PV-275 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) PV-275 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 152 UNION ALL
SELECT 'KOM_PV_310_Cost', 'KOM PV-310 Cost', 'Operating cost per hour ($/hr) of a KOM (Komatsu) PV-310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 153 UNION ALL
SELECT 'Furukawa_DCR22_Cost', 'Furukawa DCR22 Cost', 'Operating cost per hour ($/hr) of a Furukawa DCR22 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 154 UNION ALL
SELECT 'Furukawa_HCR1800_ED_Cost', 'Furukawa HCR1800-ED Cost', 'Operating cost per hour ($/hr) of a Furukawa HCR1800-ED drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 155 UNION ALL
SELECT 'XCMG_XSC45_55_Cost', 'XCMG XSC45/55 Cost', 'Operating cost per hour ($/hr) of a XCMG XSC45/55 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uoms WHERE name = 'Cost per Hour'), NULL, 156 UNION ALL
SELECT 'CAT_797F_Productivity', 'CAT 797F Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 797F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 157 UNION ALL
SELECT 'CAT_793F_Productivity', 'CAT 793F Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 793F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 158 UNION ALL
SELECT 'CAT_785D_Productivity', 'CAT 785D Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 785D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 159 UNION ALL
SELECT 'CAT_777G_Productivity', 'CAT 777G Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 777G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 160 UNION ALL
SELECT 'CAT_776G_Productivity', 'CAT 776G Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 776G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 161 UNION ALL
SELECT 'CAT_789D_Productivity', 'CAT 789D Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 789D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 162 UNION ALL
SELECT 'CAT_775G_Productivity', 'CAT 775G Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 775G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 163 UNION ALL
SELECT 'KOM_980E_Productivity', 'KOM 980E Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 980E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 164 UNION ALL
SELECT 'KOM_930E_Productivity', 'KOM 930E Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 930E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 165 UNION ALL
SELECT 'KOM_HD1500_Productivity', 'KOM HD1500 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) HD1500 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 166 UNION ALL
SELECT 'KOM_960E_Productivity', 'KOM 960E Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 960E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 167 UNION ALL
SELECT 'KOM_980E_5_Productivity', 'KOM 980E-5 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 980E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 168 UNION ALL
SELECT 'KOM_960E_2k_Productivity', 'KOM 960E-2K Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 960E-2K haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 169 UNION ALL
SELECT 'KOM_930E_5_Productivity', 'KOM 930E-5 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 930E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 170 UNION ALL
SELECT 'KOM_830E_5_Productivity', 'KOM 830E-5 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 830E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 171 UNION ALL
SELECT 'KOM_7857_Productivity', 'KOM 7857 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 7857 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 172 UNION ALL
SELECT 'KOM_777_Productivity', 'KOM 777 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) 777 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 173 UNION ALL
SELECT 'Liebherr_T284_Productivity', 'Liebherr T 284 Productivity', 'Stated productivity (material moved per time) of a Liebherr T 284 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 174 UNION ALL
SELECT 'Liebherr_T264_Productivity', 'Liebherr T 264 Productivity', 'Stated productivity (material moved per time) of a Liebherr T 264 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 175 UNION ALL
SELECT 'liebherr_T282C_Productivity', 'Liebherr T 282 C Productivity', 'Stated productivity (material moved per time) of a Liebherr T 282 C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 176 UNION ALL
SELECT 'liebherr_T236_Productivity', 'Liebherr T 236 Productivity', 'Stated productivity (material moved per time) of a Liebherr T 236 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 177 UNION ALL
SELECT 'Hitachi_EH_5000ac_Productivity', 'Hitachi EH 5000AC Productivity', 'Stated productivity (material moved per time) of a Hitachi EH 5000AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 178 UNION ALL
SELECT 'Hitachi_EH_3500ac_Productivity', 'Hitachi EH 3500AC Productivity', 'Stated productivity (material moved per time) of a Hitachi EH 3500AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 179 UNION ALL
SELECT 'Hitachi_EH_5000ac3_Productivity', 'Hitachi EH 5000AC3 Productivity', 'Stated productivity (material moved per time) of a Hitachi EH 5000AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 180 UNION ALL
SELECT 'Hitachi_EH_4000ac3_Productivity', 'Hitachi EH 4000AC3 Productivity', 'Stated productivity (material moved per time) of a Hitachi EH 4000AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 181 UNION ALL
SELECT 'Hitachi_EH_3500ac3_Productivity', 'Hitachi EH 3500AC3 Productivity', 'Stated productivity (material moved per time) of a Hitachi EH 3500AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 182 UNION ALL
SELECT 'Hitachi_EH_3000ac3_Productivity', 'Hitachi EH 3000AC3 Productivity', 'Stated productivity (material moved per time) of a Hitachi EH 3000AC3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 183 UNION ALL
SELECT 'Volvo_R100E_Productivity', 'Volvo R100E Productivity', 'Stated productivity (material moved per time) of a Volvo R100E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 184 UNION ALL
SELECT 'Belaz_75710_Productivity', 'BelAZ 75710 Productivity', 'Stated productivity (material moved per time) of a BelAZ 75710 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 185 UNION ALL
SELECT 'Belaz_75605_Productivity', 'BelAZ 75605 Productivity', 'Stated productivity (material moved per time) of a BelAZ 75605 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 186 UNION ALL
SELECT 'Belaz_75473_Productivity', 'BelAZ 75473 Productivity', 'Stated productivity (material moved per time) of a BelAZ 75473 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 187 UNION ALL
SELECT 'Terex_Mt6300ac_Productivity', 'Terex MT6300AC Productivity', 'Stated productivity (material moved per time) of a Terex MT6300AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 188 UNION ALL
SELECT 'Terex_Mt5500ac_Productivity', 'Terex MT5500AC Productivity', 'Stated productivity (material moved per time) of a Terex MT5500AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 189 UNION ALL
SELECT 'Bucyrus_Mt3700ac_Productivity', 'Bucyrus MT3700AC Productivity', 'Stated productivity (material moved per time) of a Bucyrus MT3700AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 190 UNION ALL
SELECT 'Sany_Srt95c_Productivity', 'SANY SRT95C Productivity', 'Stated productivity (material moved per time) of a SANY SRT95C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 191 UNION ALL
SELECT 'Sany_Srt55d_Productivity', 'SANY SRT55D Productivity', 'Stated productivity (material moved per time) of a SANY SRT55D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 192 UNION ALL
SELECT 'Xcmg_Xde440_Productivity', 'XCMG XDE440 Productivity', 'Stated productivity (material moved per time) of a XCMG XDE440 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 193 UNION ALL
SELECT 'Xcmg_Xde240_Productivity', 'XCMG XDE240 Productivity', 'Stated productivity (material moved per time) of a XCMG XDE240 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 194 UNION ALL
SELECT 'Xcmg_Xde120_Productivity', 'XCMG XDE120 Productivity', 'Stated productivity (material moved per time) of a XCMG XDE120 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 195 UNION ALL
SELECT 'Tonly_Tle_Series_Productivity', 'Tonly TLE Series Productivity', 'Stated productivity (material moved per time) of a Tonly TLE Series haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 196 UNION ALL
SELECT 'Beml_Bh205e_Productivity', 'BEML BH205E Productivity', 'Stated productivity (material moved per time) of a BEML BH205E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 197 UNION ALL
SELECT 'Beml_Bh100_Productivity', 'BEML BH100 Productivity', 'Stated productivity (material moved per time) of a BEML BH100 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 198 UNION ALL
SELECT 'CAT_6090_FS_Productivity', 'CAT 6090 FS Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 6090 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 199 UNION ALL
SELECT 'CAT_6060_FS_Productivity', 'CAT 6060 FS Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 6060 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 200 UNION ALL
SELECT 'CAT_6040_FS_Productivity', 'CAT 6040 FS Productivity', 'Stated productivity (material moved per time) of a CAT (Caterpillar) 6040 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 201 UNION ALL
SELECT 'KOM_PC8000_Productivity', 'KOM PC8000 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) PC8000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 202 UNION ALL
SELECT 'KOM_PC7000_Productivity', 'KOM PC7000 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) PC7000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 203 UNION ALL
SELECT 'KOM_PC5500_Productivity', 'KOM PC5500 Productivity', 'Stated productivity (material moved per time) of a KOM (Komatsu) PC5500 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 204 UNION ALL
SELECT 'Liebherr_R_9800_Productivity', 'Liebherr R 9800 Productivity', 'Stated productivity (material moved per time) of a Liebherr R 9800 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 205 UNION ALL
SELECT 'Liebherr_R_9600_Productivity', 'liebherr R 9600 Productivity', 'Stated productivity (material moved per time) of a liebherr R 9600 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 206 UNION ALL
SELECT 'Liebherr_R_9400_Productivity', 'liebherr R 9400 Productivity', 'Stated productivity (material moved per time) of a liebherr R 9400 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 207 UNION ALL
SELECT 'Liebherr_R_9150_Productivity', 'liebherr R 9150 Productivity', 'Stated productivity (material moved per time) of a liebherr R 9150 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 208 UNION ALL
SELECT 'Hitachi_EX8000_7_Productivity', 'Hitachi EX8000-7 Productivity', 'Stated productivity (material moved per time) of a Hitachi EX8000-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 209 UNION ALL
SELECT 'Hitachi_EX5600_7_Productivity', 'Hitachi EX5600-7 Productivity', 'Stated productivity (material moved per time) of a Hitachi EX5600-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 210 UNION ALL
SELECT 'Hitachi_EX3600_7_Productivity', 'Hitachi EX3600-7 Productivity', 'Stated productivity (material moved per time) of a Hitachi EX3600-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 211 UNION ALL
SELECT 'Hyundai_HX900L_Productivity', 'Hyundai HX900L Productivity', 'Stated productivity (material moved per time) of a Hyundai HX900L shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 212 UNION ALL
SELECT 'Volvo_EC950E_Productivity', 'Volvo EC950E Productivity', 'Stated productivity (material moved per time) of a Volvo EC950E shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 213 UNION ALL
SELECT 'XCMG_XE7000_Productivity', 'XCMG XE7000 Productivity', 'Stated productivity (material moved per time) of a XCMG XE7000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 214 UNION ALL
SELECT 'Doosan_DX800LC_Productivity', 'Doosan DX800LC Productivity', 'Stated productivity (material moved per time) of a Doosan DX800LC shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 215 UNION ALL
SELECT 'Bucyrus_RH400_Productivity', 'Bucyrus RH400 Productivity', 'Stated productivity (material moved per time) of a Bucyrus RH400 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 216 UNION ALL
SELECT 'Bucyrus_RH340_Productivity', 'Bucyrus RH340 Productivity', 'Stated productivity (material moved per time) of a Bucyrus RH340 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 217 UNION ALL
SELECT 'OK_RH200_Productivity', 'O&K RH200 Productivity', 'Stated productivity (material moved per time) of a O&K RH200 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), (SELECT id FROM uoms WHERE name = 'Tonnes per hour'), NULL, 218 UNION ALL
SELECT 'CAT_MD6310_Productivity', 'CAT MD6310 Productivity', 'Stated productivity (distance drilled per time) of a CAT (Caterpillar) MD6310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 219 UNION ALL
SELECT 'CAT_MD6200_Productivity', 'CAT MD6200 Productivity', 'Stated productivity (distance drilled per time) of a CAT (Caterpillar) MD6200 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 220 UNION ALL
SELECT 'CAT_MD6250_Productivity', 'CAT MD6250 Productivity', 'Stated productivity (distance drilled per time) of a CAT (Caterpillar) MD6250 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 221 UNION ALL
SELECT 'CAT_MD6640_Productivity', 'CAT MD6640 Productivity', 'Stated productivity (distance drilled per time) of a CAT (Caterpillar) MD6640 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 222 UNION ALL
SELECT 'Liebherr_PR776_Productivity', 'Liebherr PR776 Productivity', 'Stated productivity (distance drilled per time) of a Liebherr PR776 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 223 UNION ALL
SELECT 'Epiroc_Pit_Viper_351_Productivity', 'Epiroc Pit Viper 351 Productivity', 'Stated productivity (distance drilled per time) of a Epiroc Pit Viper 351 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 224 UNION ALL
SELECT 'Epiroc_Pit_Viper_316_Productivity', 'Epiroc Pit Viper 316 Productivity', 'Stated productivity (distance drilled per time) of a Epiroc Pit Viper 316 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 225 UNION ALL
SELECT 'Epiroc_DM30_II_Productivity', 'Epiroc_DM30_II Productivity', 'Stated productivity (distance drilled per time) of a Epiroc_DM30_II drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 226 UNION ALL
SELECT 'Sandvik_DR416i_Productivity', 'Sandvik DR416i Productivity', 'Stated productivity (distance drilled per time) of a Sandvik DR416i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 227 UNION ALL
SELECT 'Sandvik_DR412i_Productivity', 'Sandvik DR412i Productivity', 'Stated productivity (distance drilled per time) of a Sandvik DR412i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 228 UNION ALL
SELECT 'Sandvik_DI650i_Productivity', 'Sandvik DI650i Productivity', 'Stated productivity (distance drilled per time) of a Sandvik DI650i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 229 UNION ALL
SELECT 'KOM PV_275_Productivity', 'KOM PV-275 Productivity', 'Stated productivity (distance drilled per time) of a KOM (Komatsu) PV-275 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 230 UNION ALL
SELECT 'KOM_PV_310_Productivity', 'KOM PV-310 Productivity', 'Stated productivity (distance drilled per time) of a KOM (Komatsu) PV-310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 231 UNION ALL
SELECT 'Furukawa_DCR22_Productivity', 'Furukawa DCR22 Productivity', 'Stated productivity (distance drilled per time) of a Furukawa DCR22 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 232 UNION ALL
SELECT 'Furukawa_HCR1800_ED_Productivity', 'Furukawa HCR1800-ED Productivity', 'Stated productivity (distance drilled per time) of a Furukawa HCR1800-ED drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 233 UNION ALL
SELECT 'XCMG_XSC45_55_Productivity', 'XCMG XSC45/55 Productivity', 'Stated productivity (distance drilled per time) of a XCMG XSC45/55 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), (SELECT id FROM uoms WHERE name = 'Meter per year'), NULL, 234 UNION ALL
SELECT 'mining_start_date', 'Mining Start Date', 'The actual or expected start date of mining', (SELECT id FROM data_types WHERE name = 'Date'), (SELECT id FROM prompts WHERE name = 'Mining Start Date'), NULL, NULL, 235 UNION ALL
SELECT 'mining_end_date', 'Mining End Date', 'The actual or expected end date of mining', (SELECT id FROM data_types WHERE name = 'Date'), (SELECT id FROM prompts WHERE name = 'Mining End Date'), NULL, NULL, 236 UNION ALL
SELECT 'country', 'Country', 'The name of the country that the mine is located in', (SELECT id FROM data_types WHERE name = 'String'), (SELECT id FROM prompts WHERE name = 'Location'), NULL, NULL, 237 UNION ALL
SELECT 'isPolyMetallic', 'Polymetallic', "Is the mine's deposit polymetallic?", (SELECT id FROM data_types WHERE name = 'Boolean'), (SELECT id FROM prompts WHERE name = 'poly-metallic'), NULL, NULL, 238

WHERE NOT EXISTS (SELECT 1 FROM `parameters`);

-- Insert into roles if table is empty
INSERT INTO `roles` (`id`, `name`)
SELECT 1, 'ADMIN' UNION ALL
SELECT 2, 'STANDARD'
WHERE NOT EXISTS (SELECT 1 FROM `roles`);

-- Insert into users if table is empty
INSERT INTO `users` (`first_name`, `last_name`, `user_name`, `password_hash`, `role_id`)
SELECT 'Luka', 'Samac', 'luka', '$2a$10$kNvIGG8ebAY.S7Iq83rSMusts24oP1H2sZF0qFjcs3BNnhnomCBKK', 1 UNION ALL
SELECT 'Justin', 'Ballaro', 'justin', '$2a$10$gRowYdwxj2gfKiLgDMY7aeA0mi7SgtplkYC3EjvqvZabBFybkafMS', 1 UNION ALL
SELECT 'Max', 'Hajdecki', 'max', '$2a$10$k7tYIhVYaEr7PeDNKALJOep.g4EVQPR7z3OHqGwlGi4mlmG6a8oMm', 1
WHERE NOT EXISTS (SELECT 1 FROM `users`);

-- Insert into steps if table is empty
INSERT INTO `steps` (`name`, `icon_name`, `order_number`)
SELECT 'Report Dissection', 'content_cut', 1 UNION ALL
SELECT 'Embedding Generation', 'access_time', 2 UNION ALL
SELECT 'Answers Extraction', 'attach_money', 3 UNION ALL
SELECT 'Expression Evaluation', 'numbers', 4
WHERE NOT EXISTS (SELECT 1 FROM `steps`);

-- Insert into task_statuses if table is empty
INSERT INTO `task_statuses` (`name`, `description`)
SELECT 'Queued', '' UNION ALL
SELECT 'Executing', '' UNION ALL
SELECT 'Completed', '' UNION ALL
SELECT 'Cancelled', '' UNION ALL
SELECT 'Critical Failure', '' UNION ALL
SELECT 'General Failure', ''
WHERE NOT EXISTS (SELECT 1 FROM `task_statuses`);