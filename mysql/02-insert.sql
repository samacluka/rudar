-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Server version:               10.4.24-MariaDB - mariadb.org binary distribution
-- Server OS:                    Win64
-- HeidiSQL Version:             12.4.0.6659
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

-- Dumping data for table mine.prompts: ~11 rows (approximately)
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

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
