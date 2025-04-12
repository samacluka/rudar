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
SELECT 'Volumetric Flow Rate' UNION ALL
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
SELECT 'Mass Ratio' UNION ALL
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
SELECT 'Cubic meter per second', 'm³/s', (SELECT id FROM dimensions WHERE name = 'Volumetric Flow Rate') UNION ALL
SELECT 'Liter per minute', 'L/min', (SELECT id FROM dimensions WHERE name = 'Volumetric Flow Rate') UNION ALL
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
SELECT 'Molar', 'M', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Millimolar', 'mM', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Parts per million', 'ppm', (SELECT id FROM dimensions WHERE name = 'Concentration') UNION ALL
SELECT 'Percent', '%', (SELECT id FROM dimensions WHERE name = 'Mass Ratio') UNION ALL
SELECT 'Parts per million', 'ppm', (SELECT id FROM dimensions WHERE name = 'Mass Ratio') UNION ALL
SELECT 'Kilogram per kilogram', 'kg/kg', (SELECT id FROM dimensions WHERE name = 'Mass Ratio') UNION ALL
SELECT 'Grams Per Tonne', 'g/t', (SELECT id FROM dimensions WHERE name = 'Mass Ratio') UNION ALL
SELECT 'Cost Per Hour', 'cost/h', (SELECT id FROM dimensions WHERE name = 'Cost Frequency') UNION ALL
SELECT 'Cost Per Shift', 'cost/shift', (SELECT id FROM dimensions WHERE name = 'Cost Frequency')
WHERE NOT EXISTS (SELECT 1 FROM `uoms`);

-- Insert into conversions if table is empty
INSERT INTO `conversions` (`from_uom_id`, `to_uom_id`, `expression`)

-- Dimensionless conversions
SELECT (SELECT id FROM uoms WHERE name = 'Each' AND dimension_id = 1), (SELECT id FROM uoms WHERE name = 'Dozen' AND dimension_id = 1), '($x / 12)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Dozen' AND dimension_id = 1), (SELECT id FROM uoms WHERE name = 'Each' AND dimension_id = 1), '($x * 12)'

-- Length conversions
SELECT (SELECT id FROM uoms WHERE name = 'Millimeter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Yard' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x * 0.9144)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Yard' AND dimension_id = 2), '($x / 0.9144)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Centimeter' AND dimension_id = 2), '($x * 100)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Centimeter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x / 100)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Kilometer' AND dimension_id = 2), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Inch' AND dimension_id = 2), '($x / 0.0254)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Inch' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x * 0.0254)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Foot' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x * 0.3048)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Foot' AND dimension_id = 2), '($x / 0.3048)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Mile' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), '($x * 1609.34)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter' AND dimension_id = 2), (SELECT id FROM uoms WHERE name = 'Mile' AND dimension_id = 2), '($x / 1609.34)' UNION ALL

-- Time conversions
SELECT (SELECT id FROM uoms WHERE name = 'Second' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Minute' AND dimension_id = 3), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Minute' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Second' AND dimension_id = 3), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hour' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Minute' AND dimension_id = 3), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Minute' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Hour' AND dimension_id = 3), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hour' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Day' AND dimension_id = 3), '($x / 24)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Day' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Hour' AND dimension_id = 3), '($x * 24)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Week' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Day' AND dimension_id = 3), '($x * 7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Day' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Week' AND dimension_id = 3), '($x / 7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Month' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Year' AND dimension_id = 3), '($x / 12)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Year' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Month' AND dimension_id = 3), '($x * 12)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Day' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Year' AND dimension_id = 3), '($x / 365)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Year' AND dimension_id = 3), (SELECT id FROM uoms WHERE name = 'Day' AND dimension_id = 3), '($x * 365)' UNION ALL

-- Mass conversions
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Gram' AND dimension_id = 4), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Gram' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Kilogram' AND dimension_id = 4), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pound' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Kilogram' AND dimension_id = 4), '($x * 0.453592)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Pound' AND dimension_id = 4), '($x / 0.453592)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Milligram' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Gram' AND dimension_id = 4), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Ounce' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Kilogram' AND dimension_id = 4), '($x * 0.0283495)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram' AND dimension_id = 4), (SELECT id FROM uoms WHERE name = 'Ounce' AND dimension_id = 4), '($x / 0.0283495)' UNION ALL

