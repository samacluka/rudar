ALTER TABLE `uoms`
	DROP COLUMN `pint_name`,
	DROP COLUMN `pint_symbol`,
	DROP COLUMN `from_pint`;

ALTER TABLE `dimensions`
	DROP COLUMN `pint_name`,
	DROP COLUMN `from_pint`;

ALTER TABLE `similarities`
	ADD UNIQUE INDEX `unique_similarities_report_id_block_id_prompt_id` (`report_id`, `block_id`, `prompt_id`);

ALTER TABLE `conversions`
	ADD UNIQUE INDEX `unique_conversions_from_uom_id_to_uom_id` (`from_uom_id`, `to_uom_id`);

ALTER TABLE `similarities`
	DROP INDEX `Column 6`,
	ADD INDEX `report_id` (`report_id`) USING BTREE;

SET FOREIGN_KEY_CHECKS = 0;

DELETE FROM `dimensions` WHERE 1=1;
DELETE FROM `uoms` WHERE 1=1;

ALTER TABLE `dimensions` AUTO_INCREMENT = 1;
ALTER TABLE `uoms` AUTO_INCREMENT = 1;

INSERT INTO `dimensions` (`id`, `name`)
SELECT 1, 'Dimensionless' UNION ALL
SELECT 2, 'Length' UNION ALL
SELECT 3, 'Time' UNION ALL
SELECT 4, 'Mass' UNION ALL
SELECT 5, 'Temperature' UNION ALL
SELECT 6, 'Area' UNION ALL
SELECT 7, 'Volume' UNION ALL
SELECT 8, 'Frequency' UNION ALL
SELECT 9, 'Speed' UNION ALL
SELECT 10, 'Volumetric Flow Rate' UNION ALL
SELECT 11, 'Acceleration' UNION ALL
SELECT 12, 'Force' UNION ALL
SELECT 13, 'Energy' UNION ALL
SELECT 14, 'Power' UNION ALL
SELECT 15, 'Momentum' UNION ALL
SELECT 16, 'Density' UNION ALL
SELECT 17, 'Pressure' UNION ALL
SELECT 18, 'Torque' UNION ALL
SELECT 19, 'Viscosity' UNION ALL
SELECT 20, 'Fluidity' UNION ALL
SELECT 21, 'Concentration' UNION ALL
SELECT 22, 'Mass Ratio' UNION ALL
SELECT 23, 'Cost Frequency'
WHERE NOT EXISTS (SELECT 1 FROM `dimensions`);

-- Insert into uoms if table is empty
INSERT INTO `uoms` (`name`, `symbol`, `dimension_id`)
SELECT 'Each', 'ea', 1 UNION ALL
SELECT 'Dozen', 'doz', 1 UNION ALL
SELECT 'Percent', '%', 1 UNION ALL
SELECT 'Meter', 'm', 2 UNION ALL
SELECT 'Centimeter', 'cm', 2 UNION ALL
SELECT 'Kilometer', 'km', 2 UNION ALL
SELECT 'Inch', 'in', 2 UNION ALL
SELECT 'Foot', 'ft', 2 UNION ALL
SELECT 'Mile', 'mi', 2 UNION ALL
SELECT 'Millimeter', 'mm', 2 UNION ALL
SELECT 'Yard', 'yd', 2 UNION ALL
SELECT 'Millisecond', 'ms', 3 UNION ALL
SELECT 'Second', 's', 3 UNION ALL
SELECT 'Minute', 'min', 3 UNION ALL
SELECT 'Hour', 'hr', 3 UNION ALL
SELECT 'Day', 'day', 3 UNION ALL
SELECT 'Week', 'week', 3 UNION ALL
SELECT 'Month', 'month', 3 UNION ALL
SELECT 'Year', 'year', 3 UNION ALL
SELECT 'Milligram', 'mg', 4 UNION ALL
SELECT 'Gram', 'g', 4 UNION ALL
SELECT 'Kilogram', 'kg', 4 UNION ALL
SELECT 'Tonne', 't', 4 UNION ALL
SELECT 'Ounce', 'oz', 4 UNION ALL
SELECT 'Pound', 'lb', 4 UNION ALL
SELECT 'Degree Celsius', '°C', 5 UNION ALL
SELECT 'Degree Fahrenheit', '°F', 5 UNION ALL
SELECT 'Kelvin', 'K', 5 UNION ALL
SELECT 'Square meter', 'm²', 6 UNION ALL
SELECT 'Square kilometer', 'km²', 6 UNION ALL
SELECT 'Square foot', 'sq ft', 6 UNION ALL
SELECT 'Hectare', 'ha', 6 UNION ALL
SELECT 'Acre', 'acre', 6 UNION ALL
SELECT 'Cubic meter', 'm³', 7 UNION ALL
SELECT 'Liter', 'L', 7 UNION ALL
SELECT 'Milliliter', 'mL', 7 UNION ALL
SELECT 'Gallon', 'gal', 7 UNION ALL
SELECT 'Cubic foot', 'cu ft', 7 UNION ALL
SELECT 'Hertz', 'Hz', 8 UNION ALL
SELECT 'Kilohertz', 'kHz', 8 UNION ALL
SELECT 'Revolutions per minute', 'rpm', 8 UNION ALL
SELECT 'Meter per second', 'm/s', 9 UNION ALL
SELECT 'Kilometer per hour', 'km/h', 9 UNION ALL
SELECT 'Mile per hour', 'mph', 9 UNION ALL
SELECT 'Cubic meter per second', 'm³/s', 10 UNION ALL
SELECT 'Liter per minute', 'L/min', 10 UNION ALL
SELECT 'Meter per second squared', 'm/s²', 11 UNION ALL
SELECT 'Gal', 'Gal', 11 UNION ALL
SELECT 'Newton', 'N', 12 UNION ALL
SELECT 'Pound-force', 'lbf', 12 UNION ALL
SELECT 'Joule', 'J', 13 UNION ALL
SELECT 'Kilowatt-hour', 'kWh', 13 UNION ALL
SELECT 'Calorie', 'cal', 13 UNION ALL
SELECT 'Watt', 'W', 14 UNION ALL
SELECT 'Kilowatt', 'kW', 14 UNION ALL
SELECT 'Horsepower', 'hp', 14 UNION ALL
SELECT 'Kilogram meter per second', 'kg·m/s', 15 UNION ALL
SELECT 'Kilogram per cubic meter', 'kg/m³', 16 UNION ALL
SELECT 'Gram per cubic centimeter', 'g/cm³', 16 UNION ALL
SELECT 'Pascal', 'Pa', 17 UNION ALL
SELECT 'Bar', 'bar', 17 UNION ALL
SELECT 'Pound per square inch', 'psi', 17 UNION ALL
SELECT 'Newton-meter', 'N·m', 18 UNION ALL
SELECT 'Pound-foot', 'lb·ft', 18 UNION ALL
SELECT 'Pascal-second', 'Pa·s', 19 UNION ALL
SELECT 'Poise', 'P', 19 UNION ALL
SELECT 'Reciprocal pascal-second', '1/(Pa·s)', 20 UNION ALL
SELECT 'Rhe', 'rhe', 20 UNION ALL
SELECT 'Molar', 'M', 21 UNION ALL
SELECT 'Millimolar', 'mM', 21 UNION ALL
SELECT 'Parts per million', 'ppm', 21 UNION ALL
SELECT 'Percent', '%', 22 UNION ALL
SELECT 'Parts per million', 'ppm', 22 UNION ALL
SELECT 'Kilogram per kilogram', 'kg/kg', 22 UNION ALL
SELECT 'Grams Per Tonne', 'g/t', 22 UNION ALL
SELECT 'Cost Per Hour', 'cost/h', 23 UNION ALL
SELECT 'Cost Per Shift', 'cost/shift', 23
WHERE NOT EXISTS (SELECT 1 FROM `uoms`);

