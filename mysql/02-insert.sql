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

-- Insert into dimensions if table is empty
INSERT INTO `dimensions` (`id`, `name`, `pint_name`, `from_pint`) VALUES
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
INSERT INTO `uoms` (`id`, `name`, `pint_name`, `symbol`, `pint_symbol`, `from_pint`, `dimension_id`) VALUES
SELECT 1, 'Void', 'void', 'N/A', NULL, 0, 1 UNION ALL
SELECT 2, 'Percentage', 'percentage', '%', '%', 1, 1 UNION ALL
SELECT 3, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 4, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 5, 'British Thermal Unit', 'british_thermal_unit', 'Btu', 'Btu', 1, 19 UNION ALL
SELECT 6, 'Baud', 'baud', 'Bd', 'Bd', 1, 8 UNION ALL
SELECT 7, 'Becquerel', 'becquerel', 'Bq', 'Bq', 1, 8 UNION ALL
SELECT 8, 'British Thermal Unit', 'british_thermal_unit', 'Btu', 'Btu', 1, 19 UNION ALL
SELECT 9, 'British Thermal Unit', 'british_thermal_unit', 'Btu', 'Btu', 1, 19 UNION ALL
SELECT 10, 'International British Thermal Unit', 'international_british_thermal_unit', 'Btu it', 'Btu_it', 1, 19 UNION ALL
SELECT 11, 'Thermochemical British Thermal Unit', 'thermochemical_british_thermal_unit', 'Btu th', 'Btu_th', 1, 19 UNION ALL
SELECT 12, 'Curie', 'curie', 'Ci', 'Ci', 1, 8 UNION ALL
SELECT 13, 'Dalton', 'dalton', 'Da', 'Da', 1, 4 UNION ALL
SELECT 14, 'Therm', 'therm', 'thm', 'thm', 1, 19 UNION ALL
SELECT 15, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 16, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 17, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 18, 'Galileo', 'galileo', 'Gal', 'Gal', 1, 12 UNION ALL
SELECT 19, 'Hertz', 'hertz', 'Hz', 'Hz', 1, 8 UNION ALL
SELECT 20, 'Joule', 'joule', 'J', 'J', 1, 19 UNION ALL
SELECT 21, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 22, 'Kilometer Per Hour', 'kilometer_per_hour', 'kph', 'kph', 1, 10 UNION ALL
SELECT 23, 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 24, 'Mile Per Hour', 'mile_per_hour', 'mph', 'mph', 1, 10 UNION ALL
SELECT 25, 'Newton', 'newton', 'N', 'N', 1, 13 UNION ALL
SELECT 26, 'Rutherford', 'rutherford', 'Rd', 'Rd', 1, 8 UNION ALL
SELECT 27, 'Rydberg', 'rydberg', 'Ry', 'Ry', 1, 19 UNION ALL
SELECT 28, 'Imperial Barrel', 'imperial_barrel', 'imperial bbl', 'imperial_bbl', 1, 7 UNION ALL
SELECT 29, 'Imperial Bushel', 'imperial_bushel', 'imperial bu', 'imperial_bu', 1, 7 UNION ALL
SELECT 30, 'Imperial Cup', 'imperial_cup', 'imperial cp', 'imperial_cp', 1, 7 UNION ALL
SELECT 31, 'Uk Hundredweight', 'UK_hundredweight', 'UK cwt', 'UK_cwt', 1, 4 UNION ALL
SELECT 32, 'Imperial Fluid Ounce', 'imperial_fluid_ounce', 'imperial floz', 'imperial_floz', 1, 7 UNION ALL
SELECT 33, 'Uk Force Ton', 'UK_force_ton', 'UK force ton', 'UK_force_ton', 1, 13 UNION ALL
SELECT 34, 'Imperial Gallon', 'imperial_gallon', 'imperial gal', 'imperial_gal', 1, 7 UNION ALL
SELECT 35, 'Imperial Gill', 'imperial_gill', 'imperial gi', 'imperial_gi', 1, 7 UNION ALL
SELECT 36, 'Horsepower', 'horsepower', 'hp', 'hp', 1, 15 UNION ALL
SELECT 37, 'Uk Hundredweight', 'UK_hundredweight', 'UK cwt', 'UK_cwt', 1, 4 UNION ALL
SELECT 38, 'Imperial Pint', 'imperial_pint', 'imperial pt', 'imperial_pt', 1, 7 UNION ALL
SELECT 39, 'Imperial Peck', 'imperial_peck', 'imperial pk', 'imperial_pk', 1, 7 UNION ALL
SELECT 40, 'Imperial Quart', 'imperial_quart', 'imperial qt', 'imperial_qt', 1, 7 UNION ALL
SELECT 41, 'Uk Ton', 'UK_ton', 'UK ton', 'UK_ton', 1, 4 UNION ALL
SELECT 42, 'Uk Force Ton', 'UK_force_ton', 'UK force ton', 'UK_force_ton', 1, 13 UNION ALL
SELECT 43, 'Us Hundredweight', 'US_hundredweight', 'US cwt', 'US_cwt', 1, 4 UNION ALL
SELECT 44, 'Dry Barrel', 'dry_barrel', 'dry barrel', 'dry_barrel', 1, 7 UNION ALL
SELECT 45, 'Dry Gallon', 'dry_gallon', 'dgal', 'dgal', 1, 7 UNION ALL
SELECT 46, 'Dry Pint', 'dry_pint', 'dpi', 'dpi', 1, 7 UNION ALL
SELECT 47, 'Dry Quart', 'dry_quart', 'dqt', 'dqt', 1, 7 UNION ALL
SELECT 48, 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 49, 'Fluid Ounce', 'fluid_ounce', 'floz', 'floz', 1, 7 UNION ALL
SELECT 50, 'Us Force Ton', 'US_force_ton', 'US force ton', 'US_force_ton', 1, 13 UNION ALL
SELECT 51, 'Us Hundredweight', 'US_hundredweight', 'US cwt', 'US_cwt', 1, 4 UNION ALL
SELECT 52, 'Cup', 'cup', 'cp', 'cp', 1, 7 UNION ALL
SELECT 53, 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 54, 'Fifth', 'fifth', 'fifth', 'fifth', 1, 7 UNION ALL
SELECT 55, 'Gallon', 'gallon', 'gal', 'gal', 1, 7 UNION ALL
SELECT 56, 'Gill', 'gill', 'gi', 'gi', 1, 7 UNION ALL
SELECT 57, 'Fluid Ounce', 'fluid_ounce', 'floz', 'floz', 1, 7 UNION ALL
SELECT 58, 'Quart', 'quart', 'qt', 'qt', 1, 7 UNION ALL
SELECT 59, 'Pint', 'pint', 'pt', 'pt', 1, 7 UNION ALL
SELECT 60, 'Shot', 'shot', 'jig', 'jig', 1, 7 UNION ALL
SELECT 61, 'Us Therm', 'US_therm', 'US therm', 'US_therm', 1, 19 UNION ALL
SELECT 62, 'Us Ton', 'US_ton', 'US ton', 'US_ton', 1, 4 UNION ALL
SELECT 63, 'Us Force Ton', 'US_force_ton', 'US force ton', 'US_force_ton', 1, 13 UNION ALL
SELECT 64, 'Volt Ampere', 'volt_ampere', 'VA', 'VA', 1, 15 UNION ALL
SELECT 65, 'Watt', 'watt', 'W', 'W', 1, 15 UNION ALL
SELECT 66, 'Conventional Watt 90', 'conventional_watt_90', 'W 90', 'W_90', 1, 15 UNION ALL
SELECT 67, 'Watt Hour', 'watt_hour', 'Wh', 'Wh', 1, 19 UNION ALL
SELECT 68, 'X Unit Cu', 'x_unit_Cu', 'Xu Cu', 'Xu_Cu', 1, 2 UNION ALL
SELECT 69, 'X Unit Mo', 'x_unit_Mo', 'Xu Mo', 'Xu_Mo', 1, 2 UNION ALL
SELECT 70, 'Year', 'year', 'a', 'a', 1, 3 UNION ALL
SELECT 71, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 72, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 73, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 74, 'Atomic Unit Of Force', 'atomic_unit_of_force', 'a u force', 'a_u_force', 1, 13 UNION ALL
SELECT 75, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 76, 'Electron Mass', 'electron_mass', 'm e', 'm_e', 1, 4 UNION ALL
SELECT 77, 'Atomic Unit Of Temperature', 'atomic_unit_of_temperature', 'a u temp', 'a_u_temp', 1, 5 UNION ALL
SELECT 78, 'Atomic Unit Of Time', 'atomic_unit_of_time', 'a u time', 'a_u_time', 1, 3 UNION ALL
SELECT 79, 'Acre', 'acre', 'acre', 'acre', 1, 6 UNION ALL
SELECT 80, 'Acre Foot', 'acre_foot', 'acre foot', 'acre_foot', 1, 7 UNION ALL
SELECT 81, 'Acre Foot', 'acre_foot', 'acre foot', 'acre_foot', 1, 7 UNION ALL
SELECT 82, 'Unified Atomic Mass Unit', 'unified_atomic_mass_unit', 'u', 'u', 1, 4 UNION ALL
SELECT 83, 'Angstrom', 'angstrom', 'Å', 'Å', 1, 2 UNION ALL
SELECT 84, 'Angstrom Star', 'angstrom_star', 'Å star', 'Å_star', 1, 2 UNION ALL
SELECT 85, 'Apothecary Dram', 'apothecary_dram', 'ap dr', 'ap_dr', 1, 4 UNION ALL
SELECT 86, 'Apothecary Pound', 'apothecary_pound', 'ap lb', 'ap_lb', 1, 4 UNION ALL
SELECT 87, 'Apothecary Ounce', 'apothecary_ounce', 'ap oz', 'ap_oz', 1, 4 UNION ALL
SELECT 88, 'Apothecary Dram', 'apothecary_dram', 'ap dr', 'ap_dr', 1, 4 UNION ALL
SELECT 89, 'Apothecary Ounce', 'apothecary_ounce', 'ap oz', 'ap_oz', 1, 4 UNION ALL
SELECT 90, 'Apothecary Pound', 'apothecary_pound', 'ap lb', 'ap_lb', 1, 4 UNION ALL
SELECT 91, 'Are', 'are', 'are', 'are', 1, 6 UNION ALL
SELECT 92, 'Astronomical Unit', 'astronomical_unit', 'au', 'au', 1, 2 UNION ALL
SELECT 93, 'Atmosphere Liter', 'atmosphere_liter', 'atm l', 'atm_l', 1, 19 UNION ALL
SELECT 94, 'Atmosphere Liter', 'atmosphere_liter', 'atm l', 'atm_l', 1, 19 UNION ALL
SELECT 95, 'Atomic Mass Constant', 'atomic_mass_constant', 'm u', 'm_u', 1, 4 UNION ALL
SELECT 96, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 97, 'Atomic Unit Of Force', 'atomic_unit_of_force', 'a u force', 'a_u_force', 1, 13 UNION ALL
SELECT 98, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 99, 'Electron Mass', 'electron_mass', 'm e', 'm_e', 1, 4 UNION ALL
SELECT 100, 'Atomic Unit Of Temperature', 'atomic_unit_of_temperature', 'a u temp', 'a_u_temp', 1, 5 UNION ALL
SELECT 101, 'Atomic Unit Of Time', 'atomic_unit_of_time', 'a u time', 'a_u_time', 1, 3 UNION ALL
SELECT 102, 'Astronomical Unit', 'astronomical_unit', 'au', 'au', 1, 2 UNION ALL
SELECT 103, 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 104, 'Ounce', 'ounce', 'oz', 'oz', 1, 4 UNION ALL
SELECT 105, 'Pound', 'pound', 'lb', 'lb', 1, 4 UNION ALL
SELECT 106, 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 107, 'Ounce', 'ounce', 'oz', 'oz', 1, 4 UNION ALL
SELECT 108, 'Pound', 'pound', 'lb', 'lb', 1, 4 UNION ALL
SELECT 109, 'Barn', 'barn', 'b', 'b', 1, 6 UNION ALL
SELECT 110, 'Bag', 'bag', 'bag', 'bag', 1, 4 UNION ALL
SELECT 111, 'Barn', 'barn', 'b', 'b', 1, 6 UNION ALL
SELECT 112, 'Barrel', 'barrel', 'bbl', 'bbl', 1, 7 UNION ALL
SELECT 113, 'Baud', 'baud', 'Bd', 'Bd', 1, 8 UNION ALL
SELECT 114, 'Barrel', 'barrel', 'bbl', 'bbl', 1, 7 UNION ALL
SELECT 115, 'Becquerel', 'becquerel', 'Bq', 'Bq', 1, 8 UNION ALL
SELECT 116, 'Beer Barrel', 'beer_barrel', 'beer bbl', 'beer_bbl', 1, 7 UNION ALL
SELECT 117, 'Beer Barrel', 'beer_barrel', 'beer bbl', 'beer_bbl', 1, 7 UNION ALL
SELECT 118, 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 119, 'Slinch', 'slinch', 'blob', 'blob', 1, 4 UNION ALL
SELECT 120, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 121, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 122, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 123, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 124, 'Boiler Horsepower', 'boiler_horsepower', 'boiler horsepower', 'boiler_horsepower', 1, 15 UNION ALL
SELECT 125, 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 126, 'Baud', 'baud', 'Bd', 'Bd', 1, 8 UNION ALL
SELECT 127, 'British Thermal Unit', 'british_thermal_unit', 'Btu', 'Btu', 1, 19 UNION ALL
SELECT 128, 'Bushel', 'bushel', 'bu', 'bu', 1, 7 UNION ALL
SELECT 129, 'Bushel', 'bushel', 'bu', 'bu', 1, 7 UNION ALL
SELECT 130, 'Speed Of Light', 'speed_of_light', 'c', 'c', 1, 10 UNION ALL
SELECT 131, 'Speed Of Light', 'speed_of_light', 'c', 'c', 1, 10 UNION ALL
SELECT 132, 'Cables Length', 'cables_length', 'cables length', 'cables_length', 1, 2 UNION ALL
SELECT 133, 'Calorie', 'calorie', 'cal', 'cal', 1, 19 UNION ALL
SELECT 134, 'Fifteen Degree Calorie', 'fifteen_degree_calorie', 'cal 15', 'cal_15', 1, 19 UNION ALL
SELECT 135, 'International Calorie', 'international_calorie', 'cal it', 'cal_it', 1, 19 UNION ALL
SELECT 136, 'Calorie', 'calorie', 'cal', 'cal', 1, 19 UNION ALL
SELECT 137, 'Calorie', 'calorie', 'cal', 'cal', 1, 19 UNION ALL
SELECT 138, 'Carat', 'carat', 'ct', 'ct', 1, 4 UNION ALL
SELECT 139, 'Cubic Centimeter', 'cubic_centimeter', 'cc', 'cc', 1, 7 UNION ALL
SELECT 140, 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 141, 'Centimeter', 'centimeter', 'cm', 'cm', 1, 2 UNION ALL
SELECT 142, 'Century', 'century', 'century', 'century', 1, 3 UNION ALL
SELECT 143, 'Century', 'century', 'century', 'century', 1, 3 UNION ALL
SELECT 144, 'Chain', 'chain', 'chain', 'chain', 1, 2 UNION ALL
SELECT 145, 'Cicero', 'cicero', 'cicero', 'cicero', 1, 2 UNION ALL
SELECT 146, 'Circular Mil', 'circular_mil', 'cmil', 'cmil', 1, 6 UNION ALL
SELECT 147, 'Classical Electron Radius', 'classical_electron_radius', 'r e', 'r_e', 1, 2 UNION ALL
SELECT 148, 'Circular Mil', 'circular_mil', 'cmil', 'cmil', 1, 6 UNION ALL
SELECT 149, 'Common Year', 'common_year', 'common year', 'common_year', 1, 3 UNION ALL
SELECT 150, 'Conventional Watt 90', 'conventional_watt_90', 'W 90', 'W_90', 1, 15 UNION ALL
SELECT 151, 'Cooling Tower Ton', 'cooling_tower_ton', 'cooling tower ton', 'cooling_tower_ton', 1, 15 UNION ALL
SELECT 152, 'Counts Per Second', 'counts_per_second', 'cps', 'cps', 1, 8 UNION ALL
SELECT 153, 'Cup', 'cup', 'cp', 'cp', 1, 7 UNION ALL
SELECT 154, 'Counts Per Second', 'counts_per_second', 'cps', 'cps', 1, 8 UNION ALL
SELECT 155, 'Css Pixel', 'css_pixel', 'px', 'px', 1, 2 UNION ALL
SELECT 156, 'Carat', 'carat', 'ct', 'ct', 1, 4 UNION ALL
SELECT 157, 'Cubic Foot', 'cubic_foot', 'cu ft', 'cu_ft', 1, 7 UNION ALL
SELECT 158, 'Cubic Inch', 'cubic_inch', 'cu in', 'cu_in', 1, 7 UNION ALL
SELECT 159, 'Cubic Yard', 'cubic_yard', 'cu yd', 'cu_yd', 1, 7 UNION ALL
SELECT 160, 'Cubic Centimeter', 'cubic_centimeter', 'cc', 'cc', 1, 7 UNION ALL
SELECT 161, 'Cubic Foot', 'cubic_foot', 'cu ft', 'cu_ft', 1, 7 UNION ALL
SELECT 162, 'Cubic Foot', 'cubic_foot', 'cu ft', 'cu_ft', 1, 7 UNION ALL
SELECT 163, 'Cubic Inch', 'cubic_inch', 'cu in', 'cu_in', 1, 7 UNION ALL
SELECT 164, 'Cubic Yard', 'cubic_yard', 'cu yd', 'cu_yd', 1, 7 UNION ALL
SELECT 165, 'Cup', 'cup', 'cp', 'cp', 1, 7 UNION ALL
SELECT 166, 'Curie', 'curie', 'Ci', 'Ci', 1, 8 UNION ALL
SELECT 167, 'Hundredweight', 'hundredweight', 'cwt', 'cwt', 1, 4 UNION ALL
SELECT 168, 'Day', 'day', 'd', 'd', 1, 3 UNION ALL
SELECT 169, 'Decibelwatt', 'decibelwatt', 'dBW', 'dBW', 1, 15 UNION ALL
SELECT 170, 'Decibelmilliwatt', 'decibelmilliwatt', 'dBm', 'dBm', 1, 15 UNION ALL
SELECT 171, 'Decibelmicrowatt', 'decibelmicrowatt', 'dBu', 'dBu', 1, 15 UNION ALL
SELECT 172, 'Lattice Spacing Of Si', 'lattice_spacing_of_Si', 'd 220', 'd_220', 1, 2 UNION ALL
SELECT 173, 'Dalton', 'dalton', 'Da', 'Da', 1, 4 UNION ALL
SELECT 174, 'Darcy', 'darcy', 'darcy', 'darcy', 1, 6 UNION ALL
SELECT 175, 'Day', 'day', 'd', 'd', 1, 3 UNION ALL
SELECT 176, 'Decibelmicrowatt', 'decibelmicrowatt', 'dBu', 'dBu', 1, 15 UNION ALL
SELECT 177, 'Decibelmilliwatt', 'decibelmilliwatt', 'dBm', 'dBm', 1, 15 UNION ALL
SELECT 178, 'Decibelwatt', 'decibelwatt', 'dBW', 'dBW', 1, 15 UNION ALL
SELECT 179, 'Decimeter', 'decimeter', 'dm', 'dm', 1, 2 UNION ALL
SELECT 180, 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 181, 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 182, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 183, 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 184, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 185, 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 186, 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 187, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 188, 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 189, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 190, 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 191, 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 192, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 193, 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 194, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 195, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 196, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 197, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 198, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 199, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 200, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 201, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 202, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 203, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 204, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 205, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 206, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 207, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 208, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 209, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 210, 'Dry Gallon', 'dry_gallon', 'dgal', 'dgal', 1, 7 UNION ALL
SELECT 211, 'Didot', 'didot', 'didot', 'didot', 1, 2 UNION ALL
SELECT 212, 'Dry Pint', 'dry_pint', 'dpi', 'dpi', 1, 7 UNION ALL
SELECT 213, 'Dry Quart', 'dry_quart', 'dqt', 'dqt', 1, 7 UNION ALL
SELECT 214, 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 215, 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 216, 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 217, 'Dry Barrel', 'dry_barrel', 'dry barrel', 'dry_barrel', 1, 7 UNION ALL
SELECT 218, 'Dry Gallon', 'dry_gallon', 'dgal', 'dgal', 1, 7 UNION ALL
SELECT 219, 'Dry Pint', 'dry_pint', 'dpi', 'dpi', 1, 7 UNION ALL
SELECT 220, 'Dry Quart', 'dry_quart', 'dqt', 'dqt', 1, 7 UNION ALL
SELECT 221, 'Pennyweight', 'pennyweight', 'dwt', 'dwt', 1, 4 UNION ALL
SELECT 222, 'Dyne', 'dyne', 'dyn', 'dyn', 1, 13 UNION ALL
SELECT 223, 'Dyne', 'dyne', 'dyn', 'dyn', 1, 13 UNION ALL
SELECT 224, 'Electron Volt', 'electron_volt', 'eV', 'eV', 1, 19 UNION ALL
SELECT 225, 'Electrical Horsepower', 'electrical_horsepower', 'electrical horsepower', 'electrical_horsepower', 1, 15 UNION ALL
SELECT 226, 'Electron Mass', 'electron_mass', 'm e', 'm_e', 1, 4 UNION ALL
SELECT 227, 'Electron Volt', 'electron_volt', 'eV', 'eV', 1, 19 UNION ALL
SELECT 228, 'Eon', 'eon', 'eon', 'eon', 1, 3 UNION ALL
SELECT 229, 'Erg', 'erg', 'erg', 'erg', 1, 19 UNION ALL
SELECT 230, 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 231, 'Fathom', 'fathom', 'fathom', 'fathom', 1, 2 UNION ALL
SELECT 232, 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 233, 'Femtometer', 'femtometer', 'fm', 'fm', 1, 2 UNION ALL
SELECT 234, 'Fermi', 'fermi', 'fm', 'fm', 1, 2 UNION ALL
SELECT 235, 'Fifteen Degree Calorie', 'fifteen_degree_calorie', 'cal 15', 'cal_15', 1, 19 UNION ALL
SELECT 236, 'Fifth', 'fifth', 'fifth', 'fifth', 1, 7 UNION ALL
SELECT 237, 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 238, 'Fluid Ounce', 'fluid_ounce', 'floz', 'floz', 1, 7 UNION ALL
SELECT 239, 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 240, 'Fluid Ounce', 'fluid_ounce', 'floz', 'floz', 1, 7 UNION ALL
SELECT 241, 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 242, 'Fermi', 'fermi', 'fm', 'fm', 1, 2 UNION ALL
SELECT 243, 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 244, 'Foot Per Second', 'foot_per_second', 'fps', 'fps', 1, 10 UNION ALL
SELECT 245, 'Foot Pound', 'foot_pound', 'ft lb', 'ft_lb', 1, 19 UNION ALL
SELECT 246, 'Foot Pound', 'foot_pound', 'ft lb', 'ft_lb', 1, 19 UNION ALL
SELECT 247, 'Force Gram', 'force_gram', 'gf', 'gf', 1, 13 UNION ALL
SELECT 248, 'Force Kilogram', 'force_kilogram', 'kgf', 'kgf', 1, 13 UNION ALL
SELECT 249, 'Force Long Ton', 'force_long_ton', 'force long ton', 'force_long_ton', 1, 13 UNION ALL
SELECT 250, 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 251, 'Force Ounce', 'force_ounce', 'ozf', 'ozf', 1, 13 UNION ALL
SELECT 252, 'Force Pound', 'force_pound', 'lbf', 'lbf', 1, 13 UNION ALL
SELECT 253, 'Force Ton', 'force_ton', 'force ton', 'force_ton', 1, 13 UNION ALL
SELECT 254, 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 255, 'Force Ton', 'force_ton', 'force ton', 'force_ton', 1, 13 UNION ALL
SELECT 256, 'Fortnight', 'fortnight', 'fortnight', 'fortnight', 1, 3 UNION ALL
SELECT 257, 'Foot Per Second', 'foot_per_second', 'fps', 'fps', 1, 10 UNION ALL
SELECT 258, 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 259, 'Foot Pound', 'foot_pound', 'ft lb', 'ft_lb', 1, 19 UNION ALL
SELECT 260, 'Furlong', 'furlong', 'fur', 'fur', 1, 2 UNION ALL
SELECT 261, 'Furlong', 'furlong', 'fur', 'fur', 1, 2 UNION ALL
SELECT 262, 'Gram', 'gram', 'g', 'g', 1, 4 UNION ALL
SELECT 263, 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 264, 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 265, 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 266, 'Gallon', 'gallon', 'gal', 'gal', 1, 7 UNION ALL
SELECT 267, 'Galileo', 'galileo', 'Gal', 'Gal', 1, 12 UNION ALL
SELECT 268, 'Gallon', 'gallon', 'gal', 'gal', 1, 7 UNION ALL
SELECT 269, 'Gamma Mass', 'gamma_mass', 'gamma mass', 'gamma_mass', 1, 4 UNION ALL
SELECT 270, 'Force Gram', 'force_gram', 'gf', 'gf', 1, 13 UNION ALL
SELECT 271, 'Gill', 'gill', 'gi', 'gi', 1, 7 UNION ALL
SELECT 272, 'Gill', 'gill', 'gi', 'gi', 1, 7 UNION ALL
SELECT 273, 'Grain', 'grain', 'gr', 'gr', 1, 4 UNION ALL
SELECT 274, 'Grain', 'grain', 'gr', 'gr', 1, 4 UNION ALL
SELECT 275, 'Gram', 'gram', 'g', 'g', 1, 4 UNION ALL
SELECT 276, 'Force Gram', 'force_gram', 'gf', 'gf', 1, 13 UNION ALL
SELECT 277, 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 278, 'Gregorian Year', 'gregorian_year', 'gregorian year', 'gregorian_year', 1, 3 UNION ALL
SELECT 279, 'Hour', 'hour', 'h', 'h', 1, 3 UNION ALL
SELECT 280, 'Hectare', 'hectare', 'ha', 'ha', 1, 6 UNION ALL
SELECT 281, 'Hand', 'hand', 'hand', 'hand', 1, 2 UNION ALL
SELECT 282, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 283, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 284, 'Hectare', 'hectare', 'ha', 'ha', 1, 6 UNION ALL
SELECT 285, 'Hertz', 'hertz', 'Hz', 'Hz', 1, 8 UNION ALL
SELECT 286, 'Hogshead', 'hogshead', 'hogshead', 'hogshead', 1, 7 UNION ALL
SELECT 287, 'Horsepower', 'horsepower', 'hp', 'hp', 1, 15 UNION ALL
SELECT 288, 'Hour', 'hour', 'h', 'h', 1, 3 UNION ALL
SELECT 289, 'Horsepower', 'horsepower', 'hp', 'hp', 1, 15 UNION ALL
SELECT 290, 'Hour', 'hour', 'h', 'h', 1, 3 UNION ALL
SELECT 291, 'Hundredweight', 'hundredweight', 'cwt', 'cwt', 1, 4 UNION ALL
SELECT 292, 'Horsepower', 'horsepower', 'hp', 'hp', 1, 15 UNION ALL
SELECT 293, 'Imperial Barrel', 'imperial_barrel', 'imperial bbl', 'imperial_bbl', 1, 7 UNION ALL
SELECT 294, 'Imperial Barrel', 'imperial_barrel', 'imperial bbl', 'imperial_bbl', 1, 7 UNION ALL
SELECT 295, 'Imperial Bushel', 'imperial_bushel', 'imperial bu', 'imperial_bu', 1, 7 UNION ALL
SELECT 296, 'Imperial Bushel', 'imperial_bushel', 'imperial bu', 'imperial_bu', 1, 7 UNION ALL
SELECT 297, 'Imperial Cup', 'imperial_cup', 'imperial cp', 'imperial_cp', 1, 7 UNION ALL
SELECT 298, 'Imperial Cup', 'imperial_cup', 'imperial cp', 'imperial_cp', 1, 7 UNION ALL
SELECT 299, 'Imperial Fluid Drachm', 'imperial_fluid_drachm', 'imperial fldr', 'imperial_fldr', 1, 7 UNION ALL
SELECT 300, 'Imperial Fluid Ounce', 'imperial_fluid_ounce', 'imperial floz', 'imperial_floz', 1, 7 UNION ALL
SELECT 301, 'Imperial Fluid Drachm', 'imperial_fluid_drachm', 'imperial fldr', 'imperial_fldr', 1, 7 UNION ALL
SELECT 302, 'Imperial Fluid Drachm', 'imperial_fluid_drachm', 'imperial fldr', 'imperial_fldr', 1, 7 UNION ALL
SELECT 303, 'Imperial Fluid Ounce', 'imperial_fluid_ounce', 'imperial floz', 'imperial_floz', 1, 7 UNION ALL
SELECT 304, 'Imperial Fluid Scruple', 'imperial_fluid_scruple', 'imperial fluid scruple', 'imperial_fluid_scruple', 1, 7 UNION ALL
SELECT 305, 'Imperial Gallon', 'imperial_gallon', 'imperial gal', 'imperial_gal', 1, 7 UNION ALL
SELECT 306, 'Imperial Gallon', 'imperial_gallon', 'imperial gal', 'imperial_gal', 1, 7 UNION ALL
SELECT 307, 'Imperial Gill', 'imperial_gill', 'imperial gi', 'imperial_gi', 1, 7 UNION ALL
SELECT 308, 'Imperial Gill', 'imperial_gill', 'imperial gi', 'imperial_gi', 1, 7 UNION ALL
SELECT 309, 'Imperial Minim', 'imperial_minim', 'imperial minim', 'imperial_minim', 1, 7 UNION ALL
SELECT 310, 'Imperial Peck', 'imperial_peck', 'imperial pk', 'imperial_pk', 1, 7 UNION ALL
SELECT 311, 'Imperial Pint', 'imperial_pint', 'imperial pt', 'imperial_pt', 1, 7 UNION ALL
SELECT 312, 'Imperial Peck', 'imperial_peck', 'imperial pk', 'imperial_pk', 1, 7 UNION ALL
SELECT 313, 'Imperial Pint', 'imperial_pint', 'imperial pt', 'imperial_pt', 1, 7 UNION ALL
SELECT 314, 'Imperial Quart', 'imperial_quart', 'imperial qt', 'imperial_qt', 1, 7 UNION ALL
SELECT 315, 'Imperial Quart', 'imperial_quart', 'imperial qt', 'imperial_qt', 1, 7 UNION ALL
SELECT 316, 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 317, 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 318, 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 319, 'International British Thermal Unit', 'international_british_thermal_unit', 'Btu it', 'Btu_it', 1, 19 UNION ALL
SELECT 320, 'International Calorie', 'international_calorie', 'cal it', 'cal_it', 1, 19 UNION ALL
SELECT 321, 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 322, 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 323, 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 324, 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 325, 'Knot', 'knot', 'kt', 'kt', 1, 10 UNION ALL
SELECT 326, 'Mile', 'mile', 'mi', 'mi', 1, 2 UNION ALL
SELECT 327, 'International Calorie', 'international_calorie', 'cal it', 'cal_it', 1, 19 UNION ALL
SELECT 328, 'Yard', 'yard', 'yd', 'yd', 1, 2 UNION ALL
SELECT 329, 'Shot', 'shot', 'jig', 'jig', 1, 7 UNION ALL
SELECT 330, 'Joule', 'joule', 'J', 'J', 1, 19 UNION ALL
SELECT 331, 'Year', 'year', 'a', 'a', 1, 3 UNION ALL
SELECT 332, 'Carat', 'carat', 'ct', 'ct', 1, 4 UNION ALL
SELECT 333, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 334, 'Force Kilogram', 'force_kilogram', 'kgf', 'kgf', 1, 13 UNION ALL
SELECT 335, 'Kilogram', 'kilogram', 'kg', 'kg', 1, 4 UNION ALL
SELECT 336, 'Force Kilogram', 'force_kilogram', 'kgf', 'kgf', 1, 13 UNION ALL
SELECT 337, 'Kilometer', 'kilometer', 'km', 'km', 1, 2 UNION ALL
SELECT 338, 'Kilometer Per Hour', 'kilometer_per_hour', 'kph', 'kph', 1, 10 UNION ALL
SELECT 339, 'Kilometer Per Second', 'kilometer_per_second', 'kmps', 'kmps', 1, 10 UNION ALL
SELECT 340, 'Kip', 'kip', 'kip', 'kip', 1, 13 UNION ALL
SELECT 341, 'Knot', 'knot', 'kt', 'kt', 1, 10 UNION ALL
SELECT 342, 'Knot', 'knot', 'kt', 'kt', 1, 10 UNION ALL
SELECT 343, 'Kilometer Per Hour', 'kilometer_per_hour', 'kph', 'kph', 1, 10 UNION ALL
SELECT 344, 'Kilometer Per Second', 'kilometer_per_second', 'kps', 'kps', 1, 10 UNION ALL
SELECT 345, 'Knot', 'knot', 'kt', 'kt', 1, 10 UNION ALL
SELECT 346, 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 347, 'Lambda', 'lambda', 'λ', 'λ', 1, 7 UNION ALL
SELECT 348, 'Lattice Spacing Of Si', 'lattice_spacing_of_Si', 'd 220', 'd_220', 1, 2 UNION ALL
SELECT 349, 'Pound', 'pound', 'lb', 'lb', 1, 4 UNION ALL
SELECT 350, 'Force Pound', 'force_pound', 'lbf', 'lbf', 1, 13 UNION ALL
SELECT 351, 'Troy Pound', 'troy_pound', 'tlb', 'tlb', 1, 4 UNION ALL
SELECT 352, 'League', 'league', 'league', 'league', 1, 2 UNION ALL
SELECT 353, 'Leap Year', 'leap_year', 'leap year', 'leap_year', 1, 3 UNION ALL
SELECT 354, 'Link', 'link', 'li', 'li', 1, 2 UNION ALL
SELECT 355, 'Light Year', 'light_year', 'ly', 'ly', 1, 2 UNION ALL
SELECT 356, 'Light Year', 'light_year', 'ly', 'ly', 1, 2 UNION ALL
SELECT 357, 'Link', 'link', 'li', 'li', 1, 2 UNION ALL
SELECT 358, 'Cup', 'cup', 'cp', 'cp', 1, 7 UNION ALL
SELECT 359, 'Gallon', 'gallon', 'gal', 'gal', 1, 7 UNION ALL
SELECT 360, 'Gill', 'gill', 'gi', 'gi', 1, 7 UNION ALL
SELECT 361, 'Pint', 'pint', 'pt', 'pt', 1, 7 UNION ALL
SELECT 362, 'Quart', 'quart', 'qt', 'qt', 1, 7 UNION ALL
SELECT 363, 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 364, 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 365, 'Long Hundredweight', 'long_hundredweight', 'long hundredweight', 'long_hundredweight', 1, 4 UNION ALL
SELECT 366, 'Long Ton', 'long_ton', 'long ton', 'long_ton', 1, 4 UNION ALL
SELECT 367, 'Force Long Ton', 'force_long_ton', 'force long ton', 'force_long_ton', 1, 13 UNION ALL
SELECT 368, 'Synodic Month', 'synodic_month', 'synodic month', 'synodic_month', 1, 3 UNION ALL
SELECT 369, 'Light Year', 'light_year', 'ly', 'ly', 1, 2 UNION ALL
SELECT 370, 'Meter', 'meter', 'm', 'm', 1, 2 UNION ALL
SELECT 371, 'Electron Mass', 'electron_mass', 'm e', 'm_e', 1, 4 UNION ALL
SELECT 372, 'Neutron Mass', 'neutron_mass', 'm n', 'm_n', 1, 4 UNION ALL
SELECT 373, 'Proton Mass', 'proton_mass', 'm p', 'm_p', 1, 4 UNION ALL
SELECT 374, 'Atomic Mass Constant', 'atomic_mass_constant', 'm u', 'm_u', 1, 4 UNION ALL
SELECT 375, 'Meter', 'meter', 'm', 'm', 1, 2 UNION ALL
SELECT 376, 'Meter Per Second', 'meter_per_second', 'mps', 'mps', 1, 10 UNION ALL
SELECT 377, 'Meter', 'meter', 'm', 'm', 1, 2 UNION ALL
SELECT 378, 'Metric Horsepower', 'metric_horsepower', 'metric horsepower', 'metric_horsepower', 1, 15 UNION ALL
SELECT 379, 'Metric Ton', 'metric_ton', 't', 't', 1, 4 UNION ALL
SELECT 380, 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 381, 'Mile', 'mile', 'mi', 'mi', 1, 2 UNION ALL
SELECT 382, 'Microgram', 'microgram', 'µg', 'µg', 1, 4 UNION ALL
SELECT 383, 'Microliter', 'microliter', 'µl', 'µl', 1, 7 UNION ALL
SELECT 384, 'Micrometer', 'micrometer', 'µm', 'µm', 1, 2 UNION ALL
SELECT 385, 'Micron', 'micron', 'µ', 'µ', 1, 2 UNION ALL
SELECT 386, 'Thou', 'thou', 'th', 'th', 1, 2 UNION ALL
SELECT 387, 'Mile', 'mile', 'mi', 'mi', 1, 2 UNION ALL
SELECT 388, 'Mile Per Hour', 'mile_per_hour', 'mph', 'mph', 1, 10 UNION ALL
SELECT 389, 'Millennium', 'millennium', 'millennium', 'millennium', 1, 3 UNION ALL
SELECT 390, 'Millennium', 'millennium', 'millennium', 'millennium', 1, 3 UNION ALL
SELECT 391, 'Milligram', 'milligram', 'mg', 'mg', 1, 4 UNION ALL
SELECT 392, 'Millimeter', 'millimeter', 'mm', 'mm', 1, 2 UNION ALL
SELECT 393, 'Minute', 'minute', 'min', 'min', 1, 3 UNION ALL
SELECT 394, 'Minim', 'minim', 'minim', 'minim', 1, 7 UNION ALL
SELECT 395, 'Minute', 'minute', 'min', 'min', 1, 3 UNION ALL
SELECT 396, 'Month', 'month', 'month', 'month', 1, 3 UNION ALL
SELECT 397, 'Mile Per Hour', 'mile_per_hour', 'mph', 'mph', 1, 10 UNION ALL
SELECT 398, 'Meter Per Second', 'meter_per_second', 'mps', 'mps', 1, 10 UNION ALL
SELECT 399, 'Nautical Mile', 'nautical_mile', 'nmi', 'nmi', 1, 2 UNION ALL
SELECT 400, 'Neutron Mass', 'neutron_mass', 'm n', 'm_n', 1, 4 UNION ALL
SELECT 401, 'Newton', 'newton', 'N', 'N', 1, 13 UNION ALL
SELECT 402, 'Nautical Mile', 'nautical_mile', 'nmi', 'nmi', 1, 2 UNION ALL
SELECT 403, 'Oil Barrel', 'oil_barrel', 'oil bbl', 'oil_bbl', 1, 7 UNION ALL
SELECT 404, 'Oil Barrel', 'oil_barrel', 'oil bbl', 'oil_bbl', 1, 7 UNION ALL
SELECT 405, 'Ounce', 'ounce', 'oz', 'oz', 1, 4 UNION ALL
SELECT 406, 'Force Ounce', 'force_ounce', 'ozf', 'ozf', 1, 13 UNION ALL
SELECT 407, 'Ounce', 'ounce', 'oz', 'oz', 1, 4 UNION ALL
SELECT 408, 'Force Ounce', 'force_ounce', 'ozf', 'ozf', 1, 13 UNION ALL
SELECT 409, 'Troy Ounce', 'troy_ounce', 'toz', 'toz', 1, 4 UNION ALL
SELECT 410, 'Parsec', 'parsec', 'pc', 'pc', 1, 2 UNION ALL
SELECT 411, 'Parsec', 'parsec', 'pc', 'pc', 1, 2 UNION ALL
SELECT 412, 'Poundal', 'poundal', 'pdl', 'pdl', 1, 13 UNION ALL
SELECT 413, 'Peck', 'peck', 'pk', 'pk', 1, 7 UNION ALL
SELECT 414, 'Pennyweight', 'pennyweight', 'dwt', 'dwt', 1, 4 UNION ALL
SELECT 415, 'Rod', 'rod', 'rd', 'rd', 1, 2 UNION ALL
SELECT 416, 'Pica', 'pica', 'pica', 'pica', 1, 2 UNION ALL
SELECT 417, 'Pint', 'pint', 'pt', 'pt', 1, 7 UNION ALL
SELECT 418, 'Peck', 'peck', 'pk', 'pk', 1, 7 UNION ALL
SELECT 419, 'Planck Length', 'planck_length', 'planck length', 'planck_length', 1, 2 UNION ALL
SELECT 420, 'Planck Mass', 'planck_mass', 'planck mass', 'planck_mass', 1, 4 UNION ALL
SELECT 421, 'Planck Temperature', 'planck_temperature', 'planck temperature', 'planck_temperature', 1, 5 UNION ALL
SELECT 422, 'Planck Time', 'planck_time', 'planck time', 'planck_time', 1, 3 UNION ALL
SELECT 423, 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 424, 'Rod', 'rod', 'rd', 'rd', 1, 2 UNION ALL
SELECT 425, 'Force Kilogram', 'force_kilogram', 'kgf', 'kgf', 1, 13 UNION ALL
SELECT 426, 'Pound', 'pound', 'lb', 'lb', 1, 4 UNION ALL
SELECT 427, 'Force Pound', 'force_pound', 'lbf', 'lbf', 1, 13 UNION ALL
SELECT 428, 'Poundal', 'poundal', 'pdl', 'pdl', 1, 13 UNION ALL
SELECT 429, 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 430, 'Pica', 'pica', 'pica', 'pica', 1, 2 UNION ALL
SELECT 431, 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 432, 'Proton Mass', 'proton_mass', 'm p', 'm_p', 1, 4 UNION ALL
SELECT 433, 'Pint', 'pint', 'pt', 'pt', 1, 7 UNION ALL
SELECT 434, 'Css Pixel', 'css_pixel', 'px', 'px', 1, 2 UNION ALL
SELECT 435, 'Quart', 'quart', 'qt', 'qt', 1, 7 UNION ALL
SELECT 436, 'Quadrillion Btu', 'quadrillion_Btu', 'quad', 'quad', 1, 19 UNION ALL
SELECT 437, 'Quadrillion Btu', 'quadrillion_Btu', 'quad', 'quad', 1, 19 UNION ALL
SELECT 438, 'Quart', 'quart', 'qt', 'qt', 1, 7 UNION ALL
SELECT 439, 'Quarter', 'quarter', 'quarter', 'quarter', 1, 4 UNION ALL
SELECT 440, 'Classical Electron Radius', 'classical_electron_radius', 'r e', 'r_e', 1, 2 UNION ALL
SELECT 441, 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 442, 'Rod', 'rod', 'rd', 'rd', 1, 2 UNION ALL
SELECT 443, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 444, 'Refrigeration Ton', 'refrigeration_ton', 'refrigeration ton', 'refrigeration_ton', 1, 15 UNION ALL
SELECT 445, 'Revolutions Per Minute', 'revolutions_per_minute', 'rpm', 'rpm', 1, 8 UNION ALL
SELECT 446, 'Revolutions Per Second', 'revolutions_per_second', 'rps', 'rps', 1, 8 UNION ALL
SELECT 447, 'Rhe', 'rhe', 'rhe', 'rhe', 1, 21 UNION ALL
SELECT 448, 'Rod', 'rod', 'rd', 'rd', 1, 2 UNION ALL
SELECT 449, 'Revolutions Per Minute', 'revolutions_per_minute', 'rpm', 'rpm', 1, 8 UNION ALL
SELECT 450, 'Revolutions Per Second', 'revolutions_per_second', 'rps', 'rps', 1, 8 UNION ALL
SELECT 451, 'Rutherford', 'rutherford', 'Rd', 'Rd', 1, 8 UNION ALL
SELECT 452, 'Rydberg', 'rydberg', 'Ry', 'Ry', 1, 19 UNION ALL
SELECT 453, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 454, 'Second', 'second', 's', 's', 1, 3 UNION ALL
SELECT 455, 'Scaled Point', 'scaled_point', 'scaled point', 'scaled_point', 1, 2 UNION ALL
SELECT 456, 'Scruple', 'scruple', 'scruple', 'scruple', 1, 4 UNION ALL
SELECT 457, 'Second', 'second', 's', 's', 1, 3 UNION ALL
SELECT 458, 'Second', 'second', 's', 's', 1, 3 UNION ALL
SELECT 459, 'Square Survey Mile', 'square_survey_mile', 'square survey mile', 'square_survey_mile', 1, 6 UNION ALL
SELECT 460, 'Survey Foot', 'survey_foot', 'sft', 'sft', 1, 2 UNION ALL
SELECT 461, 'Shake', 'shake', 'shake', 'shake', 1, 3 UNION ALL
SELECT 462, 'Hundredweight', 'hundredweight', 'cwt', 'cwt', 1, 4 UNION ALL
SELECT 463, 'Ton', 'ton', 'ton', 'ton', 1, 4 UNION ALL
SELECT 464, 'Force Ton', 'force_ton', 'force ton', 'force_ton', 1, 13 UNION ALL
SELECT 465, 'Shot', 'shot', 'jig', 'jig', 1, 7 UNION ALL
SELECT 466, 'Sidereal Day', 'sidereal_day', 'sidereal day', 'sidereal_day', 1, 3 UNION ALL
SELECT 467, 'Sidereal Month', 'sidereal_month', 'sidereal month', 'sidereal_month', 1, 3 UNION ALL
SELECT 468, 'Sidereal Year', 'sidereal_year', 'sidereal year', 'sidereal_year', 1, 3 UNION ALL
SELECT 469, 'Thomson Cross Section', 'thomson_cross_section', 'σ e', 'σ_e', 1, 6 UNION ALL
SELECT 470, 'Slinch', 'slinch', 'blob', 'blob', 1, 4 UNION ALL
SELECT 471, 'Standard Liter Per Minute', 'standard_liter_per_minute', 'slpm', 'slpm', 1, 15 UNION ALL
SELECT 472, 'Standard Liter Per Minute', 'standard_liter_per_minute', 'slpm', 'slpm', 1, 15 UNION ALL
SELECT 473, 'Slug', 'slug', 'slug', 'slug', 1, 4 UNION ALL
SELECT 474, 'Slinch', 'slinch', 'blob', 'blob', 1, 4 UNION ALL
SELECT 475, 'Survey Mile', 'survey_mile', 'smi', 'smi', 1, 2 UNION ALL
SELECT 476, 'Speed Of Light', 'speed_of_light', 'c', 'c', 1, 10 UNION ALL
SELECT 477, 'Square Foot', 'square_foot', 'sq ft', 'sq_ft', 1, 6 UNION ALL
SELECT 478, 'Square Inch', 'square_inch', 'sq in', 'sq_in', 1, 6 UNION ALL
SELECT 479, 'Square Mile', 'square_mile', 'sq mi', 'sq_mi', 1, 6 UNION ALL
SELECT 480, 'Square Rod', 'square_rod', 'sq rod', 'sq_rod', 1, 6 UNION ALL
SELECT 481, 'Square Rod', 'square_rod', 'sq rod', 'sq_rod', 1, 6 UNION ALL
SELECT 482, 'Square Rod', 'square_rod', 'sq rod', 'sq_rod', 1, 6 UNION ALL
SELECT 483, 'Square Yard', 'square_yard', 'sq yd', 'sq_yd', 1, 6 UNION ALL
SELECT 484, 'Square Foot', 'square_foot', 'sq ft', 'sq_ft', 1, 6 UNION ALL
SELECT 485, 'Square Foot', 'square_foot', 'sq ft', 'sq_ft', 1, 6 UNION ALL
SELECT 486, 'Square Inch', 'square_inch', 'sq in', 'sq_in', 1, 6 UNION ALL
SELECT 487, 'Square Inch', 'square_inch', 'sq in', 'sq_in', 1, 6 UNION ALL
SELECT 488, 'Square League', 'square_league', 'square league', 'square_league', 1, 6 UNION ALL
SELECT 489, 'Square Mile', 'square_mile', 'sq mi', 'sq_mi', 1, 6 UNION ALL
SELECT 490, 'Square Rod', 'square_rod', 'sq rod', 'sq_rod', 1, 6 UNION ALL
SELECT 491, 'Square Survey Mile', 'square_survey_mile', 'square survey mile', 'square_survey_mile', 1, 6 UNION ALL
SELECT 492, 'Square Yard', 'square_yard', 'sq yd', 'sq_yd', 1, 6 UNION ALL
SELECT 493, 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 494, 'Standard Liter Per Minute', 'standard_liter_per_minute', 'slpm', 'slpm', 1, 15 UNION ALL
SELECT 495, 'Statfarad', 'statfarad', 'statF', 'statF', 1, 2 UNION ALL
SELECT 496, 'Statfarad', 'statfarad', 'statF', 'statF', 1, 2 UNION ALL
SELECT 497, 'Statmho', 'statmho', 'statmho', 'statmho', 1, 10 UNION ALL
SELECT 498, 'Stere', 'stere', 'stere', 'stere', 1, 7 UNION ALL
SELECT 499, 'Stone', 'stone', 'stone', 'stone', 1, 4 UNION ALL
SELECT 500, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 501, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 502, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 503, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 504, 'Survey Foot', 'survey_foot', 'sft', 'sft', 1, 2 UNION ALL
SELECT 505, 'Link', 'link', 'li', 'li', 1, 2 UNION ALL
SELECT 506, 'Survey Mile', 'survey_mile', 'smi', 'smi', 1, 2 UNION ALL
SELECT 507, 'Sverdrup', 'sverdrup', 'sv', 'sv', 1, 11 UNION ALL
SELECT 508, 'Svedberg', 'svedberg', 'svedberg', 'svedberg', 1, 3 UNION ALL
SELECT 509, 'Sverdrup', 'sverdrup', 'sv', 'sv', 1, 11 UNION ALL
SELECT 510, 'Synodic Month', 'synodic_month', 'synodic month', 'synodic_month', 1, 3 UNION ALL
SELECT 511, 'Metric Ton', 'metric_ton', 't', 't', 1, 4 UNION ALL
SELECT 512, 'Ton Tnt', 'ton_TNT', 'tTNT', 'tTNT', 1, 19 UNION ALL
SELECT 513, 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 514, 'Tablespoon', 'tablespoon', 'tbsp', 'tbsp', 1, 7 UNION ALL
SELECT 515, 'Tablespoon', 'tablespoon', 'tbsp', 'tbsp', 1, 7 UNION ALL
SELECT 516, 'Teaspoon', 'teaspoon', 'tsp', 'tsp', 1, 7 UNION ALL
SELECT 517, 'Tex Cicero', 'tex_cicero', 'tex cicero', 'tex_cicero', 1, 2 UNION ALL
SELECT 518, 'Tex Didot', 'tex_didot', 'tex didot', 'tex_didot', 1, 2 UNION ALL
SELECT 519, 'Tex Pica', 'tex_pica', 'tex pica', 'tex_pica', 1, 2 UNION ALL
SELECT 520, 'Tex Point', 'tex_point', 'tex point', 'tex_point', 1, 2 UNION ALL
SELECT 521, 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 522, 'Thou', 'thou', 'th', 'th', 1, 2 UNION ALL
SELECT 523, 'Therm', 'therm', 'thm', 'thm', 1, 19 UNION ALL
SELECT 524, 'Thermochemical British Thermal Unit', 'thermochemical_british_thermal_unit', 'Btu th', 'Btu_th', 1, 19 UNION ALL
SELECT 525, 'Calorie', 'calorie', 'cal', 'cal', 1, 19 UNION ALL
SELECT 526, 'Therm', 'therm', 'thm', 'thm', 1, 19 UNION ALL
SELECT 527, 'Thomson Cross Section', 'thomson_cross_section', 'σ e', 'σ_e', 1, 6 UNION ALL
SELECT 528, 'Thou', 'thou', 'th', 'th', 1, 2 UNION ALL
SELECT 529, 'Troy Pound', 'troy_pound', 'tlb', 'tlb', 1, 4 UNION ALL
SELECT 530, 'Tonne Of Oil Equivalent', 'tonne_of_oil_equivalent', 'toe', 'toe', 1, 19 UNION ALL
SELECT 531, 'Ton', 'ton', 'ton', 'ton', 1, 4 UNION ALL
SELECT 532, 'Ton Tnt', 'ton_TNT', 'tTNT', 'tTNT', 1, 19 UNION ALL
SELECT 533, 'Force Ton', 'force_ton', 'force ton', 'force_ton', 1, 13 UNION ALL
SELECT 534, 'Refrigeration Ton', 'refrigeration_ton', 'refrigeration ton', 'refrigeration_ton', 1, 15 UNION ALL
SELECT 535, 'Metric Ton', 'metric_ton', 't', 't', 1, 4 UNION ALL
SELECT 536, 'Tonne Of Oil Equivalent', 'tonne_of_oil_equivalent', 'toe', 'toe', 1, 19 UNION ALL
SELECT 537, 'Troy Ounce', 'troy_ounce', 'toz', 'toz', 1, 4 UNION ALL
SELECT 538, 'Tropical Month', 'tropical_month', 'tropical month', 'tropical_month', 1, 3 UNION ALL
SELECT 539, 'Tropical Year', 'tropical_year', 'tropical year', 'tropical_year', 1, 3 UNION ALL
SELECT 540, 'Troy Ounce', 'troy_ounce', 'toz', 'toz', 1, 4 UNION ALL
SELECT 541, 'Troy Pound', 'troy_pound', 'tlb', 'tlb', 1, 4 UNION ALL
SELECT 542, 'Teaspoon', 'teaspoon', 'tsp', 'tsp', 1, 7 UNION ALL
SELECT 543, 'Unified Atomic Mass Unit', 'unified_atomic_mass_unit', 'u', 'u', 1, 4 UNION ALL
SELECT 544, 'Unified Atomic Mass Unit', 'unified_atomic_mass_unit', 'u', 'u', 1, 4 UNION ALL
SELECT 545, 'Survey Mile', 'survey_mile', 'smi', 'smi', 1, 2 UNION ALL
SELECT 546, 'Volt Ampere', 'volt_ampere', 'VA', 'VA', 1, 15 UNION ALL
SELECT 547, 'Watt', 'watt', 'W', 'W', 1, 15 UNION ALL
SELECT 548, 'Watt Hour', 'watt_hour', 'Wh', 'Wh', 1, 19 UNION ALL
SELECT 549, 'Watt Hour', 'watt_hour', 'Wh', 'Wh', 1, 19 UNION ALL
SELECT 550, 'Week', 'week', 'week', 'week', 1, 3 UNION ALL
SELECT 551, 'X Unit Cu', 'x_unit_Cu', 'Xu Cu', 'Xu_Cu', 1, 2 UNION ALL
SELECT 552, 'X Unit Mo', 'x_unit_Mo', 'Xu Mo', 'Xu_Mo', 1, 2 UNION ALL
SELECT 553, 'Yard', 'yard', 'yd', 'yd', 1, 2 UNION ALL
SELECT 554, 'Yard', 'yard', 'yd', 'yd', 1, 2 UNION ALL
SELECT 555, 'Year', 'year', 'a', 'a', 1, 3 UNION ALL
SELECT 556, 'Year', 'year', 'a', 'a', 1, 3 UNION ALL
SELECT 557, 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 558, 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 559, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 560, 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 561, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 562, 'Micron', 'micron', 'µ', 'µ', 1, 2 UNION ALL
SELECT 563, 'Angstrom', 'angstrom', 'Å', 'Å', 1, 2 UNION ALL
SELECT 564, 'Angstrom Star', 'angstrom_star', 'Å star', 'Å_star', 1, 2 UNION ALL
SELECT 565, 'Angstrom', 'angstrom', 'Å', 'Å', 1, 2 UNION ALL
SELECT 566, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 567, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 568, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 569, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 570, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 571, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 572, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 573, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 574, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 575, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 576, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 577, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 578, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 579, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 580, 'Lambda', 'lambda', 'λ', 'λ', 1, 7 UNION ALL
SELECT 581, 'Micron', 'micron', 'µ', 'µ', 1, 2 UNION ALL
SELECT 582, 'Thomson Cross Section', 'thomson_cross_section', 'σ e', 'σ_e', 1, 6 UNION ALL
SELECT 583, 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 584, 'Angstrom', 'angstrom', 'Å', 'Å', 1, 2 UNION ALL
SELECT 585, 'Grams / Tonne', 'gram / tonne', 'g/t', 'g/t', 0, 23 UNION ALL
SELECT 586, 'Grams / Kilotonne', 'gram / kilotonne', 'g/kt', 'g/kt', 0, 23 UNION ALL
SELECT 587, 'Kilograms / Tonne', 'kilogram / tonne', 'kg/t', 'kg/t', 0, 23
WHERE NOT EXISTS (SELECT 1 FROM `uoms`)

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
