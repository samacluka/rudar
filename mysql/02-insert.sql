SET @row_count = (SELECT COUNT(*) FROM `currencies`);
IF @row_count = 0 THEN
	INSERT INTO `currencies` (`id`, `abbreviation`, `name`, `precision`) VALUES
		(1, 'USD', 'American Dollar', 2),
		(2, 'CAD', 'Canadian Dollar', 2),
		(3, 'JPY', 'Japanese Yen', 0),
		(4, 'EUR', 'Euro', 2),
		(5, 'GBP', 'British Pound Sterling', 2),
		(6, 'AUD', 'Australian Dollar', 2),
		(7, 'CHF', 'Swiss Franc', 2),
		(8, 'CNY', 'Chinese Yuan', 2),
		(9, 'INR', 'Indian Rupee', 2),
		(10 'RUB', 'Russian Ruble', 2),
		(11, 'BRL', 'Brazilian Real', 2),
		(12, 'KRW', 'South Korean Won', 0),
		(13, 'MXN', 'Mexican Peso', 2);
END IF;


SET @row_count = (SELECT COUNT(*) FROM `locations`);
IF @row_count = 0 THEN
	INSERT INTO `locations` (`id`, `name`, `currency_id`) VALUES
	(1, 'Canada', 2),
	(2, 'Alberta', 2),
	(3, 'British Columbia', 2),
	(4, 'Manitoba', 2),
	(5, 'New Brunswick', 2),
	(6, 'Newfoundland and Labrador', 2),
	(7, 'Northwest Territories', 2),
	(8, 'Nova Scotia', 2),
	(9, 'Nunavut', 2),
	(10, 'Ontario', 2),
	(11, 'Prince Edward Island', 2),
	(12, 'Quebec', 2),
	(13, 'Saskatchewan', 2),
	(14, 'Yukon', 2);
END IF;

SET @row_count = (SELECT COUNT(*) FROM `data_types`);
IF @row_count = 0 THEN
	INSERT INTO `data_types` (`id`, `name`, `abbreviation`, `description`) VALUES
		(1, 'String', 'STRING', 'Text or loosely typed data'),
		(2, 'Date', 'DATE', 'Date data repreenting a moment in time'),
		(3, 'Number', 'NUM', 'Numerical value'),
		(4, 'Boolean', 'BOOL', 'Representing something that can be only and exclusively in one of two states. True or False. 1 or 0. Red or Blue.');
END IF;


SET @row_count = (SELECT COUNT(*) FROM `uoms`);
IF @row_count = 0 THEN
	INSERT INTO `uoms` (`id`, `name`, `abbreviation`, `description`) VALUES
		(1, 'Void', 'N/A', 'No units applicable'),
		(2, 'Canadian Dollar', 'CAD', 'The official curreny of Canada'),
		(3, 'American Dollar', 'USD', 'The official curreny of the USA');
END IF;


SET @row_count = (SELECT COUNT(*) FROM `constants`);
IF @row_count = 0 THEN
	INSERT INTO `constants` (`id`, `variable_name`, `display_name`, `value`, `uom_id`, `order_number`) VALUES
		(1, 'pi', 'PI', 3.14159265358979323846, 1, 1),
		(2, 'e', 'Eulers number', 2.71828182845904523536, 1, 2);
END IF;


SET @row_count = (SELECT COUNT(*) FROM `prompts`);
IF @row_count = 0 THEN
	INSERT INTO `prompts` (`id`, `search_prompt`, `llm_prompt`, `order_number`) VALUES
		(1, 'What are the ore tonnes and ounces that are measured and indicated?', 'What are the ore tonnes and ounces that are measured and indicated?', 6),
		(2, 'What is the expected or actual start date of mining?', 'What is the expected or actual start date of mining?', 1),
		(3, 'What is the expected or actualy life of the mine?', 'What is the expected or actualy life of the mine?', 2),
		(4, 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 'What is the measured and indicated mineral inventory, in tons, Au ounces, and average ore grade?', 4),
		(5, 'What processing methods are used and is the deposit open to gravity separation?', 'What processing methods are used and is the deposit open to gravity separation?', 5),
		(6, 'What is the expected or actual recovery of gold?', 'What is the expected or actual recovery of gold?', 3),
		(7, 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 'What type of tailings are produced? Standard, paste, or filtered dry sack?', 7),
		(8, 'What is the construction method of the tailings dam? Upstream, downstream, or centrelie?', 'What is the construction method of the tailings dam? Upstream, downstream, or centrelie?', 8),
		(9, 'What is the mining history of the area in which mining is planned or occuring?', 'What is the mining history of the area in which mining is planned or occuring?', 9),
		(10, 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 'Is the deposit poly-metallic? If so what are the inventories and recoveries for each metal?', 10),
		(11, 'Are there any detailed tailings deposition plans available?', 'Are there any detailed tailings deposition plans available?', 11);
END IF;

