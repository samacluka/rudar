-- Insert into currencies if table is empty
INSERT INTO `currencies` (`id`, `abbreviation`, `name`, `precision`)
SELECT 1, 'USD', 'American Dollar', 2 UNION ALL
SELECT 2, 'CAD', 'Canadian Dollar', 2 UNION ALL
SELECT 3, 'JPY', 'Japanese Yen', 0 UNION ALL
SELECT 4, 'EUR', 'Euro', 2 UNION ALL
SELECT 5, 'GBP', 'British Pound Sterling', 2 UNION ALL
SELECT 6, 'AUD', 'Australian Dollar', 2 UNION ALL
SELECT 7, 'CHF', 'Swiss Franc', 2 UNION ALL
SELECT 8, 'CNY', 'Chinese Yuan', 2 UNION ALL
SELECT 9, 'INR', 'Indian Rupee', 2 UNION ALL
SELECT 10, 'RUB', 'Russian Ruble', 2 UNION ALL
SELECT 11, 'BRL', 'Brazilian Real', 2 UNION ALL
SELECT 12, 'KRW', 'South Korean Won', 0 UNION ALL
SELECT 13, 'MXN', 'Mexican Peso', 2
WHERE NOT EXISTS (SELECT 1 FROM `currencies`);

-- Insert into locations if table is empty
INSERT INTO `locations` (`id`, `name`, `currency_id`)
SELECT 1, 'Canada', 2 UNION ALL
SELECT 2, 'Alberta', 2 UNION ALL
SELECT 3, 'British Columbia', 2 UNION ALL
SELECT 4, 'Manitoba', 2 UNION ALL
SELECT 5, 'New Brunswick', 2 UNION ALL
SELECT 6, 'Newfoundland and Labrador', 2 UNION ALL
SELECT 7, 'Northwest Territories', 2 UNION ALL
SELECT 8, 'Nova Scotia', 2 UNION ALL
SELECT 9, 'Nunavut', 2 UNION ALL
SELECT 10, 'Ontario', 2 UNION ALL
SELECT 11, 'Prince Edward Island', 2 UNION ALL
SELECT 12, 'Quebec', 2 UNION ALL
SELECT 13, 'Saskatchewan', 2 UNION ALL
SELECT 14, 'Yukon', 2
WHERE NOT EXISTS (SELECT 1 FROM `locations`);

-- Insert into data_types if table is empty
INSERT INTO `data_types` (`id`, `name`, `abbreviation`, `description`)
SELECT 1, 'String', 'STRING', 'Text or loosely typed data' UNION ALL
SELECT 2, 'Date', 'DATE', 'Date data representing a moment in time' UNION ALL
SELECT 3, 'Number', 'NUM', 'Numerical value' UNION ALL
SELECT 4, 'Boolean', 'BOOL', 'Representing something that can be only and exclusively in one of two states. True or False. 1 or 0. Red or Blue.'
WHERE NOT EXISTS (SELECT 1 FROM `data_types`);

-- Insert into report_statuses if table is empty
INSERT INTO `report_statuses` (`id`, `name`, `description`)
SELECT 1, 'Unprocessed', 'Yet to be processed' UNION ALL
SELECT 2, 'Processing', 'Processing in progress' UNION ALL
SELECT 3, 'Processed', 'Processing completed successfully' UNION ALL
SELECT 4, 'Failed', 'Processing completed with error(s)'
WHERE NOT EXISTS (SELECT 1 FROM `report_statuses`);

-- Insert into uoms if table is empty
INSERT INTO `uoms` (`id`, `name`, `abbreviation`, `description`)
SELECT 1, 'Void', 'N/A', 'No units applicable' UNION ALL
SELECT 2, 'Date', 'date', 'A specific moment in time with precision to the day' UNION ALL
SELECT 3, 'Boolean', 'bool', 'A value that is either True or False'
WHERE NOT EXISTS (SELECT 1 FROM `uoms`);

-- Insert into constants if table is empty
INSERT INTO `constants` (`id`, `variable_name`, `display_name`, `value`, `uom_id`, `order_number`)
SELECT 1, 'pi', 'PI', 3.14159265358979323846, 1, 1 UNION ALL
SELECT 2, 'e', 'Eulers number', 2.71828182845904523536, 1, 2
WHERE NOT EXISTS (SELECT 1 FROM `constants`);

-- Insert into prompts if table is empty
INSERT INTO `prompts` (`id`, `search_prompt`, `llm_prompt`, `order_number`)
SELECT 1, 'What are the ore tonnes and ounces that are measured and indicated?', 'What are the ore tonnes and ounces that are measured and indicated?', 6 UNION ALL
SELECT 2, 'What is the expected or actual start date of mining?', 'What is the expected or actual start date of mining?', 1 UNION ALL
SELECT 3, 'What is the expected or actual life of the mine?', 'What is the expected or actual life of the mine?', 2 UNION ALL
SELECT 4, 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 4 UNION ALL
SELECT 5, 'What processing methods are used and is the deposit open to gravity separation?', 'What processing methods are used and is the deposit open to gravity separation?', 5 UNION ALL
SELECT 6, 'What is the expected or actual recovery of gold?', 'What is the expected or actual recovery of gold?', 3 UNION ALL
SELECT 7, 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 7 UNION ALL
SELECT 8, 'What is the construction method of the tailings dam? Upstream, downstream, or centerline?', 'What is the construction method of the tailings dam? Upstream, downstream, or centerline?', 8 UNION ALL
SELECT 9, 'What is the mining history of the area in which mining is planned or occurring?', 'What is the mining history of the area in which mining is planned or occurring?', 9 UNION ALL
SELECT 10, 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 10 UNION ALL
SELECT 11, 'Are there any detailed tailings deposition plans available?', 'Are there any detailed tailings deposition plans available?', 11
WHERE NOT EXISTS (SELECT 1 FROM `prompts`);
