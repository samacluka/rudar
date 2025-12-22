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

-- Insert into prompt_groups if table is empty
INSERT INTO `prompt_groups` (`name`, `order_number`)
SELECT 'Equipment', 1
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
SELECT 'History', NULL, 'What is the mining history of the area in which mining is planned or occurring?', 22 UNION ALL
SELECT 'poly-metallic', NULL, 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 23 UNION ALL
SELECT 'Tailings plans', NULL, 'Are there any detailed tailings deposition plans available?', 24 UNION ALL
SELECT 'LG Opt: Mining Cost', NULL, 'What is the mining cost associated with the pit shell optimization?', 25 UNION ALL
SELECT 'LG Opt: Processing Cost', NULL, 'What is the processing cost associated with the pit shell optimization?', 26 UNION ALL
SELECT 'LG Opt: Sustaining Cost', NULL, 'What sustaining costs are associated with the LG optimization parameters?', 27 UNION ALL
SELECT 'LG Opt: Commodity Price', NULL, 'What is the price of the primary commodity used?', 28 UNION ALL
SELECT 'Truck Models', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What models of haul trucks does the mine utilize?', 29 UNION ALL
SELECT 'Truck Model Productivity', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What is the hourly productivity (tonnes per hour) for each model of haul truck utilized in the mine plan?', 30 UNION ALL
SELECT 'Truck Model Costs', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly operating costs of the haul truck models for this mine?', 31 UNION ALL
SELECT 'Shovel Models', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What models of shovels and excavators does the mine plan utilize?', 32 UNION ALL
SELECT 'Shovel Model Productivity', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What is the hourly productivity (tonnes per hour) for each model of shovel utilized in the mine plan?', 33 UNION ALL
SELECT 'Shovel Model Costs', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly operating costs of the shovel models for this mine?', 34 UNION ALL
SELECT 'Drill Models', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What models of production drills does the mine plan utilize?', 35 UNION ALL
SELECT 'Drill Model Productivity', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly productivities (feet per hour, or meters per hour) of the drill models for this mine?', 36 UNION ALL
SELECT 'Drill Model Costs', (SELECT id FROM prompt_groups WHERE name = 'Equipment'), 'What are the hourly operating costs of the drill models for this mine?', 37 UNION ALL
WHERE NOT EXISTS (SELECT 1 FROM `prompts`);

