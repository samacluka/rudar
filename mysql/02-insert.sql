-- Insert into data_types if table is empty
INSERT INTO `data_types` (`id`, `name`, `abbreviation`, `description`)
SELECT 1, 'String', 'STRING', 'Text or loosely typed data' UNION ALL
SELECT 2, 'Date', 'DATE', 'Date data representing a moment in time' UNION ALL
SELECT 3, 'Number', 'NUM', 'Numerical value' UNION ALL
SELECT 4, 'Boolean', 'BOOL', 'Representing something that can be only and exclusively in one of two states. True or False. 1 or 0. Red or Blue.'
WHERE NOT EXISTS (SELECT 1 FROM `data_types`);

-- Insert into dimensions if table is empty
INSERT INTO `dimensions` (`id`, `name`, `pint_name`, `from_pint`)
SELECT 1, 'Dimensionless', '[dimensionless]', 1 UNION ALL
SELECT 2, 'Length', '[length]', 1 UNION ALL
SELECT 3, 'Time', '[time]', 1 UNION ALL
SELECT 4, 'Mass', '[mass]', 1 UNION ALL
SELECT 5, 'Temperature', '[temperature]', 1 UNION ALL
SELECT 6, 'Area', '[area]', 1 UNION ALL
SELECT 7, 'Volume', '[volume]', 1 UNION ALL
SELECT 8, 'Frequency', '[frequency]', 1 UNION ALL
SELECT 9, 'Velocity', '[velocity]', 1 UNION ALL
SELECT 10, 'Speed', '[speed]', 1 UNION ALL
SELECT 11, 'Volumetric Flow Rate', '[volumetric_flow_rate]', 1 UNION ALL
SELECT 12, 'Acceleration', '[acceleration]', 1 UNION ALL
SELECT 13, 'Force', '[force]', 1 UNION ALL
SELECT 14, 'Energy', '[energy]', 1 UNION ALL
SELECT 15, 'Power', '[power]', 1 UNION ALL
SELECT 16, 'Momentum', '[momentum]', 1 UNION ALL
SELECT 17, 'Density', '[density]', 1 UNION ALL
SELECT 18, 'Pressure', '[pressure]', 1 UNION ALL
SELECT 19, 'Torque', '[torque]', 1 UNION ALL
SELECT 20, 'Viscosity', '[viscosity]', 1 UNION ALL
SELECT 21, 'Fluidity', '[fluidity]', 1 UNION ALL
SELECT 22, 'Concentration', '[concentration]', 1 UNION ALL
SELECT 23, 'Mass Ratio', NULL, 0
WHERE NOT EXISTS (SELECT 1 FROM `dimensions`);

