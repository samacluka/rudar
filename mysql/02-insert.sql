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
INSERT INTO `uoms` (`id`, `name`, `pint_name`, `symbol`, `pint_symbol`, `from_pint`, `dimension_id`)
SELECT 1, 'Void', 'void', 'N/A', NULL, 1, 1 UNION ALL
SELECT 2, 'Percentage', 'percentage', '%', '%', 1, 1 UNION ALL
SELECT 3, 'Board Foot', 'board_foot', 'FBM', 'FBM', 1, 7 UNION ALL
SELECT 4, 'British Thermal Unit', 'british_thermal_unit', 'Btu', 'Btu', 1, 19 UNION ALL
SELECT 5, 'Baud', 'baud', 'Bd', 'Bd', 1, 8 UNION ALL
SELECT 6, 'Becquerel', 'becquerel', 'Bq', 'Bq', 1, 8 UNION ALL
SELECT 7, 'International British Thermal Unit', 'international_british_thermal_unit', 'Btu it', 'Btu_it', 1, 19 UNION ALL
SELECT 8, 'Thermochemical British Thermal Unit', 'thermochemical_british_thermal_unit', 'Btu th', 'Btu_th', 1, 19 UNION ALL
SELECT 9, 'Curie', 'curie', 'Ci', 'Ci', 1, 8 UNION ALL
SELECT 10, 'Dalton', 'dalton', 'Da', 'Da', 1, 4 UNION ALL
SELECT 11, 'Therm', 'therm', 'thm', 'thm', 1, 19 UNION ALL
SELECT 12, 'Hartree', 'hartree', 'E h', 'E_h', 1, 19 UNION ALL
SELECT 13, 'Galileo', 'galileo', 'Gal', 'Gal', 1, 12 UNION ALL
SELECT 14, 'Hertz', 'hertz', 'Hz', 'Hz', 1, 8 UNION ALL
SELECT 15, 'Joule', 'joule', 'J', 'J', 1, 19 UNION ALL
SELECT 16, 'Kelvin', 'kelvin', 'K', 'K', 1, 5 UNION ALL
SELECT 17, 'Kilometer Per Hour', 'kilometer_per_hour', 'kph', 'kph', 1, 10 UNION ALL
SELECT 18, 'Liter', 'liter', 'l', 'l', 1, 7 UNION ALL
SELECT 19, 'Mile Per Hour', 'mile_per_hour', 'mph', 'mph', 1, 10 UNION ALL
SELECT 20, 'Newton', 'newton', 'N', 'N', 1, 13 UNION ALL
SELECT 21, 'Rutherford', 'rutherford', 'Rd', 'Rd', 1, 8 UNION ALL
SELECT 22, 'Rydberg', 'rydberg', 'Ry', 'Ry', 1, 19 UNION ALL
SELECT 23, 'Imperial Barrel', 'imperial_barrel', 'imperial bbl', 'imperial_bbl', 1, 7 UNION ALL
SELECT 24, 'Imperial Bushel', 'imperial_bushel', 'imperial bu', 'imperial_bu', 1, 7 UNION ALL
SELECT 25, 'Imperial Cup', 'imperial_cup', 'imperial cp', 'imperial_cp', 1, 7 UNION ALL
SELECT 26, 'Uk Hundredweight', 'UK_hundredweight', 'UK cwt', 'UK_cwt', 1, 4 UNION ALL
SELECT 27, 'Imperial Fluid Ounce', 'imperial_fluid_ounce', 'imperial floz', 'imperial_floz', 1, 7 UNION ALL
SELECT 28, 'Uk Force Ton', 'UK_force_ton', 'UK force ton', 'UK_force_ton', 1, 13 UNION ALL
SELECT 29, 'Imperial Gallon', 'imperial_gallon', 'imperial gal', 'imperial_gal', 1, 7 UNION ALL
SELECT 30, 'Imperial Gill', 'imperial_gill', 'imperial gi', 'imperial_gi', 1, 7 UNION ALL
SELECT 31, 'Horsepower', 'horsepower', 'hp', 'hp', 1, 15 UNION ALL
SELECT 32, 'Imperial Pint', 'imperial_pint', 'imperial pt', 'imperial_pt', 1, 7 UNION ALL
SELECT 33, 'Imperial Peck', 'imperial_peck', 'imperial pk', 'imperial_pk', 1, 7 UNION ALL
SELECT 34, 'Imperial Quart', 'imperial_quart', 'imperial qt', 'imperial_qt', 1, 7 UNION ALL
SELECT 35, 'Uk Ton', 'UK_ton', 'UK ton', 'UK_ton', 1, 4 UNION ALL
SELECT 36, 'Us Hundredweight', 'US_hundredweight', 'US cwt', 'US_cwt', 1, 4 UNION ALL
SELECT 37, 'Dry Barrel', 'dry_barrel', 'dry barrel', 'dry_barrel', 1, 7 UNION ALL
SELECT 38, 'Dry Gallon', 'dry_gallon', 'dgal', 'dgal', 1, 7 UNION ALL
SELECT 39, 'Dry Pint', 'dry_pint', 'dpi', 'dpi', 1, 7 UNION ALL
SELECT 40, 'Dry Quart', 'dry_quart', 'dqt', 'dqt', 1, 7 UNION ALL
SELECT 41, 'Fluid Dram', 'fluid_dram', 'fldr', 'fldr', 1, 7 UNION ALL
SELECT 42, 'Fluid Ounce', 'fluid_ounce', 'floz', 'floz', 1, 7 UNION ALL
SELECT 43, 'Us Force Ton', 'US_force_ton', 'US force ton', 'US_force_ton', 1, 13 UNION ALL
SELECT 44, 'Cup', 'cup', 'cp', 'cp', 1, 7 UNION ALL
SELECT 45, 'Fifth', 'fifth', 'fifth', 'fifth', 1, 7 UNION ALL
SELECT 46, 'Gallon', 'gallon', 'gal', 'gal', 1, 7 UNION ALL
SELECT 47, 'Gill', 'gill', 'gi', 'gi', 1, 7 UNION ALL
SELECT 48, 'Quart', 'quart', 'qt', 'qt', 1, 7 UNION ALL
SELECT 49, 'Pint', 'pint', 'pt', 'pt', 1, 7 UNION ALL
SELECT 50, 'Shot', 'shot', 'jig', 'jig', 1, 7 UNION ALL
SELECT 51, 'Us Therm', 'US_therm', 'US therm', 'US_therm', 1, 19 UNION ALL
SELECT 52, 'Us Ton', 'US_ton', 'US ton', 'US_ton', 1, 4 UNION ALL
SELECT 53, 'Volt Ampere', 'volt_ampere', 'VA', 'VA', 1, 15 UNION ALL
SELECT 54, 'Watt', 'watt', 'W', 'W', 1, 15 UNION ALL
SELECT 55, 'Conventional Watt 90', 'conventional_watt_90', 'W 90', 'W_90', 1, 15 UNION ALL
SELECT 56, 'Watt Hour', 'watt_hour', 'Wh', 'Wh', 1, 19 UNION ALL
SELECT 57, 'X Unit Cu', 'x_unit_Cu', 'Xu Cu', 'Xu_Cu', 1, 2 UNION ALL
SELECT 58, 'X Unit Mo', 'x_unit_Mo', 'Xu Mo', 'Xu_Mo', 1, 2 UNION ALL
SELECT 59, 'Year', 'year', 'a', 'a', 1, 3 UNION ALL
SELECT 60, 'Bohr', 'bohr', 'a 0', 'a_0', 1, 2 UNION ALL
SELECT 61, 'Atomic Unit Of Force', 'atomic_unit_of_force', 'a u force', 'a_u_force', 1, 13 UNION ALL
SELECT 62, 'Electron Mass', 'electron_mass', 'm e', 'm_e', 1, 4 UNION ALL
SELECT 63, 'Atomic Unit Of Temperature', 'atomic_unit_of_temperature', 'a u temp', 'a_u_temp', 1, 5 UNION ALL
SELECT 64, 'Atomic Unit Of Time', 'atomic_unit_of_time', 'a u time', 'a_u_time', 1, 3 UNION ALL
SELECT 65, 'Acre', 'acre', 'acre', 'acre', 1, 6 UNION ALL
SELECT 66, 'Acre Foot', 'acre_foot', 'acre foot', 'acre_foot', 1, 7 UNION ALL
SELECT 67, 'Unified Atomic Mass Unit', 'unified_atomic_mass_unit', 'u', 'u', 1, 4 UNION ALL
SELECT 68, 'Angstrom', 'angstrom', 'Å', 'Å', 1, 2 UNION ALL
SELECT 69, 'Angstrom Star', 'angstrom_star', 'Å star', 'Å_star', 1, 2 UNION ALL
SELECT 70, 'Apothecary Dram', 'apothecary_dram', 'ap dr', 'ap_dr', 1, 4 UNION ALL
SELECT 71, 'Apothecary Pound', 'apothecary_pound', 'ap lb', 'ap_lb', 1, 4 UNION ALL
SELECT 72, 'Apothecary Ounce', 'apothecary_ounce', 'ap oz', 'ap_oz', 1, 4 UNION ALL
SELECT 73, 'Are', 'are', 'are', 'are', 1, 6 UNION ALL
SELECT 74, 'Astronomical Unit', 'astronomical_unit', 'au', 'au', 1, 2 UNION ALL
SELECT 75, 'Atmosphere Liter', 'atmosphere_liter', 'atm l', 'atm_l', 1, 19 UNION ALL
SELECT 76, 'Atomic Mass Constant', 'atomic_mass_constant', 'm u', 'm_u', 1, 4 UNION ALL
SELECT 77, 'Dram', 'dram', 'dr', 'dr', 1, 4 UNION ALL
SELECT 78, 'Ounce', 'ounce', 'oz', 'oz', 1, 4 UNION ALL
SELECT 79, 'Pound', 'pound', 'lb', 'lb', 1, 4 UNION ALL
SELECT 80, 'Barn', 'barn', 'b', 'b', 1, 6 UNION ALL
SELECT 81, 'Bag', 'bag', 'bag', 'bag', 1, 4 UNION ALL
SELECT 82, 'Barrel', 'barrel', 'bbl', 'bbl', 1, 7 UNION ALL
SELECT 83, 'Beer Barrel', 'beer_barrel', 'beer bbl', 'beer_bbl', 1, 7 UNION ALL
SELECT 84, 'Point', 'point', 'pp', 'pp', 1, 2 UNION ALL
SELECT 85, 'Slinch', 'slinch', 'blob', 'blob', 1, 4 UNION ALL
SELECT 86, 'Boiler Horsepower', 'boiler_horsepower', 'boiler horsepower', 'boiler_horsepower', 1, 15 UNION ALL
SELECT 87, 'Bushel', 'bushel', 'bu', 'bu', 1, 7 UNION ALL
SELECT 88, 'Speed Of Light', 'speed_of_light', 'c', 'c', 1, 10 UNION ALL
SELECT 89, 'Cables Length', 'cables_length', 'cables length', 'cables_length', 1, 2 UNION ALL
SELECT 90, 'Calorie', 'calorie', 'cal', 'cal', 1, 19 UNION ALL
SELECT 91, 'Fifteen Degree Calorie', 'fifteen_degree_calorie', 'cal 15', 'cal_15', 1, 19 UNION ALL
SELECT 92, 'International Calorie', 'international_calorie', 'cal it', 'cal_it', 1, 19 UNION ALL
SELECT 93, 'Carat', 'carat', 'ct', 'ct', 1, 4 UNION ALL
SELECT 94, 'Cubic Centimeter', 'cubic_centimeter', 'cc', 'cc', 1, 7 UNION ALL
SELECT 95, 'Degree Celsius', 'degree_Celsius', '°C', '°C', 1, 5 UNION ALL
SELECT 96, 'Centimeter', 'centimeter', 'cm', 'cm', 1, 2 UNION ALL
SELECT 97, 'Century', 'century', 'century', 'century', 1, 3 UNION ALL
SELECT 98, 'Chain', 'chain', 'chain', 'chain', 1, 2 UNION ALL
SELECT 99, 'Cicero', 'cicero', 'cicero', 'cicero', 1, 2 UNION ALL
SELECT 100, 'Circular Mil', 'circular_mil', 'cmil', 'cmil', 1, 6 UNION ALL
SELECT 101, 'Classical Electron Radius', 'classical_electron_radius', 'r e', 'r_e', 1, 2 UNION ALL
SELECT 102, 'Common Year', 'common_year', 'common year', 'common_year', 1, 3 UNION ALL
SELECT 103, 'Cooling Tower Ton', 'cooling_tower_ton', 'cooling tower ton', 'cooling_tower_ton', 1, 15 UNION ALL
SELECT 104, 'Counts Per Second', 'counts_per_second', 'cps', 'cps', 1, 8 UNION ALL
SELECT 105, 'Css Pixel', 'css_pixel', 'px', 'px', 1, 2 UNION ALL
SELECT 106, 'Cubic Foot', 'cubic_foot', 'cu ft', 'cu_ft', 1, 7 UNION ALL
SELECT 107, 'Cubic Inch', 'cubic_inch', 'cu in', 'cu_in', 1, 7 UNION ALL
SELECT 108, 'Cubic Yard', 'cubic_yard', 'cu yd', 'cu_yd', 1, 7 UNION ALL
SELECT 109, 'Hundredweight', 'hundredweight', 'cwt', 'cwt', 1, 4 UNION ALL
SELECT 110, 'Day', 'day', 'd', 'd', 1, 3 UNION ALL
SELECT 111, 'Decibelwatt', 'decibelwatt', 'dBW', 'dBW', 1, 15 UNION ALL
SELECT 112, 'Decibelmilliwatt', 'decibelmilliwatt', 'dBm', 'dBm', 1, 15 UNION ALL
SELECT 113, 'Decibelmicrowatt', 'decibelmicrowatt', 'dBu', 'dBu', 1, 15 UNION ALL
SELECT 114, 'Lattice Spacing Of Si', 'lattice_spacing_of_Si', 'd 220', 'd_220', 1, 2 UNION ALL
SELECT 115, 'Darcy', 'darcy', 'darcy', 'darcy', 1, 6 UNION ALL
SELECT 116, 'Decimeter', 'decimeter', 'dm', 'dm', 1, 2 UNION ALL
SELECT 117, 'Degree Fahrenheit', 'degree_Fahrenheit', '°F', '°F', 1, 5 UNION ALL
SELECT 118, 'Degree Rankine', 'degree_Rankine', '°R', '°R', 1, 5 UNION ALL
SELECT 119, 'Degree Reaumur', 'degree_Reaumur', '°Re', '°Re', 1, 5 UNION ALL
SELECT 120, 'Delta Degree Celsius', 'delta_degree_Celsius', 'Δ°C', 'Δ°C', 1, 5 UNION ALL
SELECT 121, 'Delta Degree Fahrenheit', 'delta_degree_Fahrenheit', 'Δ°F', 'Δ°F', 1, 5 UNION ALL
SELECT 122, 'Delta Degree Reaumur', 'delta_degree_Reaumur', 'Δ°Re', 'Δ°Re', 1, 5 UNION ALL
SELECT 123, 'Didot', 'didot', 'didot', 'didot', 1, 2 UNION ALL
SELECT 124, 'Pennyweight', 'pennyweight', 'dwt', 'dwt', 1, 4 UNION ALL
SELECT 125, 'Dyne', 'dyne', 'dyn', 'dyn', 1, 13 UNION ALL
SELECT 126, 'Electron Volt', 'electron_volt', 'eV', 'eV', 1, 19 UNION ALL
SELECT 127, 'Electrical Horsepower', 'electrical_horsepower', 'electrical horsepower', 'electrical_horsepower', 1, 15 UNION ALL
SELECT 128, 'Eon', 'eon', 'eon', 'eon', 1, 3 UNION ALL
SELECT 129, 'Erg', 'erg', 'erg', 'erg', 1, 19 UNION ALL
SELECT 130, 'Fathom', 'fathom', 'fathom', 'fathom', 1, 2 UNION ALL
SELECT 131, 'Foot', 'foot', 'ft', 'ft', 1, 2 UNION ALL
SELECT 132, 'Femtometer', 'femtometer', 'fm', 'fm', 1, 2 UNION ALL
SELECT 133, 'Fermi', 'fermi', 'fm', 'fm', 1, 2 UNION ALL
SELECT 134, 'Foot Per Second', 'foot_per_second', 'fps', 'fps', 1, 10 UNION ALL
SELECT 135, 'Foot Pound', 'foot_pound', 'ft lb', 'ft_lb', 1, 19 UNION ALL
SELECT 136, 'Force Gram', 'force_gram', 'gf', 'gf', 1, 13 UNION ALL
SELECT 137, 'Force Kilogram', 'force_kilogram', 'kgf', 'kgf', 1, 13 UNION ALL
SELECT 138, 'Force Long Ton', 'force_long_ton', 'force long ton', 'force_long_ton', 1, 13 UNION ALL
SELECT 139, 'Force Metric Ton', 'force_metric_ton', 'tf', 'tf', 1, 13 UNION ALL
SELECT 140, 'Force Ounce', 'force_ounce', 'ozf', 'ozf', 1, 13 UNION ALL
SELECT 141, 'Force Pound', 'force_pound', 'lbf', 'lbf', 1, 13 UNION ALL
SELECT 142, 'Force Ton', 'force_ton', 'force ton', 'force_ton', 1, 13 UNION ALL
SELECT 143, 'Fortnight', 'fortnight', 'fortnight', 'fortnight', 1, 3 UNION ALL
SELECT 144, 'Furlong', 'furlong', 'fur', 'fur', 1, 2 UNION ALL
SELECT 145, 'Gram', 'gram', 'g', 'g', 1, 4 UNION ALL
SELECT 146, 'Standard Gravity', 'standard_gravity', 'g 0', 'g_0', 1, 12 UNION ALL
SELECT 147, 'Gamma Mass', 'gamma_mass', 'gamma mass', 'gamma_mass', 1, 4 UNION ALL
SELECT 148, 'Grain', 'grain', 'gr', 'gr', 1, 4 UNION ALL
SELECT 149, 'Gregorian Year', 'gregorian_year', 'gregorian year', 'gregorian_year', 1, 3 UNION ALL
SELECT 150, 'Hour', 'hour', 'h', 'h', 1, 3 UNION ALL
SELECT 151, 'Hectare', 'hectare', 'ha', 'ha', 1, 6 UNION ALL
SELECT 152, 'Hand', 'hand', 'hand', 'hand', 1, 2 UNION ALL
SELECT 153, 'Hogshead', 'hogshead', 'hogshead', 'hogshead', 1, 7 UNION ALL
SELECT 154, 'Imperial Fluid Drachm', 'imperial_fluid_drachm', 'imperial fldr', 'imperial_fldr', 1, 7 UNION ALL
SELECT 155, 'Imperial Fluid Scruple', 'imperial_fluid_scruple', 'imperial fluid scruple', 'imperial_fluid_scruple', 1, 7 UNION ALL
SELECT 156, 'Imperial Minim', 'imperial_minim', 'imperial minim', 'imperial_minim', 1, 7 UNION ALL
SELECT 157, 'Inch', 'inch', 'in', 'in', 1, 2 UNION ALL
SELECT 158, 'Knot', 'knot', 'kt', 'kt', 1, 10 UNION ALL
SELECT 159, 'Mile', 'mile', 'mi', 'mi', 1, 2 UNION ALL
SELECT 160, 'Yard', 'yard', 'yd', 'yd', 1, 2 UNION ALL
SELECT 161, 'Kilogram', 'kilogram', 'kg', 'kg', 1, 4 UNION ALL
SELECT 162, 'Kilometer', 'kilometer', 'km', 'km', 1, 2 UNION ALL
SELECT 163, 'Kilometer Per Second', 'kilometer_per_second', 'kmps', 'kmps', 1, 10 UNION ALL
SELECT 164, 'Kip', 'kip', 'kip', 'kip', 1, 13 UNION ALL
SELECT 165, 'Lambda', 'lambda', 'λ', 'λ', 1, 7 UNION ALL
SELECT 166, 'Troy Pound', 'troy_pound', 'tlb', 'tlb', 1, 4 UNION ALL
SELECT 167, 'League', 'league', 'league', 'league', 1, 2 UNION ALL
SELECT 168, 'Leap Year', 'leap_year', 'leap year', 'leap_year', 1, 3 UNION ALL
SELECT 169, 'Link', 'link', 'li', 'li', 1, 2 UNION ALL
SELECT 170, 'Light Year', 'light_year', 'ly', 'ly', 1, 2 UNION ALL
SELECT 171, 'Long Hundredweight', 'long_hundredweight', 'long hundredweight', 'long_hundredweight', 1, 4 UNION ALL
SELECT 172, 'Long Ton', 'long_ton', 'long ton', 'long_ton', 1, 4 UNION ALL
SELECT 173, 'Synodic Month', 'synodic_month', 'synodic month', 'synodic_month', 1, 3 UNION ALL
SELECT 174, 'Meter', 'meter', 'm', 'm', 1, 2 UNION ALL
SELECT 175, 'Neutron Mass', 'neutron_mass', 'm n', 'm_n', 1, 4 UNION ALL
SELECT 176, 'Proton Mass', 'proton_mass', 'm p', 'm_p', 1, 4 UNION ALL
SELECT 177, 'Meter Per Second', 'meter_per_second', 'mps', 'mps', 1, 10 UNION ALL
SELECT 178, 'Metric Horsepower', 'metric_horsepower', 'metric horsepower', 'metric_horsepower', 1, 15 UNION ALL
SELECT 179, 'Metric Ton', 'metric_ton', 't', 't', 1, 4 UNION ALL
SELECT 180, 'Microgram', 'microgram', 'µg', 'µg', 1, 4 UNION ALL
SELECT 181, 'Microliter', 'microliter', 'µl', 'µl', 1, 7 UNION ALL
SELECT 182, 'Micrometer', 'micrometer', 'µm', 'µm', 1, 2 UNION ALL
SELECT 183, 'Micron', 'micron', 'µ', 'µ', 1, 2 UNION ALL
SELECT 184, 'Thou', 'thou', 'th', 'th', 1, 2 UNION ALL
SELECT 185, 'Millennium', 'millennium', 'millennium', 'millennium', 1, 3 UNION ALL
SELECT 186, 'Milligram', 'milligram', 'mg', 'mg', 1, 4 UNION ALL
SELECT 187, 'Millimeter', 'millimeter', 'mm', 'mm', 1, 2 UNION ALL
SELECT 188, 'Minute', 'minute', 'min', 'min', 1, 3 UNION ALL
SELECT 189, 'Minim', 'minim', 'minim', 'minim', 1, 7 UNION ALL
SELECT 190, 'Month', 'month', 'month', 'month', 1, 3 UNION ALL
SELECT 191, 'Nautical Mile', 'nautical_mile', 'nmi', 'nmi', 1, 2 UNION ALL
SELECT 192, 'Oil Barrel', 'oil_barrel', 'oil bbl', 'oil_bbl', 1, 7 UNION ALL
SELECT 193, 'Troy Ounce', 'troy_ounce', 'toz', 'toz', 1, 4 UNION ALL
SELECT 194, 'Parsec', 'parsec', 'pc', 'pc', 1, 2 UNION ALL
SELECT 195, 'Poundal', 'poundal', 'pdl', 'pdl', 1, 13 UNION ALL
SELECT 196, 'Peck', 'peck', 'pk', 'pk', 1, 7 UNION ALL
SELECT 197, 'Rod', 'rod', 'rd', 'rd', 1, 2 UNION ALL
SELECT 198, 'Pica', 'pica', 'pica', 'pica', 1, 2 UNION ALL
SELECT 199, 'Planck Length', 'planck_length', 'planck length', 'planck_length', 1, 2 UNION ALL
SELECT 200, 'Planck Mass', 'planck_mass', 'planck mass', 'planck_mass', 1, 4 UNION ALL
SELECT 201, 'Planck Temperature', 'planck_temperature', 'planck temperature', 'planck_temperature', 1, 5 UNION ALL
SELECT 202, 'Planck Time', 'planck_time', 'planck time', 'planck_time', 1, 3 UNION ALL
SELECT 203, 'Quadrillion Btu', 'quadrillion_Btu', 'quad', 'quad', 1, 19 UNION ALL
SELECT 204, 'Quarter', 'quarter', 'quarter', 'quarter', 1, 4 UNION ALL
SELECT 205, 'Refrigeration Ton', 'refrigeration_ton', 'refrigeration ton', 'refrigeration_ton', 1, 15 UNION ALL
SELECT 206, 'Revolutions Per Minute', 'revolutions_per_minute', 'rpm', 'rpm', 1, 8 UNION ALL
SELECT 207, 'Revolutions Per Second', 'revolutions_per_second', 'rps', 'rps', 1, 8 UNION ALL
SELECT 208, 'Rhe', 'rhe', 'rhe', 'rhe', 1, 21 UNION ALL
SELECT 209, 'Second', 'second', 's', 's', 1, 3 UNION ALL
SELECT 210, 'Scaled Point', 'scaled_point', 'scaled point', 'scaled_point', 1, 2 UNION ALL
SELECT 211, 'Scruple', 'scruple', 'scruple', 'scruple', 1, 4 UNION ALL
SELECT 212, 'Square Survey Mile', 'square_survey_mile', 'square survey mile', 'square_survey_mile', 1, 6 UNION ALL
SELECT 213, 'Survey Foot', 'survey_foot', 'sft', 'sft', 1, 2 UNION ALL
SELECT 214, 'Shake', 'shake', 'shake', 'shake', 1, 3 UNION ALL
SELECT 215, 'Ton', 'ton', 'ton', 'ton', 1, 4 UNION ALL
SELECT 216, 'Sidereal Day', 'sidereal_day', 'sidereal day', 'sidereal_day', 1, 3 UNION ALL
SELECT 217, 'Sidereal Month', 'sidereal_month', 'sidereal month', 'sidereal_month', 1, 3 UNION ALL
SELECT 218, 'Sidereal Year', 'sidereal_year', 'sidereal year', 'sidereal_year', 1, 3 UNION ALL
SELECT 219, 'Thomson Cross Section', 'thomson_cross_section', 'σ e', 'σ_e', 1, 6 UNION ALL
SELECT 220, 'Standard Liter Per Minute', 'standard_liter_per_minute', 'slpm', 'slpm', 1, 15 UNION ALL
SELECT 221, 'Slug', 'slug', 'slug', 'slug', 1, 4 UNION ALL
SELECT 222, 'Survey Mile', 'survey_mile', 'smi', 'smi', 1, 2 UNION ALL
SELECT 223, 'Square Foot', 'square_foot', 'sq ft', 'sq_ft', 1, 6 UNION ALL
SELECT 224, 'Square Inch', 'square_inch', 'sq in', 'sq_in', 1, 6 UNION ALL
SELECT 225, 'Square Mile', 'square_mile', 'sq mi', 'sq_mi', 1, 6 UNION ALL
SELECT 226, 'Square Rod', 'square_rod', 'sq rod', 'sq_rod', 1, 6 UNION ALL
SELECT 227, 'Square Yard', 'square_yard', 'sq yd', 'sq_yd', 1, 6 UNION ALL
SELECT 228, 'Square League', 'square_league', 'square league', 'square_league', 1, 6 UNION ALL
SELECT 229, 'Statfarad', 'statfarad', 'statF', 'statF', 1, 2 UNION ALL
SELECT 230, 'Statmho', 'statmho', 'statmho', 'statmho', 1, 10 UNION ALL
SELECT 231, 'Stere', 'stere', 'stere', 'stere', 1, 7 UNION ALL
SELECT 232, 'Stone', 'stone', 'stone', 'stone', 1, 4 UNION ALL
SELECT 233, 'Sverdrup', 'sverdrup', 'sv', 'sv', 1, 11 UNION ALL
SELECT 234, 'Svedberg', 'svedberg', 'svedberg', 'svedberg', 1, 3 UNION ALL
SELECT 235, 'Ton Tnt', 'ton_TNT', 'tTNT', 'tTNT', 1, 19 UNION ALL
SELECT 236, 'Tablespoon', 'tablespoon', 'tbsp', 'tbsp', 1, 7 UNION ALL
SELECT 237, 'Teaspoon', 'teaspoon', 'tsp', 'tsp', 1, 7 UNION ALL
SELECT 238, 'Tex Cicero', 'tex_cicero', 'tex cicero', 'tex_cicero', 1, 2 UNION ALL
SELECT 239, 'Tex Didot', 'tex_didot', 'tex didot', 'tex_didot', 1, 2 UNION ALL
SELECT 240, 'Tex Pica', 'tex_pica', 'tex pica', 'tex_pica', 1, 2 UNION ALL
SELECT 241, 'Tex Point', 'tex_point', 'tex point', 'tex_point', 1, 2 UNION ALL
SELECT 242, 'Tonne Of Oil Equivalent', 'tonne_of_oil_equivalent', 'toe', 'toe', 1, 19 UNION ALL
SELECT 243, 'Tropical Month', 'tropical_month', 'tropical month', 'tropical_month', 1, 3 UNION ALL
SELECT 244, 'Tropical Year', 'tropical_year', 'tropical year', 'tropical_year', 1, 3 UNION ALL
SELECT 245, 'Week', 'week', 'week', 'week', 1, 3 UNION ALL
SELECT 246, 'Grams / Tonne', 'gram / tonne', 'g/t', 'g/t', 0, 23 UNION ALL
SELECT 247, 'Grams / Kilotonne', 'gram / kilotonne', 'g/kt', 'g/kt', 0, 23 UNION ALL
SELECT 248, 'Kilograms / Tonne', 'kilogram / tonne', 'kg/t', 'kg/t', 0, 23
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