-- Insert into parameters if table is empty
INSERT INTO `parameters` (`variable_name`, `display_name`, `short_description`, `data_type_id`, `prompt_id`, `uom_id`, `dimension_id`, `order_number`)
SELECT 'cat797f', 'CAT 797F', 'How many CAT 797 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 1 UNION ALL
SELECT 'cAT793f', 'CAT 793 F', 'How many CAT 793 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 2 UNION ALL
SELECT 'cAT785D', 'CAT 785D', 'How many CAT 785 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 3 UNION ALL
SELECT 'KOM980E', 'KOM 980E', 'How many KOM 980 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 4 UNION ALL
SELECT 'KOM930E', 'KOM 930E', 'How many KOM 930E haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 5 UNION ALL
SELECT 'KOMHD1500', 'KOM HD1500', 'How many KOM HD1500 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 6 UNION ALL
SELECT 'LiebherrT284', 'Liebherr T 284', 'How many Liebherr T 284 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 7 UNION ALL
SELECT 'LiebherrT264', 'Liebherr T 264', 'How many Liebherr T 264 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 8 UNION ALL
SELECT 'HitachiEH5000AC', 'Hitachi EH 5000AC', 'How many Hitachi EH 5000AC haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 9 UNION ALL
SELECT 'HitachiEH3500AC', 'Hitachi EH 3500AC', 'How many Hitachi EH 3500AC haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 10 UNION ALL
SELECT 'VolvoR100E', 'Volvo R100E', 'How many Volvo R100E haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 11 UNION ALL
SELECT 'cAT777G', 'CAT 777G', 'How many CAT 777G haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 12 UNION ALL
SELECT 'cat776g', 'CAT 776G', 'How many CAT 776G haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 13 UNION ALL
SELECT 'kom960e', 'KOM 960E', 'How many KOM 960E haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 14 UNION ALL
SELECT 'caterpillar797f', 'caterpillar797f', 'How many 797F haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 15 UNION ALL
SELECT 'caterpillar793F', 'caterpillar793F', 'How many 793F haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 16 UNION ALL
SELECT 'caterpillar789D', 'caterpillar789D', 'How many 789D haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 17 UNION ALL
SELECT 'caterpillar785D', 'caterpillar785D', 'How many 785D haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 18 UNION ALL
SELECT 'caterpillar777G', 'caterpillar777G', 'How many 777G haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 19 UNION ALL
SELECT 'caterpillar776G', 'caterpillar776G', 'How many 776G haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 20 UNION ALL
SELECT 'caterpillar775G', 'caterpillar775G', 'How many 775G haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 21 UNION ALL
SELECT 'kom980e5', 'kom980E-5', 'How many 980E-5 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 22 UNION ALL
SELECT 'kom960e2k', 'kom960E-2K', 'How many 960E-2K haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 23 UNION ALL
SELECT 'kom930e5', 'kom930e5', 'How many 930E-5 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 24 UNION ALL
SELECT 'kom830e5', 'kom830e5', 'How many 830E-5 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 25 UNION ALL
SELECT 'kom7857', 'kom7857', 'How many 785-7 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 26 UNION ALL
SELECT 'hitachieh5000ac3', 'hitachieh5000ac3', 'How many EH5000AC-3 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 27 UNION ALL
SELECT 'hitachieh4000ac3', 'hitachieh4000ac3', 'How many EH4000AC-3 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 28 UNION ALL
SELECT 'hitachieh3500ac3', 'hitachieh3500ac3', 'How many EH3500AC-3 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 29 UNION ALL
SELECT 'hitachieh3000ac3', 'hitachieh3000ac3', 'How many EH3000AC-3 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 30 UNION ALL
SELECT 'liebherrT282C', 'Liebherr T 282 C', 'How many Liebherr T 282 C haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 31 UNION ALL
SELECT 'liebherrT236', 'Liebherr T 236', 'How many Liebherr T 236 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 32 UNION ALL
SELECT 'belaz75710', 'BelAZ 75710', 'How many BelAZ 75710 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 33 UNION ALL
SELECT 'belaz75605', 'belaz75605', 'How many BelAZ 75605 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 34 UNION ALL
SELECT 'belaz75473', 'BelAZ 75473', 'How many BelAZ 75473 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 35 UNION ALL
SELECT 'terexMt6300ac', 'Terex MT6300AC', 'How many Terex MT6300AC haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 36 UNION ALL
SELECT 'terexMt5500ac', 'Terex MT5500AC', 'How many Terex MT5500AC haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 37 UNION ALL
SELECT 'bucyrusMt3700ac', 'Bucyrus MT3700AC', 'How many Bucyrus MT3700AC haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 38 UNION ALL
SELECT 'sanySrt95c', 'SANY SRT95C', 'How many SANY SRT95C haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 39 UNION ALL
SELECT 'sanySrt55d', 'SANY SRT55D', 'How many SANY SRT55D haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 40 UNION ALL
SELECT 'xcmgXde440', 'XCMG XDE440', 'How many XCMG XDE440 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 41 UNION ALL
SELECT 'xcmgXde240', 'XCMG XDE240', 'How many XCMG XDE240 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 42 UNION ALL
SELECT 'xcmgXde120', 'XCMG XDE120', 'How many XCMG XDE120 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 43 UNION ALL
SELECT 'tonlyTleSeries', 'Tonly TLE Series', 'How many Tonly TLE Series haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 44 UNION ALL
SELECT 'bemlBh205e', 'BEML BH205E', 'How many BEML BH205E haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 45 UNION ALL
SELECT 'bemlBh100', 'BEML BH100', 'How many BEML BH100 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 46 UNION ALL
SELECT 'kom777', 'kom777', 'How many 777 haul trucks are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Models'), NULL, NULL, 47 UNION ALL

