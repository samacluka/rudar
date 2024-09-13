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


-- Dumping database structure for mine
CREATE DATABASE IF NOT EXISTS `mine` /*!40100 DEFAULT CHARACTER SET utf8mb4 */;
USE `mine`;

-- Dumping structure for table mine.answers
CREATE TABLE IF NOT EXISTS `answers` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `batch_id` bigint(20) unsigned NOT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `prompt_id` bigint(20) unsigned NOT NULL,
  `answer` text CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `processing_cost` decimal(15,10) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  KEY `report_id` (`report_id`) USING BTREE,
  KEY `prompt_id` (`prompt_id`) USING BTREE,
  KEY `FK_answer_batch` (`batch_id`),
  CONSTRAINT `FK_answer_batch` FOREIGN KEY (`batch_id`) REFERENCES `batches` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_llm_results_prompt` FOREIGN KEY (`prompt_id`) REFERENCES `prompts` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_llm_results_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.batches
CREATE TABLE IF NOT EXISTS `batches` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(75) NOT NULL,
  `request_json` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`request_json`)),
  `start_step_id` tinyint(3) unsigned NOT NULL,
  `end_step_id` tinyint(3) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FK_start_step` (`start_step_id`),
  KEY `FK_end_step` (`end_step_id`),
  CONSTRAINT `FK_end_step` FOREIGN KEY (`end_step_id`) REFERENCES `steps` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_start_step` FOREIGN KEY (`start_step_id`) REFERENCES `steps` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.blocks
CREATE TABLE IF NOT EXISTS `blocks` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `page_number` int(10) unsigned DEFAULT NULL,
  `text` mediumtext DEFAULT NULL,
  `hash` varchar(64) DEFAULT NULL,
  `embedding` mediumblob DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `report_id` (`report_id`),
  CONSTRAINT `FK_block_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.constants
CREATE TABLE IF NOT EXISTS `constants` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `variable_name` varchar(75) DEFAULT NULL,
  `display_name` varchar(100) DEFAULT NULL,
  `short_description` varchar(250) DEFAULT NULL,
  `value` decimal(50,20) DEFAULT NULL,
  `uom_id` bigint(20) unsigned DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `variable_name` (`variable_name`),
  KEY `uom_id` (`uom_id`),
  CONSTRAINT `FK_constant_uom` FOREIGN KEY (`uom_id`) REFERENCES `uoms` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.data_types
CREATE TABLE IF NOT EXISTS `data_types` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(250) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.dimensions
CREATE TABLE IF NOT EXISTS `dimensions` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(100) DEFAULT NULL,
  `pint_name` varchar(100) DEFAULT NULL,
  `from_pint` tinyint(1) unsigned DEFAULT 0,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.evaluations
CREATE TABLE IF NOT EXISTS `evaluations` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `expression_id` bigint(20) unsigned NOT NULL,
  `value` decimal(50,20) DEFAULT NULL,
  `error_notes` varchar(300) DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  KEY `report_id` (`report_id`),
  KEY `expression_id` (`expression_id`),
  KEY `value` (`value`),
  CONSTRAINT `FK_evaluation_expression` FOREIGN KEY (`expression_id`) REFERENCES `expressions` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_evaluation_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.expressions
CREATE TABLE IF NOT EXISTS `expressions` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `variable_name` varchar(75) DEFAULT NULL,
  `display_name` varchar(100) DEFAULT NULL,
  `short_description` varchar(250) DEFAULT NULL,
  `expression` text DEFAULT NULL,
  `uom_id` bigint(20) unsigned DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `variable_name` (`variable_name`),
  KEY `uom_id` (`uom_id`),
  CONSTRAINT `FK_expression_uom` FOREIGN KEY (`uom_id`) REFERENCES `uoms` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.filters
CREATE TABLE IF NOT EXISTS `filters` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(200) DEFAULT NULL,
  `request_json` text DEFAULT NULL,
  `hash` varchar(64) DEFAULT NULL,
  `favourite` tinyint(1) unsigned NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.parameters