-- Temperature conversions
SELECT (SELECT id FROM uoms WHERE name = 'Degree Celsius' AND dimension_id = 5), (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit' AND dimension_id = 5), '($x * 1.8) + 32' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit' AND dimension_id = 5), (SELECT id FROM uoms WHERE name = 'Degree Celsius' AND dimension_id = 5), '($x - 32) / 1.8' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Degree Celsius' AND dimension_id = 5), (SELECT id FROM uoms WHERE name = 'Kelvin' AND dimension_id = 5), '$x + 273.15' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kelvin' AND dimension_id = 5), (SELECT id FROM uoms WHERE name = 'Degree Celsius' AND dimension_id = 5), '$x - 273.15' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit' AND dimension_id = 5), (SELECT id FROM uoms WHERE name = 'Kelvin' AND dimension_id = 5), '(($x - 32) * 5/9) + 273.15' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kelvin' AND dimension_id = 5), (SELECT id FROM uoms WHERE name = 'Degree Fahrenheit' AND dimension_id = 5), '(($x - 273.15) * 9/5) + 32' UNION ALL

-- Area conversions
SELECT (SELECT id FROM uoms WHERE name = 'Square meter' AND dimension_id = 6), (SELECT id FROM uoms WHERE name = 'Hectare' AND dimension_id = 6), '($x / 10000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hectare' AND dimension_id = 6), (SELECT id FROM uoms WHERE name = 'Square meter' AND dimension_id = 6), '($x * 10000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Acre' AND dimension_id = 6), (SELECT id FROM uoms WHERE name = 'Square meter' AND dimension_id = 6), '($x * 4046.86)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Square meter' AND dimension_id = 6), (SELECT id FROM uoms WHERE name = 'Acre' AND dimension_id = 6), '($x / 4046.86)' UNION ALL

-- Volume conversions
SELECT (SELECT id FROM uoms WHERE name = 'Liter' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Cubic meter' AND dimension_id = 7), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Liter' AND dimension_id = 7), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Gallon' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Liter' AND dimension_id = 7), '($x * 3.78541)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Gallon' AND dimension_id = 7), '($x / 3.78541)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Milliliter' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Liter' AND dimension_id = 7), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Liter' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Milliliter' AND dimension_id = 7), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic foot' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Cubic meter' AND dimension_id = 7), '($x * 0.0283168)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cubic meter' AND dimension_id = 7), (SELECT id FROM uoms WHERE name = 'Cubic foot' AND dimension_id = 7), '($x / 0.0283168)' UNION ALL

-- Force conversions
SELECT (SELECT id FROM uoms WHERE name = 'Newton' AND dimension_id = 12), (SELECT id FROM uoms WHERE name = 'Pound-force' AND dimension_id = 12), '($x / 4.44822)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pound-force' AND dimension_id = 12), (SELECT id FROM uoms WHERE name = 'Newton' AND dimension_id = 12), '($x * 4.44822)' UNION ALL

-- Speed conversions
SELECT (SELECT id FROM uoms WHERE name = 'Mile per hour' AND dimension_id = 9), (SELECT id FROM uoms WHERE name = 'Kilometer per hour' AND dimension_id = 9), '($x * 1.60934)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer per hour' AND dimension_id = 9), (SELECT id FROM uoms WHERE name = 'Mile per hour' AND dimension_id = 9), '($x / 1.60934)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Meter per second' AND dimension_id = 9), (SELECT id FROM uoms WHERE name = 'Kilometer per hour' AND dimension_id = 9), '($x * 3.6)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilometer per hour' AND dimension_id = 9), (SELECT id FROM uoms WHERE name = 'Meter per second' AND dimension_id = 9), '($x / 3.6)' UNION ALL

-- Energy conversions
SELECT (SELECT id FROM uoms WHERE name = 'Kilowatt-hour' AND dimension_id = 13), (SELECT id FROM uoms WHERE name = 'Joule' AND dimension_id = 13), '($x * 3600000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Calorie' AND dimension_id = 13), (SELECT id FROM uoms WHERE name = 'Joule' AND dimension_id = 13), '($x * 4184)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Joule' AND dimension_id = 13), (SELECT id FROM uoms WHERE name = 'Calorie' AND dimension_id = 13), '($x / 4184)' UNION ALL

-- Pressure conversions
SELECT (SELECT id FROM uoms WHERE name = 'Bar' AND dimension_id = 17), (SELECT id FROM uoms WHERE name = 'Pascal' AND dimension_id = 17), '($x * 100000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pound per square inch' AND dimension_id = 17), (SELECT id FROM uoms WHERE name = 'Pascal' AND dimension_id = 17), '($x * 6894.76)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pascal' AND dimension_id = 17), (SELECT id FROM uoms WHERE name = 'Pound per square inch' AND dimension_id = 17), '($x / 6894.76)' UNION ALL

-- Viscosity conversions
SELECT (SELECT id FROM uoms WHERE name = 'Poise' AND dimension_id = 19), (SELECT id FROM uoms WHERE name = 'Pascal-second' AND dimension_id = 19), '($x / 10)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Pascal-second' AND dimension_id = 19), (SELECT id FROM uoms WHERE name = 'Poise' AND dimension_id = 19), '($x * 10)' UNION ALL