SELECT 'cat797fCost', 'CAT 797F Cost', 'What is the operating cost per hour ($/hr) of a CAT 797 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 48 UNION ALL
SELECT 'cAT793fCost', 'CAT 793F Cost', 'What is the operating cost per hour ($/hr) of a CAT 793 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 49 UNION ALL
SELECT 'cAT785DCost', 'CAT 785D Cost', 'What is the operating cost per hour ($/hr) of a CAT 785 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 50 UNION ALL
SELECT 'KOM980ECost', 'KOM 980E Cost', 'What is the operating cost per hour ($/hr) of a KOM 980 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 51 UNION ALL
SELECT 'KOM930ECost', 'KOM 930E Cost', 'What is the operating cost per hour ($/hr) of a KOM 930E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 52 UNION ALL
SELECT 'KOMHD1500Cost', 'KOM HD1500 Cost', 'What is the operating cost per hour ($/hr) of a KOM HD1500 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 53 UNION ALL
SELECT 'LiebherrT284Cost', 'Liebherr T 284 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr T 284 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 54 UNION ALL
SELECT 'LiebherrT264Cost', 'Liebherr T 264 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr T 264 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 55 UNION ALL
SELECT 'HitachiEH5000ACCost', 'Hitachi EH 5000AC Cost', 'What is the operating cost per hour ($/hr) of a Hitachi EH 5000AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 56 UNION ALL
SELECT 'HitachiEH3500ACCost', 'Hitachi EH 3500AC Cost', 'What is the operating cost per hour ($/hr) of a Hitachi EH 3500AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 57 UNION ALL
SELECT 'VolvoR100ECost', 'Volvo R100E Cost', 'What is the operating cost per hour ($/hr) of a Volvo R100E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 58 UNION ALL
SELECT 'kom960eCost', 'KOM 960E Cost', 'What is the operating cost per hour ($/hr) of a KOM 960E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 59 UNION ALL
SELECT 'caterpillar797fCost', 'caterpillar797fCost', 'What is the operating cost per hour ($/hr) of a CAT 797F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 60 UNION ALL
SELECT 'caterpillar793fCost', 'caterpillar793fCost', 'What is the operating cost per hour ($/hr) of a CAT 793F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 61 UNION ALL
SELECT 'caterpillar789dCost', 'caterpillar789dCost', 'What is the operating cost per hour ($/hr) of a CAT 789D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 62 UNION ALL
SELECT 'caterpillar785Dcost', 'caterpillar785Dcost', 'What is the operating cost per hour ($/hr) of a CAT 785D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 63 UNION ALL
SELECT 'caterpillar777Gcost', 'caterpillar777Gcost', 'What is the operating cost per hour ($/hr) of a CAT 777G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 64 UNION ALL
SELECT 'caterpillar776gCost', 'caterpillar776gCost', 'What is the operating cost per hour ($/hr) of a CAT 776G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 65 UNION ALL
SELECT 'caterpillar775gCost', 'caterpillar775gCost', 'What is the operating cost per hour ($/hr) of a CAT 775G haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 66 UNION ALL
SELECT 'kom980e5Cost', 'kom980E-5 Cost', 'What is the operating cost per hour ($/hr) of a KOM 980E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 67 UNION ALL
SELECT 'kom960e2kCost', 'kom960E-2K Cost', 'What is the operating cost per hour ($/hr) of a KOM 960E-2K haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 68 UNION ALL
SELECT 'kom930e5Cost', 'kom930e5Cost', 'What is the operating cost per hour ($/hr) of a KOM 930E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 69 UNION ALL
SELECT 'kom830e5Cost', 'kom830e5Cost', 'What is the operating cost per hour ($/hr) of a KOM 830E-5 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 70 UNION ALL
SELECT 'kom7857Cost', 'kom7857Cost', 'What is the operating cost per hour ($/hr) of a KOM 785-7 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 71 UNION ALL
SELECT 'kom777Cost', 'kom777Cost', 'What is the operating cost per hour ($/hr) of a KOM 777 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 72 UNION ALL
SELECT 'hitachieh5000ac3Cost', 'hitachieh5000ac3Cost', 'What is the operating cost per hour ($/hr) of a HIT EH5000AC-3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 73 UNION ALL
SELECT 'hitachieh4000ac3Cost', 'hitachieh4000ac3Cost', 'What is the operating cost per hour ($/hr) of a HIT EH4000AC-3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 74 UNION ALL
SELECT 'hitachieh3500ac3Cost', 'hitachieh3500ac3Cost', 'What is the operating cost per hour ($/hr) of a HIT EH3500AC-3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 75 UNION ALL
SELECT 'hitachieh3000ac3Cost', 'hitachieh3000ac3Cost', 'What is the operating cost per hour ($/hr) of a HIT EH3000AC-3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 76 UNION ALL
SELECT 'liebherrT282CCost', 'Liebherr T 282 C Cost', 'What is the operating cost per hour ($/hr) of a Liebherr T 282 C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 77 UNION ALL
SELECT 'liebherrT236Cost', 'Liebherr T 236 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr T 236 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 78 UNION ALL
SELECT 'belaz75710Cost', 'BelAZ 75710 Cost', 'What is the operating cost per hour ($/hr) of a BelAZ 75710 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 79 UNION ALL
SELECT 'belaz75605Cost', 'BelAZ 75605 Cost', 'What is the operating cost per hour ($/hr) of a BelAZ 75605 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 80 UNION ALL
SELECT 'belaz75473Cost', 'BelAZ 75473 Cost', 'What is the operating cost per hour ($/hr) of a BelAZ 75473 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 81 UNION ALL
SELECT 'terexMt6300acCost', 'Terex MT6300AC Cost', 'What is the operating cost per hour ($/hr) of a Terex MT6300AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 82 UNION ALL
SELECT 'terexMt5500acCost', 'Terex MT5500AC Cost', 'What is the operating cost per hour ($/hr) of a Terex MT5500AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 83 UNION ALL
SELECT 'bucyrusMt3700acCost', 'Bucyrus MT3700AC Cost', 'What is the operating cost per hour ($/hr) of a Bucyrus MT3700AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 84 UNION ALL
SELECT 'sanySrt95cCost', 'SANY SRT95C Cost', 'What is the operating cost per hour ($/hr) of a SANY SRT95C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 85 UNION ALL
SELECT 'sanySrt55dCost', 'SANY SRT55D Cost', 'What is the operating cost per hour ($/hr) of a SANY SRT55D haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 86 UNION ALL
SELECT 'xcmgXde440Cost', 'XCMG XDE440 Cost', 'What is the operating cost per hour ($/hr) of a XCMG XDE440 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 87 UNION ALL
SELECT 'xcmgXde240Cost', 'XCMG XDE240 Cost', 'What is the operating cost per hour ($/hr) of a XCMG XDE240 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 88 UNION ALL
SELECT 'xcmgXde120Cost', 'XCMG XDE120 Cost', 'What is the operating cost per hour ($/hr) of a XCMG XDE120 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 89 UNION ALL
SELECT 'tonlyTleSeriesCost', 'Tonly TLE Series Cost', 'What is the operating cost per hour ($/hr) of a Tonly TLE Series haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 90 UNION ALL
SELECT 'bemlBh205ecost', 'BEML BH205E Cost', 'What is the operating cost per hour ($/hr) of a BEML BH205E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 91 UNION ALL
SELECT 'bemlBh100Cost', 'BEML BH100 Cost', 'What is the operating cost per hour ($/hr) of a BEML BH100 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 92 UNION ALL