-- Insert into uoms if table is empty
INSERT INTO `uoms` (`name`, `pint_name`, `symbol`, `pint_symbol`, `from_pint`, `dimension_id`)
SELECT 'Void', 'void', 'N/A', NULL, 1, 1 UNION ALL
SELECT 'Percentage', 'percentage', '%', '%', 1, 1 UNION ALL
SELECT 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 'British Thermal Unit', 'british_thermal_unit', 'Btu', 'Btu', 1, 19 UNION ALL
SELECT 'Baud', 'baud', 'Bd', 'Bd', 1, 8 UNION ALL
SELECT 'Becquerel', 'becquerel', 'Bq', 'Bq', 1, 8 UNION ALL
SELECT 'International British Thermal Unit', 'international_british_thermal_unit', 'Btu it', 'Btu_it', 1, 19 UNION ALL
SELECT 'Thermochemical British Thermal Unit', 'thermochemical_british_thermal_unit', 'Btu th', 'Btu_th', 1, 19 UNION ALL
SELECT 'Curie', 'curie', 'Ci', 'Ci', 1, 8 UNION ALL
SELECT 'Dalton', 'dalton', 'Da', 'Da', 1, 4 UNION ALL
SELECT 'Therm', 'therm', 'thm', 'thm', 1, 19 UNION ALL
SELECT 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 'Galileo', 'galileo', 'Gal', 'Gal', 1, 12 UNION ALL
SELECT 'Hertz', 'hertz', 'Hz', 'Hz', 1, 8 UNION ALL
SELECT 'Joule', 'joule', 'J', 'J', 1, 19 UNION ALL
SELECT 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 'Kilometer Per Hour', 'kilometer_per_hour', 'kph', 'kph', 1, 10 UNION ALL
SELECT 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 'Mile Per Hour', 'mile_per_hour', 'mph', 'mph', 1, 10 UNION ALL
SELECT 'Newton', 'newton', 'N', 'N', 1, 13 UNION ALL
SELECT 'Rydberg', 'rydberg', 'Ry', 'Ry', 1, 19 UNION ALL
SELECT 'Imperial Barrel', 'imperial_barrel', 'imperial bbl', 'imperial_bbl', 1, 7 UNION ALL
SELECT 'Imperial Bushel', 'imperial_bushel', 'imperial bu', 'imperial_bu', 1, 7 UNION ALL
SELECT 'Imperial Cup', 'imperial_cup', 'imperial cp', 'imperial_cp', 1, 7 UNION ALL
SELECT 'UK Hundredweight', 'UK_hundredweight', 'UK cwt', 'UK_cwt', 1, 4 UNION ALL
SELECT 'Imperial Fluid Ounce', 'imperial_fluid_ounce', 'imperial floz', 'imperial_floz', 1, 7 UNION ALL
SELECT 'UK Force Ton', 'UK_force_ton', 'UK force ton', 'UK_force_ton', 1, 13 UNION ALL
SELECT 'Imperial Gallon', 'imperial_gallon', 'imperial gal', 'imperial_gal', 1, 7 UNION ALL
SELECT 'Imperial Gill', 'imperial_gill', 'imperial gi', 'imperial_gi', 1, 7 UNION ALL
SELECT 'Horsepower', 'horsepower', 'hp', 'hp', 1, 15 UNION ALL
SELECT 'Imperial Pint', 'imperial_pint', 'imperial pt', 'imperial_pt', 1, 7 UNION ALL
SELECT 'Imperial Peck', 'imperial_peck', 'imperial pk', 'imperial_pk', 1, 7 UNION ALL
SELECT 'Imperial Quart', 'imperial_quart', 'imperial qt', 'imperial_qt', 1, 7 UNION ALL
SELECT 'UK Ton', 'UK_ton', 'UK ton', 'UK_ton', 1, 4 UNION ALL
SELECT 'US Hundredweight', 'US_hundredweight', 'US cwt', 'US_cwt', 1, 4 UNION ALL
SELECT 'Dry Barrel', 'dry_barrel', 'dry barrel', 'dry_barrel', 1, 7 UNION ALL
SELECT 'Dry Gallon', 'dry_gallon', 'dgal', 'dgal', 1, 7 UNION ALL
SELECT 'Dry Pint', 'dry_pint', 'dpi', 'dpi', 1, 7 UNION ALL
SELECT 'Dry Quart', 'dry_quart', 'dqt', 'dqt', 1, 7 UNION ALL
SELECT 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 'Fluid Ounce', 'fluid_ounce', 'floz', 'floz', 1, 7 UNION ALL
SELECT 'US Force Ton', 'US_force_ton', 'US force ton', 'US_force_ton', 1, 13 UNION ALL
SELECT 'Cup', 'cup', 'cp', 'cp', 1, 7 UNION ALL
SELECT 'Fifth', 'fifth', 'fifth', 'fifth', 1, 7 UNION ALL
SELECT 'Gallon', 'gallon', 'gal', 'gal', 1, 7 UNION ALL
SELECT 'Gill', 'gill', 'gi', 'gi', 1, 7 UNION ALL
SELECT 'Quart', 'quart', 'qt', 'qt', 1, 7 UNION ALL
SELECT 'Pint', 'pint', 'pt', 'pt', 1, 7 UNION ALL
SELECT 'Shot', 'shot', 'jig', 'jig', 1, 7 UNION ALL
SELECT 'US Therm', 'US_therm', 'US therm', 'US_therm', 1, 19 UNION ALL
SELECT 'US Ton', 'US_ton', 'US ton', 'US_ton', 1, 4 UNION ALL
SELECT 'Volt Ampere', 'volt_ampere', 'VA', 'VA', 1, 15 UNION ALL
SELECT 'Watt', 'watt', 'W', 'W', 1, 15 UNION ALL
SELECT 'Conventional Watt 90', 'conventional_watt_90', 'W 90', 'W_90', 1, 15 UNION ALL
SELECT 'Watt Hour', 'watt_hour', 'Wh', 'Wh', 1, 19 UNION ALL
SELECT 'Year', 'year', 'a', 'a', 1, 3 UNION ALL
SELECT 'Acre', 'acre', 'acre', 'acre', 1, 6 UNION ALL
SELECT 'Acre Foot', 'acre_foot', 'acre foot', 'acre_foot', 1, 7 UNION ALL
SELECT 'Apothecary Dram', 'apothecary_dram', 'ap dr', 'ap_dr', 1, 4 UNION ALL
SELECT 'Apothecary Pound', 'apothecary_pound', 'ap lb', 'ap_lb', 1, 4 UNION ALL
SELECT 'Apothecary Ounce', 'apothecary_ounce', 'ap oz', 'ap_oz', 1, 4 UNION ALL
SELECT 'Are', 'are', 'are', 'are', 1, 6 UNION ALL
SELECT 'Atmosphere Liter', 'atmosphere_liter', 'atm l', 'atm_l', 1, 19 UNION ALL
SELECT 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 'Ounce', 'ounce', 'oz', 'oz', 1, 4 UNION ALL
SELECT 'Pound', 'pound', 'lb', 'lb', 1, 4 UNION ALL
SELECT 'Barn', 'barn', 'b', 'b', 1, 6 UNION ALL
SELECT 'Bag', 'bag', 'bag', 'bag', 1, 4 UNION ALL
SELECT 'Barrel', 'barrel', 'bbl', 'bbl', 1, 7 UNION ALL
SELECT 'Beer Barrel', 'beer_barrel', 'beer bbl', 'beer_bbl', 1, 7 UNION ALL
SELECT 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 'Slinch', 'slinch', 'blob', 'blob', 1, 4 UNION ALL
SELECT 'Boiler Horsepower', 'boiler_horsepower', 'boiler horsepower', 'boiler_horsepower', 1, 15 UNION ALL
SELECT 'Bushel', 'bushel', 'bu', 'bu', 1, 7 UNION ALL
SELECT 'Speed Of Light', 'speed_of_light', 'c', 'c', 1, 10 UNION ALL
SELECT 'Cables Length', 'cables_length', 'cables length', 'cables_length', 1, 2 UNION ALL
SELECT 'Calorie', 'calorie', 'cal', 'cal', 1, 19 UNION ALL
SELECT 'Fifteen Degree Calorie', 'fifteen_degree_calorie', 'cal 15', 'cal_15', 1, 19 UNION ALL
SELECT 'International Calorie', 'international_calorie', 'cal it', 'cal_it', 1, 19 UNION ALL
SELECT 'Carat', 'carat', 'ct', 'ct', 1, 4 UNION ALL
SELECT 'Cubic Centimeter', 'cubic_centimeter', 'cc', 'cc', 1, 7 UNION ALL
SELECT 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 'Centimeter', 'centimeter', 'cm', 'cm', 1, 2 UNION ALL
SELECT 'Century', 'century', 'century', 'century', 1, 3 UNION ALL
SELECT 'Chain', 'chain', 'chain', 'chain', 1, 2 UNION ALL
SELECT 'Circular Mil', 'circular_mil', 'cmil', 'cmil', 1, 6 UNION ALL
SELECT 'Common Year', 'common_year', 'common year', 'common_year', 1, 3 UNION ALL
SELECT 'Cooling Tower Ton', 'cooling_tower_ton', 'cooling tower ton', 'cooling_tower_ton', 1, 15 UNION ALL
SELECT 'Counts Per Second', 'counts_per_second', 'cps', 'cps', 1, 8 UNION ALL
SELECT 'Cubic Foot', 'cubic_foot', 'cu ft', 'cu_ft', 1, 7 UNION ALL
SELECT 'Cubic Inch', 'cubic_inch', 'cu in', 'cu_in', 1, 7 UNION ALL
SELECT 'Cubic Yard', 'cubic_yard', 'cu yd', 'cu_yd', 1, 7 UNION ALL
SELECT 'Hundredweight', 'hundredweight', 'cwt', 'cwt', 1, 4 UNION ALL
SELECT 'Day', 'day', 'd', 'd', 1, 3 UNION ALL
SELECT 'Decibelwatt', 'decibelwatt', 'dBW', 'dBW', 1, 15 UNION ALL
SELECT 'Decibelmilliwatt', 'decibelmilliwatt', 'dBm', 'dBm', 1, 15 UNION ALL
SELECT 'Decibelmicrowatt', 'decibelmicrowatt', 'dBu', 'dBu', 1, 15 UNION ALL
SELECT 'Lattice Spacing Of Si', 'lattice_spacing_of_Si', 'd 220', 'd_220', 1, 2 UNION ALL
SELECT 'Darcy', 'darcy', 'darcy', 'darcy', 1, 6 UNION ALL
SELECT 'Decimeter', 'decimeter', 'dm', 'dm', 1, 2 UNION ALL
SELECT 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 'Didot', 'didot', 'didot', 'didot', 1, 2 UNION ALL
SELECT 'Pennyweight', 'pennyweight', 'dwt', 'dwt', 1, 4 UNION ALL
SELECT 'Dyne', 'dyne', 'dyn', 'dyn', 1, 13 UNION ALL
SELECT 'Electrical Horsepower', 'electrical_horsepower', 'electrical horsepower', 'electrical_horsepower', 1, 15 UNION ALL
SELECT 'Eon', 'eon', 'eon', 'eon', 1, 3 UNION ALL
SELECT 'Fathom', 'fathom', 'fathom', 'fathom', 1, 2 UNION ALL
SELECT 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 'Femtometer', 'femtometer', 'fm', 'fm', 1, 2 UNION ALL
SELECT 'Fermi', 'fermi', 'fm', 'fm', 1, 2 UNION ALL
SELECT 'Foot Per Second', 'foot_per_second', 'fps', 'fps', 1, 10 UNION ALL
SELECT 'Foot Pound', 'foot_pound', 'ft lb', 'ft_lb', 1, 19 UNION ALL
SELECT 'Force Gram', 'force_gram', 'gf', 'gf', 1, 13 UNION ALL
SELECT 'Force Kilogram', 'force_kilogram', 'kgf', 'kgf', 1, 13 UNION ALL
SELECT 'Force Long Ton', 'force_long_ton', 'force long ton', 'force_long_ton', 1, 13 UNION ALL
SELECT 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 'Force Ounce', 'force_ounce', 'ozf', 'ozf', 1, 13 UNION ALL
SELECT 'Force Pound', 'force_pound', 'lbf', 'lbf', 1, 13 UNION ALL
SELECT 'Force Ton', 'force_ton', 'force ton', 'force_ton', 1, 13 UNION ALL
SELECT 'Fortnight', 'fortnight', 'fortnight', 'fortnight', 1, 3 UNION ALL
SELECT 'Furlong', 'furlong', 'fur', 'fur', 1, 2 UNION ALL
SELECT 'Gram', 'gram', 'g', 'g', 1, 4 UNION ALL
SELECT 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 'Grain', 'grain', 'gr', 'gr', 1, 4 UNION ALL
SELECT 'Gregorian Year', 'gregorian_year', 'gregorian year', 'gregorian_year', 1, 3 UNION ALL
SELECT 'Hour', 'hour', 'h', 'h', 1, 3 UNION ALL
SELECT 'Hectare', 'hectare', 'ha', 'ha', 1, 6 UNION ALL
SELECT 'Hand', 'hand', 'hand', 'hand', 1, 2 UNION ALL
SELECT 'Hogshead', 'hogshead', 'hogshead', 'hogshead', 1, 7 UNION ALL
SELECT 'Imperial Fluid Drachm', 'imperial_fluid_drachm', 'imperial fldr', 'imperial_fldr', 1, 7 UNION ALL
SELECT 'Imperial Fluid Scruple', 'imperial_fluid_scruple', 'imperial fluid scruple', 'imperial_fluid_scruple', 1, 7 UNION ALL
SELECT 'Imperial Minim', 'imperial_minim', 'imperial minim', 'imperial_minim', 1, 7 UNION ALL
SELECT 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 'Knot', 'knot', 'kt', 'kt', 1, 10 UNION ALL
SELECT 'Mile', 'mile', 'mi', 'mi', 1, 2 UNION ALL
SELECT 'Yard', 'yard', 'yd', 'yd', 1, 2 UNION ALL
SELECT 'Kilogram', 'kilogram', 'kg', 'kg', 1, 4 UNION ALL
SELECT 'Kilometer', 'kilometer', 'km', 'km', 1, 2 UNION ALL
SELECT 'Kilometer Per Second', 'kilometer_per_second', 'kmps', 'kmps', 1, 10 UNION ALL
SELECT 'Kip', 'kip', 'kip', 'kip', 1, 13 UNION ALL
SELECT 'Lambda', 'lambda', 'λ', 'λ', 1, 7 UNION ALL
SELECT 'Troy Pound', 'troy_pound', 'tlb', 'tlb', 1, 4 UNION ALL
SELECT 'League', 'league', 'league', 'league', 1, 2 UNION ALL
SELECT 'Leap Year', 'leap_year', 'leap year', 'leap_year', 1, 3 UNION ALL
SELECT 'Link', 'link', 'li', 'li', 1, 2 UNION ALL
SELECT 'Light Year', 'light_year', 'ly', 'ly', 1, 2 UNION ALL
SELECT 'Long Hundredweight', 'long_hundredweight', 'long hundredweight', 'long_hundredweight', 1, 4 UNION ALL
SELECT 'Long Ton', 'long_ton', 'long ton', 'long_ton', 1, 4 UNION ALL
SELECT 'Synodic Month', 'synodic_month', 'synodic month', 'synodic_month', 1, 3 UNION ALL
SELECT 'Meter', 'meter', 'm', 'm', 1, 2 UNION ALL
SELECT 'Meter Per Second', 'meter_per_second', 'mps', 'mps', 1, 10 UNION ALL
SELECT 'Metric Horsepower', 'metric_horsepower', 'metric horsepower', 'metric_horsepower', 1, 15 UNION ALL
SELECT 'Tonne', 'metric_ton', 't', 't', 1, 4 UNION ALL
SELECT 'Kilotonne', 'kilotonne', 'kt', 'kt', 0, 4 UNION ALL
SELECT 'Microgram', 'microgram', 'µg', 'µg', 1, 4 UNION ALL
SELECT 'Microliter', 'microliter', 'µl', 'µl', 1, 7 UNION ALL
SELECT 'Micrometer', 'micrometer', 'µm', 'µm', 1, 2 UNION ALL
SELECT 'Micron', 'micron', 'µ', 'µ', 1, 2 UNION ALL
SELECT 'Thou', 'thou', 'th', 'th', 1, 2 UNION ALL
SELECT 'Millennium', 'millennium', 'millennium', 'millennium', 1, 3 UNION ALL
SELECT 'Milligram', 'milligram', 'mg', 'mg', 1, 4 UNION ALL
SELECT 'Millimeter', 'millimeter', 'mm', 'mm', 1, 2 UNION ALL
SELECT 'Minute', 'minute', 'min', 'min', 1, 3 UNION ALL
SELECT 'Minim', 'minim', 'minim', 'minim', 1, 7 UNION ALL
SELECT 'Month', 'month', 'month', 'month', 1, 3 UNION ALL
SELECT 'Nautical Mile', 'nautical_mile', 'nmi', 'nmi', 1, 2 UNION ALL
SELECT 'Oil Barrel', 'oil_barrel', 'oil bbl', 'oil_bbl', 1, 7 UNION ALL
SELECT 'Troy Ounce', 'troy_ounce', 'toz', 'toz', 1, 4 UNION ALL
SELECT 'Parsec', 'parsec', 'pc', 'pc', 1, 2 UNION ALL
SELECT 'Poundal', 'poundal', 'pdl', 'pdl', 1, 13 UNION ALL
SELECT 'Peck', 'peck', 'pk', 'pk', 1, 7 UNION ALL
SELECT 'Rod', 'rod', 'rd', 'rd', 1, 2 UNION ALL
SELECT 'Pica', 'pica', 'pica', 'pica', 1, 2 UNION ALL
SELECT 'Quadrillion Btu', 'quadrillion_Btu', 'quad', 'quad', 1, 19 UNION ALL
SELECT 'Quarter', 'quarter', 'quarter', 'quarter', 1, 4 UNION ALL
SELECT 'Refrigeration Ton', 'refrigeration_ton', 'refrigeration ton', 'refrigeration_ton', 1, 15 UNION ALL
SELECT 'Revolutions Per Minute', 'revolutions_per_minute', 'rpm', 'rpm', 1, 8 UNION ALL
SELECT 'Revolutions Per Second', 'revolutions_per_second', 'rps', 'rps', 1, 8 UNION ALL
SELECT 'Rhe', 'rhe', 'rhe', 'rhe', 1, 21 UNION ALL
SELECT 'Second', 'second', 's', 's', 1, 3 UNION ALL
SELECT 'Scaled Point', 'scaled_point', 'scaled point', 'scaled_point', 1, 2 UNION ALL
SELECT 'Scruple', 'scruple', 'scruple', 'scruple', 1, 4 UNION ALL
SELECT 'Square Survey Mile', 'square_survey_mile', 'square survey mile', 'square_survey_mile', 1, 6 UNION ALL
SELECT 'Survey Foot', 'survey_foot', 'sft', 'sft', 1, 2 UNION ALL
SELECT 'Shake', 'shake', 'shake', 'shake', 1, 3 UNION ALL
SELECT 'Ton', 'ton', 'ton', 'ton', 1, 4 UNION ALL
SELECT 'Sidereal Day', 'sidereal_day', 'sidereal day', 'sidereal_day', 1, 3 UNION ALL
SELECT 'Sidereal Month', 'sidereal_month', 'sidereal month', 'sidereal_month', 1, 3 UNION ALL
SELECT 'Sidereal Year', 'sidereal_year', 'sidereal year', 'sidereal_year', 1, 3 UNION ALL
SELECT 'Thomson Cross Section', 'thomson_cross_section', 'σ e', 'σ_e', 1, 6 UNION ALL
SELECT 'Standard Liter Per Minute', 'standard_liter_per_minute', 'slpm', 'slpm', 1, 15 UNION ALL
SELECT 'Slug', 'slug', 'slug', 'slug', 1, 4 UNION ALL
SELECT 'Survey Mile', 'survey_mile', 'smi', 'smi', 1, 2 UNION ALL
SELECT 'Square Foot', 'square_foot', 'sq ft', 'sq_ft', 1, 6 UNION ALL
SELECT 'Square Inch', 'square_inch', 'sq in', 'sq_in', 1, 6 UNION ALL
SELECT 'Square Mile', 'square_mile', 'sq mi', 'sq_mi', 1, 6 UNION ALL
SELECT 'Square Rod', 'square_rod', 'sq rod', 'sq_rod', 1, 6 UNION ALL
SELECT 'Square Yard', 'square_yard', 'sq yd', 'sq_yd', 1, 6 UNION ALL
SELECT 'Square League', 'square_league', 'square league', 'square_league', 1, 6 UNION ALL
SELECT 'Stere', 'stere', 'stere', 'stere', 1, 7 UNION ALL
SELECT 'Stone', 'stone', 'stone', 'stone', 1, 4 UNION ALL
SELECT 'Sverdrup', 'sverdrup', 'sv', 'sv', 1, 11 UNION ALL
SELECT 'Svedberg', 'svedberg', 'svedberg', 'svedberg', 1, 3 UNION ALL
SELECT 'Ton Tnt', 'ton_TNT', 'tTNT', 'tTNT', 1, 19 UNION ALL
SELECT 'Tablespoon', 'tablespoon', 'tbsp', 'tbsp', 1, 7 UNION ALL
SELECT 'Teaspoon', 'teaspoon', 'tsp', 'tsp', 1, 7 UNION ALL
SELECT 'Tex Cicero', 'tex_cicero', 'tex cicero', 'tex_cicero', 1, 2 UNION ALL
SELECT 'Tex Didot', 'tex_didot', 'tex didot', 'tex_didot', 1, 2 UNION ALL
SELECT 'Tex Pica', 'tex_pica', 'tex pica', 'tex_pica', 1, 2 UNION ALL
SELECT 'Tex Point', 'tex_point', 'tex point', 'tex_point', 1, 2 UNION ALL
SELECT 'Tonne Of Oil Equivalent', 'tonne_of_oil_equivalent', 'toe', 'toe', 1, 19 UNION ALL
SELECT 'Tropical Month', 'tropical_month', 'tropical month', 'tropical_month', 1, 3 UNION ALL
SELECT 'Tropical Year', 'tropical_year', 'tropical year', 'tropical_year', 1, 3 UNION ALL
SELECT 'Week', 'week', 'week', 'week', 1, 3 UNION ALL
SELECT 'Grams / Tonne', 'gram / tonne', 'g/t', 'g/t', 0, 23 UNION ALL
SELECT 'Grams / Kilotonne', 'gram / kilotonne', 'g/kt', 'g/kt', 0, 23 UNION ALL
SELECT 'Kilograms / Tonne', 'kilogram / tonne', 'kg/t', 'kg/t', 0, 23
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