UPDATE `constants` SET `uom_id`=NULL WHERE `uom_id`=1;
UPDATE `constants` SET `uom_id`=NULL WHERE `uom_id`=2;
UPDATE `constants` SET `uom_id`=19 WHERE `uom_id`=56;
UPDATE `constants` SET `uom_id`=26 WHERE `uom_id`=82;
UPDATE `constants` SET `uom_id`=16 WHERE `uom_id`=94;
UPDATE `constants` SET `uom_id`=27 WHERE `uom_id`=101;
UPDATE `constants` SET `uom_id`=15 WHERE `uom_id`=131;
UPDATE `constants` SET `uom_id`=23 WHERE `uom_id`=158;
UPDATE `constants` SET `uom_id`=14 WHERE `uom_id`=168;
UPDATE `constants` SET `uom_id`=18 WHERE `uom_id`=170;
UPDATE `constants` SET `uom_id`=75 WHERE `uom_id`=220;
UPDATE `constants` SET `uom_id`=76 WHERE `uom_id`=223;

UPDATE `expressions` SET `uom_id`=NULL WHERE `uom_id`=1;
UPDATE `expressions` SET `uom_id`=NULL WHERE `uom_id`=2;
UPDATE `expressions` SET `uom_id`=19 WHERE `uom_id`=56;
UPDATE `expressions` SET `uom_id`=26 WHERE `uom_id`=82;
UPDATE `expressions` SET `uom_id`=16 WHERE `uom_id`=94;
UPDATE `expressions` SET `uom_id`=27 WHERE `uom_id`=101;
UPDATE `expressions` SET `uom_id`=15 WHERE `uom_id`=131;
UPDATE `expressions` SET `uom_id`=23 WHERE `uom_id`=158;
UPDATE `expressions` SET `uom_id`=14 WHERE `uom_id`=168;
UPDATE `expressions` SET `uom_id`=18 WHERE `uom_id`=170;
UPDATE `expressions` SET `uom_id`=75 WHERE `uom_id`=220;
UPDATE `expressions` SET `uom_id`=76 WHERE `uom_id`=223;

UPDATE `parameters` SET `uom_id`=NULL WHERE `uom_id`=1;
UPDATE `parameters` SET `uom_id`=NULL WHERE `uom_id`=2;
UPDATE `parameters` SET `uom_id`=19 WHERE `uom_id`=56;
UPDATE `parameters` SET `uom_id`=26 WHERE `uom_id`=82;
UPDATE `parameters` SET `uom_id`=16 WHERE `uom_id`=94;
UPDATE `parameters` SET `uom_id`=27 WHERE `uom_id`=101;
UPDATE `parameters` SET `uom_id`=15 WHERE `uom_id`=131;
UPDATE `parameters` SET `uom_id`=23 WHERE `uom_id`=158;
UPDATE `parameters` SET `uom_id`=14 WHERE `uom_id`=168;
UPDATE `parameters` SET `uom_id`=18 WHERE `uom_id`=170;
UPDATE `parameters` SET `uom_id`=75 WHERE `uom_id`=220;
UPDATE `parameters` SET `uom_id`=76 WHERE `uom_id`=223;

SET FOREIGN_KEY_CHECKS 1;