SELECT 'caterpillar797fProductivity', 'Caterpillar 797F Productivity', 'What is the stated productivity (tonnes per hour) of a Caterpillar 797F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 93 UNION ALL
SELECT 'caterpillar793fProductivity', 'Caterpillar 793F Productivity', 'What is the stated productivity (tonnes per hour) of a Caterpillar 793F haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 94 UNION ALL
SELECT 'komatsu980eProductivity', 'Komatsu 980E Productivity', 'What is the stated productivity (tonnes per hour) of a Komatsu 980E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 95 UNION ALL
SELECT 'komatsu960eProductivity', 'Komatsu 960E Productivity', 'What is the stated productivity (tonnes per hour) of a Komatsu 960E haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 96 UNION ALL
SELECT 'liebherrT284Productivity', 'Liebherr T 284 Productivity', 'What is the stated productivity (tonnes per hour) of a Liebherr T 284 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 97 UNION ALL
SELECT 'liebherrT282cProductivity', 'Liebherr T 282C Productivity', 'What is the stated productivity (tonnes per hour) of a Liebherr T 282C haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 98 UNION ALL
SELECT 'terexMt6300acProductivity', 'Terex MT6300AC Productivity', 'What is the stated productivity (tonnes per hour) of a Terex MT6300AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 99 UNION ALL
SELECT 'terexMt4400acProductivity', 'Terex MT4400AC Productivity', 'What is the stated productivity (tonnes per hour) of a Terex MT4400AC haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 100 UNION ALL
SELECT 'hitachiEh5000ac3Productivity', 'Hitachi EH5000AC-3 Productivity', 'What is the stated productivity (tonnes per hour) of a Hitachi EH5000AC-3 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 101 UNION ALL
SELECT 'belaz75710Productivity', 'BelAZ 75710 Productivity', 'What is the stated productivity (tonnes per hour) of a BelAZ 75710 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 102 UNION ALL
SELECT 'belaz75601Productivity', 'BelAZ 75601 Productivity', 'What is the stated productivity (tonnes per hour) of a BelAZ 75601 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 103 UNION ALL
SELECT 'xcmgXde440Productivity', 'XCMG XDE440 Productivity', 'What is the stated productivity (tonnes per hour) of a XCMG XDE440 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 104 UNION ALL
SELECT 'xcmgXde240Productivity', 'XCMG XDE240 Productivity', 'What is the stated productivity (tonnes per hour) of a XCMG XDE240 haul truck?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Truck Model Productivity'), NULL, NULL, 105 UNION ALL