-- Frequency conversions
SELECT (SELECT id FROM uoms WHERE name = 'Revolutions per minute' AND dimension_id = 8), (SELECT id FROM uoms WHERE name = 'Hertz' AND dimension_id = 8), '($x / 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hertz' AND dimension_id = 8), (SELECT id FROM uoms WHERE name = 'Revolutions per minute' AND dimension_id = 8), '($x * 60)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilohertz' AND dimension_id = 8), (SELECT id FROM uoms WHERE name = 'Hertz' AND dimension_id = 8), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Hertz' AND dimension_id = 8), (SELECT id FROM uoms WHERE name = 'Kilohertz' AND dimension_id = 8), '($x / 1000)' UNION ALL

-- Density conversions
SELECT (SELECT id FROM uoms WHERE name = 'Gram per cubic centimeter' AND dimension_id = 16), (SELECT id FROM uoms WHERE name = 'Kilogram per cubic meter' AND dimension_id = 16), '($x * 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilogram per cubic meter' AND dimension_id = 16), (SELECT id FROM uoms WHERE name = 'Gram per cubic centimeter' AND dimension_id = 16), '($x / 1000)' UNION ALL

-- Power conversions
SELECT (SELECT id FROM uoms WHERE name = 'Horsepower' AND dimension_id = 14), (SELECT id FROM uoms WHERE name = 'Watt' AND dimension_id = 14), '($x * 745.7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Watt' AND dimension_id = 14), (SELECT id FROM uoms WHERE name = 'Horsepower' AND dimension_id = 14), '($x / 745.7)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Watt' AND dimension_id = 14), (SELECT id FROM uoms WHERE name = 'Kilowatt' AND dimension_id = 14), '($x / 1000)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Kilowatt' AND dimension_id = 14), (SELECT id FROM uoms WHERE name = 'Watt' AND dimension_id = 14), '($x * 1000)' UNION ALL

-- Cost Frequency conversions
SELECT (SELECT id FROM uoms WHERE name = 'Cost Per Hour' AND dimension_id = 23), (SELECT id FROM uoms WHERE name = 'Cost Per Shift' AND dimension_id = 23), '($x * 8)' UNION ALL
SELECT (SELECT id FROM uoms WHERE name = 'Cost Per Shift' AND dimension_id = 23), (SELECT id FROM uoms WHERE name = 'Cost Per Hour' AND dimension_id = 23), '($x / 8)'

WHERE NOT EXISTS (SELECT 1 FROM `conversions`);

-- Insert into constants if table is empty
INSERT INTO `constants` (`variable_name`, `display_name`, `value`, `uom_id`, `order_number`)
SELECT 'pi', 'PI', 3.14159265358979323846, NULL, 1 UNION ALL
SELECT 'e', 'Eulers number', 2.71828182845904523536, NULL, 2
WHERE NOT EXISTS (SELECT 1 FROM `constants`);

-- Insert into prompts if table is empty
INSERT INTO `prompts` (`name`, `search_prompt`, `llm_prompt`, `order_number`)
SELECT 'Measured and Inidicated', 'What are the ore tonnes and ounces that are measured and indicated?', 'What are the ore tonnes and ounces that are measured and indicated?', 6 UNION ALL
SELECT 'Start date', 'What is the expected or actual start date of mining?', 'What is the expected or actual start date of mining?', 1 UNION ALL
SELECT 'Life of mine', 'What is the expected or actual life of the mine?', 'What is the expected or actual life of the mine?', 2 UNION ALL
SELECT 'Mineral Inventory', 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 4 UNION ALL
SELECT 'Processing methods', 'What processing methods are used and is the deposit open to gravity separation?', 'What processing methods are used and is the deposit open to gravity separation?', 5 UNION ALL
SELECT 'Gold Recovery', 'What is the expected or actual recovery of gold?', 'What is the expected or actual recovery of gold?', 3 UNION ALL
SELECT 'Type of tailings', 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 7 UNION ALL
SELECT 'Tailings dam type', 'What is the construction method of the tailings dam? Upstream, downstream, or centerline?', 'What is the construction method of the tailings dam? Upstream, downstream, or centerline?', 8 UNION ALL
SELECT 'History', 'What is the mining history of the area in which mining is planned or occurring?', 'What is the mining history of the area in which mining is planned or occurring?', 9 UNION ALL
SELECT 'poly-metallic', 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 10 UNION ALL
SELECT 'Tailings plans', 'Are there any detailed tailings deposition plans available?', 'Are there any detailed tailings deposition plans available?', 11
WHERE NOT EXISTS (SELECT 1 FROM `prompts`);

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
SELECT 'Similarities Comparison', 'compare_arrows', 3 UNION ALL
SELECT 'Answers Extraction', 'attach_money', 4 UNION ALL
SELECT 'Expression Evaluation', 'numbers', 5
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