CREATE TABLE IF NOT EXISTS `parameters` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `variable_name` varchar(75) DEFAULT NULL,
  `display_name` varchar(100) DEFAULT NULL,
  `short_description` varchar(250) DEFAULT NULL,
  `data_type_id` bigint(20) unsigned NOT NULL,
  `uom_id` bigint(20) unsigned DEFAULT NULL,
  `prompt_id` bigint(20) unsigned DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE KEY `variable_name` (`variable_name`),
  KEY `data_type_id` (`data_type_id`) USING BTREE,
  KEY `uom_id` (`uom_id`) USING BTREE,
  KEY `prompt_id` (`prompt_id`),
  CONSTRAINT `FK_parameter_data_type` FOREIGN KEY (`data_type_id`) REFERENCES `data_types` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_parameter_prompt` FOREIGN KEY (`prompt_id`) REFERENCES `prompts` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION,
  CONSTRAINT `FK_parameter_uom` FOREIGN KEY (`uom_id`) REFERENCES `uoms` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.prompts
CREATE TABLE IF NOT EXISTS `prompts` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(100) DEFAULT NULL,
  `search_prompt` text DEFAULT NULL,
  `search_embedding` mediumblob DEFAULT NULL,
  `llm_prompt` text DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.reports
CREATE TABLE IF NOT EXISTS `reports` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `path` varchar(300) NOT NULL,
  `name` varchar(100) NOT NULL,
  `error_notes` varchar(300) DEFAULT NULL,
  `is_ignored` tinyint(1) unsigned NOT NULL DEFAULT 0,
  `report_status_id` int(11) DEFAULT 1,
  PRIMARY KEY (`id`),
  UNIQUE KEY `report_path_plus_name` (`path`,`name`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.report_parameters
CREATE TABLE IF NOT EXISTS `report_parameters` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `batch_id` bigint(20) unsigned NOT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `parameter_id` bigint(20) unsigned NOT NULL,
  `prompt_id` bigint(20) unsigned NOT NULL,
  `processing_cost` decimal(15,10) unsigned DEFAULT NULL,
  `error_notes` varchar(300) DEFAULT NULL,
  `date_value` timestamp NULL DEFAULT NULL,
  `string_value` varchar(250) DEFAULT NULL,
  `number_value` decimal(50,20) DEFAULT NULL,
  `boolean_value` tinyint(1) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  KEY `report_id` (`report_id`) USING BTREE,
  KEY `parameter_id` (`parameter_id`) USING BTREE,
  KEY `date_value` (`date_value`),
  KEY `string_value` (`string_value`),
  KEY `number_value` (`number_value`),
  KEY `boolean_value` (`boolean_value`),
  KEY `prompt_id` (`prompt_id`),
  KEY `FK_report_parameter_batch` (`batch_id`),
  CONSTRAINT `FK_report_parameter_batch` FOREIGN KEY (`batch_id`) REFERENCES `batches` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_report_parameter_prompt` FOREIGN KEY (`prompt_id`) REFERENCES `prompts` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_report_paramter_parameter` FOREIGN KEY (`parameter_id`) REFERENCES `parameters` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_report_paramter_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.report_statuses
CREATE TABLE IF NOT EXISTS `report_statuses` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(50) DEFAULT NULL,
  `description` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.roles
CREATE TABLE IF NOT EXISTS `roles` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(50) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.similarities
CREATE TABLE IF NOT EXISTS `similarities` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `block_id` bigint(20) unsigned NOT NULL,
  `prompt_id` bigint(20) unsigned NOT NULL,
  `relatedness` double DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `block_id` (`block_id`) USING BTREE,
  KEY `prompt_id` (`prompt_id`) USING BTREE,
  KEY `Column 6` (`report_id`),
  CONSTRAINT `FK_similarities_block` FOREIGN KEY (`block_id`) REFERENCES `blocks` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_similarities_prompt` FOREIGN KEY (`prompt_id`) REFERENCES `prompts` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_similarities_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.steps
CREATE TABLE IF NOT EXISTS `steps` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(75) NOT NULL,
  `icon_name` varchar(25) NOT NULL,
  `order_number` tinyint(3) unsigned NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.tasks