SELECT 'caterpillar6090Fs', 'Caterpillar 6090 FS', 'How many Caterpillar 6090 FS shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 106 UNION ALL
SELECT 'caterpillar6060Fs', 'Caterpillar 6060 FS', 'How many Caterpillar 6060 FS shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 107 UNION ALL
SELECT 'caterpillar6040Fs', 'Caterpillar 6040 FS', 'How many Caterpillar 6040 FS shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 108 UNION ALL
SELECT 'komatsuPc8000', 'Komatsu PC8000', 'How many Komatsu PC8000 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 109 UNION ALL
SELECT 'komatsuPc7000', 'Komatsu PC7000', 'How many Komatsu PC7000 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 110 UNION ALL
SELECT 'komatsuPc5500', 'Komatsu PC5500', 'How many Komatsu PC5500 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 111 UNION ALL
SELECT 'liebherrR9800', 'Liebherr R 9800', 'How many Liebherr R 9800 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 112 UNION ALL
SELECT 'liebherrR9600', 'liebherrR9600', 'How many Liebherr R 9600 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 113 UNION ALL
SELECT 'liebherrR9400', 'Liebherr R 9400', 'How many Liebherr R 9400 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 114 UNION ALL
SELECT 'hitachiEx80007', 'Hitachi EX8000-7', 'How many Hitachi EX8000-7 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 115 UNION ALL
SELECT 'hitachiEx56007', 'Hitachi EX5600-7', 'How many Hitachi EX5600-7 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 116 UNION ALL
SELECT 'bucyrusRh400', 'Bucyrus RH400', 'How many Bucyrus RH400 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 117 UNION ALL
SELECT 'bucyrusRh340', 'Bucyrus RH340', 'How many Bucyrus RH340 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 118 UNION ALL
SELECT 'okRh200', 'O&K RH200', 'How many O&K RH200 shovels are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Models'), NULL, NULL, 119 UNION ALL

