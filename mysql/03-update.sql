ALTER TABLE `uoms`
	DROP COLUMN `pint_name`,
	DROP COLUMN `pint_symbol`,
	DROP COLUMN `from_pint`;

ALTER TABLE `dimensions`
	DROP COLUMN `pint_name`,
	DROP COLUMN `from_pint`;