CREATE TABLE IF NOT EXISTS `tasks` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `batch_id` bigint(20) unsigned NOT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `last_completed_step_id` tinyint(3) unsigned DEFAULT NULL,
  `task_status_id` tinyint(3) unsigned NOT NULL,
  `celery_task_id` varchar(50) DEFAULT NULL,
  `error_notes` tinytext DEFAULT NULL,
  `processing_milliseconds` int(10) unsigned DEFAULT NULL,
  `processing_cost` decimal(15,10) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `FK_task_batch` (`batch_id`),
  KEY `FK_task_report` (`report_id`),
  KEY `FK_last_completed_step` (`last_completed_step_id`),
  KEY `FK_task_status` (`task_status_id`),
  CONSTRAINT `FK_last_completed_step` FOREIGN KEY (`last_completed_step_id`) REFERENCES `steps` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_task_batch` FOREIGN KEY (`batch_id`) REFERENCES `batches` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_task_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_task_status` FOREIGN KEY (`task_status_id`) REFERENCES `task_statuses` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.task_statuses
CREATE TABLE IF NOT EXISTS `task_statuses` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(50) NOT NULL,
  `description` varchar(250) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.uoms
CREATE TABLE IF NOT EXISTS `uoms` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `name` varchar(100) DEFAULT NULL,
  `pint_name` varchar(100) DEFAULT NULL,
  `symbol` varchar(50) DEFAULT NULL,
  `pint_symbol` varchar(50) DEFAULT NULL,
  `from_pint` tinyint(1) unsigned DEFAULT 0,
  `dimension_id` bigint(20) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `uom_dimension_id` (`dimension_id`) USING BTREE,
  CONSTRAINT `FK_uom_dimension` FOREIGN KEY (`dimension_id`) REFERENCES `dimensions` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for table mine.users
CREATE TABLE IF NOT EXISTS `users` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `first_name` varchar(75) NOT NULL,
  `last_name` varchar(75) NOT NULL,
  `user_name` varchar(75) NOT NULL,
  `password_hash` varchar(64) NOT NULL,
  `role_id` tinyint(3) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE KEY `user_name` (`user_name`),
  KEY `FK_user_roles` (`role_id`),
  CONSTRAINT `FK_user_roles` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Data exporting was unselected.

-- Dumping structure for procedure mine._soft_delete_answers_by_report_and_prompt
DELIMITER //
CREATE PROCEDURE `_soft_delete_answers_by_report_and_prompt`(
	IN `reportId` BIGINT,
	IN `promptId` BIGINT
)
BEGIN
	UPDATE answers
   SET deleted_at = CURRENT_TIMESTAMP
   WHERE report_id = reportId
   AND prompt_id = promptId
   AND deleted_at IS NULL;
END//
DELIMITER ;

-- Dumping structure for procedure mine._soft_delete_evaluations_by_report_and_expression
DELIMITER //
CREATE PROCEDURE `_soft_delete_evaluations_by_report_and_expression`(
	IN `reportId` BIGINT,
	IN `expressionId` BIGINT
)
BEGIN
	
	UPDATE evaluations
   SET deleted_at = CURRENT_TIMESTAMP
   WHERE report_id = reportId
   AND expression_id = expressionId
   AND deleted_at IS NULL;

END//
DELIMITER ;

-- Dumping structure for procedure mine._soft_delete_report_parameters_by_report_and_parameter
DELIMITER //
CREATE PROCEDURE `_soft_delete_report_parameters_by_report_and_parameter`(
	IN `reportId` BIGINT,
	IN `parameterId` BIGINT
)
BEGIN

   UPDATE report_parameters
   SET deleted_at = CURRENT_TIMESTAMP
   WHERE report_id = reportId
   AND parameter_id = parameterId
   AND deleted_at IS NULL;

END//
DELIMITER ;

-- Dumping structure for procedure mine._soft_delete_similarities_by_report_and_prompt
DELIMITER //
CREATE PROCEDURE `_soft_delete_similarities_by_report_and_prompt`(
	IN `reportId` BIGINT,
	IN `promptId` BIGINT
)
BEGIN

	UPDATE similarities
   SET deleted_at = CURRENT_TIMESTAMP
   WHERE report_id = reportId
   AND prompt_id = promptId
   AND deleted_at IS NULL;

END//
DELIMITER ;