SELECT 'caterpillar6090FsCost', 'Caterpillar 6090 FS Cost', 'What is the operating cost per hour ($/hr) of a Caterpillar 6090 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 120 UNION ALL
SELECT 'caterpillar6060FsCost', 'Caterpillar 6060 FS Cost', 'What is the operating cost per hour ($/hr) of a Caterpillar 6060 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 121 UNION ALL
SELECT 'caterpillar6040FsCost', 'Caterpillar 6040 FS Cost', 'What is the operating cost per hour ($/hr) of a Caterpillar 6040 FS shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 122 UNION ALL
SELECT 'komatsuPc8000Cost', 'Komatsu PC8000 Cost', 'What is the operating cost per hour ($/hr) of a Komatsu PC8000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 123 UNION ALL
SELECT 'komatsuPc7000Cost', 'Komatsu PC7000 Cost', 'What is the operating cost per hour ($/hr) of a Komatsu PC7000 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 124 UNION ALL
SELECT 'komatsuPc5500Cost', 'Komatsu PC5500 Cost', 'What is the operating cost per hour ($/hr) of a Komatsu PC5500 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 125 UNION ALL
SELECT 'liebherrR9800Cost', 'Liebherr R 9800 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr R 9800 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 126 UNION ALL
SELECT 'liebherrR9600Cost', 'Liebherr R 9600 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr R 9600 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 127 UNION ALL
SELECT 'liebherrR9400Cost', 'Liebherr R 9400 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr R 9400 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 128 UNION ALL
SELECT 'hitachiEx80007Cost', 'Hitachi EX8000-7 Cost', 'What is the operating cost per hour ($/hr) of a Hitachi EX8000-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 129 UNION ALL
SELECT 'hitachiEx56007Cost', 'Hitachi EX5600-7 Cost', 'What is the operating cost per hour ($/hr) of a Hitachi EX5600-7 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 130 UNION ALL
SELECT 'bucyrusRh400Cost', 'Bucyrus RH400 Cost', 'What is the operating cost per hour ($/hr) of a Bucyrus RH400 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 131 UNION ALL
SELECT 'bucyrusRh340Cost', 'Bucyrus RH340 Cost', 'What is the operating cost per hour ($/hr) of a Bucyrus RH340 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 132 UNION ALL
SELECT 'okRh200Cost', 'O&K RH200 Cost', 'What is the operating cost per hour ($/hr) of an O&K RH200 shovel?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 133 UNION ALL

SELECT 'caterpillar6090FsProductivity', 'Caterpillar 6090 FS Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Caterpillar 6090 FS?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 134 UNION ALL
SELECT 'caterpillar6060Productivity', 'Caterpillar 6060 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Caterpillar 6060?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 135 UNION ALL
SELECT 'caterpillar6040Productivity', 'Caterpillar 6040 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Caterpillar 6040?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 136 UNION ALL
SELECT 'komatsuPc8000Productivity', 'Komatsu PC8000 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Komatsu PC8000?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 137 UNION ALL
SELECT 'komatsuPc7000Productivity', 'Komatsu PC7000 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Komatsu PC7000?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 138 UNION ALL
SELECT 'komatsuPc5500Productivity', 'Komatsu PC5500 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Komatsu PC5500?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 139 UNION ALL
SELECT 'bucyrusRh400Productivity', 'Bucyrus RH400 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Bucyrus RH400?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 140 UNION ALL
SELECT 'bucyrusRh340Productivity', 'Bucyrus RH340 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Bucyrus RH340?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 141 UNION ALL
SELECT 'liebherrR9800Productivity', 'Liebherr R9800 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Liebherr R9800?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 142 UNION ALL
SELECT 'liebherrR996Productivity', 'Liebherr R996 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Liebherr R996?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 143 UNION ALL
SELECT 'liebherrR9150Productivity', 'Liebherr R9150 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Liebherr R9150?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 144 UNION ALL
SELECT 'hitachiEx8000Productivity', 'Hitachi EX8000 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Hitachi EX8000?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 145 UNION ALL
SELECT 'hitachiEx5600Productivity', 'Hitachi EX5600 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Hitachi EX5600?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 146 UNION ALL
SELECT 'hitachiEx3600Productivity', 'Hitachi EX3600 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Hitachi EX3600?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 147 UNION ALL
SELECT 'hyundaiHx900lProductivity', 'Hyundai HX900L Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Hyundai HX900L?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 148 UNION ALL
SELECT 'volvoEc950eProductivity', 'Volvo EC950E Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Volvo EC950E?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 149 UNION ALL
SELECT 'xcmgXe7000Productivity', 'XCMG XE7000 Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a XCMG XE7000?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 150 UNION ALL
SELECT 'doosanDx800lcProductivity', 'Doosan DX800LC Productivity', 'What is the stated productivity (tonnes per hour or cubic meters per hour) of a Doosan DX800LC?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Shovel Model Productivity'), NULL, NULL, 151 UNION ALL