-- Insert into roles if table is empty
INSERT INTO `roles` (`id`, `name`) VALUES
SELECT 1, 'ADMIN' UNION ALL
SELECT 2, 'STANDARD'
WHERE NOT EXISTS (SELECT 1 FROM `roles`);

-- Insert into users if table is empty
INSERT INTO `users` (`id`, `first_name`, `last_name`, `user_name`, `password_hash`, `role_id`) VALUES
SELECT 1, 'Luka', 'Samac', 'luka', '$2a$10$kNvIGG8ebAY.S7Iq83rSMusts24oP1H2sZF0qFjcs3BNnhnomCBKK', 1 UNION ALL
SELECT 2, 'Justin', 'Ballaro', 'justin', '$2a$10$gRowYdwxj2gfKiLgDMY7aeA0mi7SgtplkYC3EjvqvZabBFybkafMS', 1 UNION ALL
SELECT 3, 'Max', 'Hajdecki', 'max', '$2a$10$k7tYIhVYaEr7PeDNKALJOep.g4EVQPR7z3OHqGwlGi4mlmG6a8oMm', 1
WHERE NOT EXISTS (SELECT 1 FROM `users`);

-- Insert into steps if table is empty
INSERT INTO `steps` (`id`, `deleted_at`, `name`, `icon_name`, `order_number`) VALUES
SELECT 1, NULL, 'Report Dissection', 'content_cut', 1 UNION ALL
SELECT 2, NULL, 'Embedding Generation', 'access_time', 2 UNION ALL
SELECT 3, NULL, 'Similarities Comparison', 'compare_arrows', 3 UNION ALL
SELECT 4, NULL, 'Answers Extraction', 'attach_money', 4 UNION ALL
SELECT 5, NULL, 'Expression Evaluation', 'numbers', 5
WHERE NOT EXISTS (SELECT 1 FROM `steps`);

-- Insert into task_statuses if table is empty
INSERT INTO `task_statuses` (`id`, `deleted_at`, `name`, `description`) VALUES
SELECT 1, NULL, 'Queued', '' UNION ALL
SELECT 2, NULL, 'Executing', '' UNION ALL
SELECT 3, NULL, 'Completed', '' UNION ALL
SELECT 4, NULL, 'Terminated', '' UNION ALL
SELECT 5, NULL, 'Critical Failure', '' UNION ALL
SELECT 6, NULL, 'General Failure', ''
WHERE NOT EXISTS (SELECT 1 FROM `task_statuses`);