-- Dumping structure for trigger mine._before_update_blocks
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_blocks` BEFORE UPDATE ON `blocks` FOR EACH ROW BEGIN
	-- cascading soft delete
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      UPDATE similarities
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE block_id = NEW.id AND deleted_at IS NULL;
      
   -- Deny updates if corresponding similari
   ELSEIF EXISTS (SELECT 1 FROM blocks b LEFT JOIN similarities s ON s.block_id = b.id AND s.deleted_at IS NULL WHERE b.id = NEW.id) THEN
      SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Blocks with corresponding similarities may not be updated';
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger mine._before_update_dimensions
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_dimensions` BEFORE UPDATE ON `dimensions` FOR EACH ROW BEGIN
    IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
        UPDATE uoms
        SET deleted_at = CURRENT_TIMESTAMP
        WHERE dimension_id = NEW.id AND deleted_at IS NULL;
    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger mine._before_update_expressions
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_expressions` BEFORE UPDATE ON `expressions` FOR EACH ROW BEGIN
    -- cascading soft deletes
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      UPDATE evaluations
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE expression_id = NEW.id AND deleted_at IS NULL;
   -- deny updates if has children
   ELSEIF EXISTS (SELECT 1 FROM expressions ex LEFT JOIN evaluations ev ON ev.expression_id = ex.id AND ev.deleted_at IS NULL WHERE ex.id = NEW.id) THEN
      SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Expressions with corresponding evaluations may not be updated';
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger mine._before_update_parameters
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_parameters` BEFORE UPDATE ON `parameters` FOR EACH ROW BEGIN   
    -- cascading soft deletes
	IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
		UPDATE report_parameters
		SET deleted_at = CURRENT_TIMESTAMP
		WHERE parameter_id = NEW.id AND deleted_at IS NULL;
	-- deny updates if report parameters e
	ELSEIF EXISTS (SELECT 1 FROM parameters p LEFT JOIN report_parameters rp ON rp.parameter_id = p.id AND a.deleted_at IS NULL WHERE p.id = NEW.id) THEN
		SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'Prompts with corresponding report_parameters may not be updated';
	END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger mine._before_update_prompts
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_prompts` BEFORE UPDATE ON `prompts` FOR EACH ROW BEGIN
	-- soft delete cascading
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      UPDATE similarities
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE prompt_id = NEW.id AND deleted_at IS NULL;

      UPDATE answers
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE prompt_id = NEW.id AND deleted_at IS NULL;

      UPDATE parameters
      SET prompt_id = NULL
      WHERE prompt_id = NEW.id;

	-- deny updates if has non-deleted children 
   ELSEIF (NEW.search_prompt <> OLD.search_prompt OR NEW.search_embedding <> OLD.search_embedding OR NEW.llm_prompt <> OLD.llm_prompt)
	 	AND EXISTS (
	      SELECT 1
	      FROM prompts p
	      LEFT JOIN answers a ON a.prompt_id = p.id AND a.deleted_at IS NULL
	      LEFT JOIN similarities s ON s.prompt_id = p.id AND s.deleted_at IS NULL
	      WHERE p.id = NEW.id
	   ) THEN
	      SIGNAL SQLSTATE '45000'
	      SET MESSAGE_TEXT = 'Prompts with corresponding answers or similarities may not be updated';
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger mine._before_update_reports
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_reports` BEFORE UPDATE ON `reports` FOR EACH ROW BEGIN
   -- If the parent is being soft deleted
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      -- Soft delete corresponding child rows in answers
      UPDATE answers
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND deleted_at IS NULL;

      -- Soft delete corresponding child rows in blocks
      UPDATE blocks
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND deleted_at IS NULL;

      -- Soft delete corresponding child rows in similarities
      UPDATE similarities
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND deleted_at IS NULL;

      -- Soft delete corresponding child rows in report_parameters
      UPDATE report_parameters
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND deleted_at IS NULL;

      -- Soft delete corresponding child rows in evaluations
      UPDATE evaluations
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND deleted_at IS NULL;
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger mine._before_update_uoms
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_uoms` BEFORE UPDATE ON `uoms` FOR EACH ROW BEGIN
    -- If the parent is being soft deleted
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      -- Set corresponding foreign key in constants to NULL
      UPDATE constants
      SET uom_id = NULL
      WHERE uom_id = NEW.id;

      -- Set corresponding foreign key in parameters to NULL
      UPDATE parameters
      SET uom_id = NULL
      WHERE uom_id = NEW.id;

      -- Set corresponding foreign key in expressions to NULL
      UPDATE expressions
      SET uom_id = NULL
      WHERE uom_id = NEW.id;
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