SELECT 'sandvikDr416i', 'Sandvik DR416i', 'How many Sandvik DR416i drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 152 UNION ALL
SELECT 'sandvikDr412i', 'Sandvik DR412i', 'How many Sandvik DR412i drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 153 UNION ALL
SELECT 'epirocPitViper351', 'Epiroc Pit Viper 351', 'How many Epiroc Pit Viper 351 drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 154 UNION ALL
SELECT 'epirocPitViper316', 'Epiroc Pit Viper 316', 'How many Epiroc Pit Viper 316 drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 155 UNION ALL
SELECT 'caterpillarMd6640', 'Caterpillar MD6640', 'How many Caterpillar MD6640 drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 156 UNION ALL
SELECT 'caterpillarMd6310', 'Caterpillar MD6310', 'How many Caterpillar MD6310 drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 157 UNION ALL
SELECT 'liebherrPr776', 'Liebherr PR776', 'How many Liebherr PR776 drills are in the mine plan?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Models'), NULL, NULL, 158 UNION ALL

SELECT 'sandvikDr416iCost', 'Sandvik DR416i Cost', 'What is the operating cost per hour ($/hr) of a Sandvik DR416i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 159 UNION ALL
SELECT 'sandvikDr412iCost', 'Sandvik DR412i Cost', 'What is the operating cost per hour ($/hr) of a Sandvik DR412i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 160 UNION ALL
SELECT 'epirocPitViper351Cost', 'Epiroc Pit Viper 351 Cost', 'What is the operating cost per hour ($/hr) of an Epiroc Pit Viper 351 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 161 UNION ALL
SELECT 'epirocPitViper316Cost', 'Epiroc Pit Viper 316 Cost', 'What is the operating cost per hour ($/hr) of an Epiroc Pit Viper 316 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 162 UNION ALL
SELECT 'caterpillarMd6640Cost', 'Caterpillar MD6640 Cost', 'What is the operating cost per hour ($/hr) of a Caterpillar MD6640 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 163 UNION ALL
SELECT 'caterpillarMd6310Cost', 'Caterpillar MD6310 Cost', 'What is the operating cost per hour ($/hr) of a Caterpillar MD6310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 164 UNION ALL
SELECT 'liebherrPr776Cost', 'Liebherr PR776 Cost', 'What is the operating cost per hour ($/hr) of a Liebherr PR776 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Costs'), (SELECT id FROM uom WHERE name = 'Cost Per Hour'), NULL, 165

SELECT 'caterpillarMd6310Productivity', 'Caterpillar MD6310 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Caterpillar MD6310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 166 UNION ALL
SELECT 'caterpillarMd6200Productivity', 'Caterpillar MD6200 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Caterpillar MD6200 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 167 UNION ALL
SELECT 'caterpillarMd6250Productivity', 'Caterpillar MD6250 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Caterpillar MD6250 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 168 UNION ALL
SELECT 'epirocPitViper351Productivity', 'Epiroc Pit Viper 351 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of an Epiroc Pit Viper 351 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 169 UNION ALL
SELECT 'epirocPitViper271Productivity', 'Epiroc Pit Viper 271 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of an Epiroc Pit Viper 271 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 170 UNION ALL
SELECT 'epirocDm30IiProductivity', 'Epiroc DM30 II Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of an Epiroc DM30 II drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 171 UNION ALL
SELECT 'sandvikDr416iProductivity', 'Sandvik DR416i Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Sandvik DR416i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 172 UNION ALL
SELECT 'sandvikDr412iProductivity', 'Sandvik DR412i Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Sandvik DR412i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 173 UNION ALL
SELECT 'sandvikDi650iProductivity', 'Sandvik DI650i Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Sandvik DI650i drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 174 UNION ALL
SELECT 'komatsuPv275Productivity', 'Komatsu PV-275 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Komatsu PV-275 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 175 UNION ALL
SELECT 'komatsuPv310Productivity', 'Komatsu PV-310 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Komatsu PV-310 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 176 UNION ALL
SELECT 'furukawaDcr22Productivity', 'Furukawa DCR22 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Furukawa DCR22 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 177 UNION ALL
SELECT 'furukawaHcr1800edProductivity', 'Furukawa HCR1800-ED Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a Furukawa HCR1800-ED drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 178 UNION ALL
SELECT 'xcmgXsc4555Productivity', 'XCMG XSC45/55 Productivity', 'What is the stated productivity (meters drilled per hour or meters drilled per shift) of a XCMG XSC45/55 drill?', (SELECT id FROM data_types WHERE name = 'Number'), (SELECT id FROM prompts WHERE name = 'Drill Model Productivity'), NULL, NULL, 179 UNION ALL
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