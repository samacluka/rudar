-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Server version:               10.4.24-MariaDB - mariadb.org binary distribution
-- Server OS:                    Win64
-- HeidiSQL Version:             12.8.0.6945
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Dumping database structure for rudar
CREATE DATABASE IF NOT EXISTS `${SUPERSET_META_DB}`; /*!40100 DEFAULT CHARACTER SET utf8mb4 */;

CREATE USER IF NOT EXISTS '${SUPERSET_META_USER}'@'%' IDENTIFIED BY '${SUPERSET_META_PASSWORD}';
GRANT ALL PRIVILEGES ON ${SUPERSET_META_DB}.* TO '${SUPERSET_META_USER}'@'%';
ALTER USER '${SUPERSET_META_USER}'@'%' REQUIRE NONE;

CREATE DATABASE IF NOT EXISTS `${MYSQL_DATABASE}`; /*!40100 DEFAULT CHARACTER SET utf8mb4 */;
USE `${MYSQL_DATABASE}`;

-- Dumping structure for table rudar.answers
CREATE TABLE IF NOT EXISTS `answers` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `batch_id` bigint(20) unsigned DEFAULT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `prompt_id` bigint(20) unsigned NOT NULL,
  `answer` text CHARACTER SET utf8 COLLATE utf8_unicode_ci DEFAULT NULL,
  `verified` tinyint(1) unsigned NOT NULL DEFAULT 0,
  `processing_cost` decimal(15,10) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  KEY `report_id` (`report_id`) USING BTREE,
  KEY `prompt_id` (`prompt_id`) USING BTREE,
  KEY `FK_answer_batch` (`batch_id`),
  CONSTRAINT `FK_answer_batch` FOREIGN KEY (`batch_id`) REFERENCES `batches` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_llm_results_prompt` FOREIGN KEY (`prompt_id`) REFERENCES `prompts` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_llm_results_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.batches
CREATE TABLE IF NOT EXISTS `batches` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `cancelled_at` timestamp NULL DEFAULT NULL,
  `name` varchar(75) NOT NULL,
  `request_json` json NOT NULL,
  `start_step_id` tinyint(3) unsigned NOT NULL,
  `end_step_id` tinyint(3) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FK_start_step` (`start_step_id`),
  KEY `FK_end_step` (`end_step_id`),
  CONSTRAINT `FK_end_step` FOREIGN KEY (`end_step_id`) REFERENCES `steps` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_start_step` FOREIGN KEY (`start_step_id`) REFERENCES `steps` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.blocks
CREATE TABLE IF NOT EXISTS `blocks` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `report_id` bigint(20) unsigned NOT NULL,
  `page_number` int(10) unsigned DEFAULT NULL,
  `text` mediumtext DEFAULT NULL,
  `embedding_768` vector(768) NULL DEFAULT NULL,
	`embedding_1024` vector(1024) NULL DEFAULT NULL,
	`embedding_4096` vector(4096) NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `report_id` (`report_id`),
  CONSTRAINT `FK_block_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.constants
CREATE TABLE IF NOT EXISTS `constants` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.data_types
CREATE TABLE IF NOT EXISTS `data_types` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(250) DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.dimensions
CREATE TABLE IF NOT EXISTS `dimensions` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(100) DEFAULT NULL,
  `pint_name` varchar(100) DEFAULT NULL,
  `from_pint` tinyint(1) unsigned DEFAULT 0,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.evaluations
CREATE TABLE IF NOT EXISTS `evaluations` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `report_id` bigint(20) unsigned NOT NULL,
  `expression_id` bigint(20) unsigned NOT NULL,
  `verified` tinyint(1) unsigned NOT NULL DEFAULT 0,
  `value` decimal(50,20) DEFAULT NULL,
  `error_notes` varchar(300) DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  KEY `report_id` (`report_id`),
  KEY `expression_id` (`expression_id`),
  KEY `value` (`value`),
  CONSTRAINT `FK_evaluation_expression` FOREIGN KEY (`expression_id`) REFERENCES `expressions` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `FK_evaluation_report` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.expressions
CREATE TABLE IF NOT EXISTS `expressions` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.filters
CREATE TABLE IF NOT EXISTS `filters` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(200) DEFAULT NULL,
  `request_json` json DEFAULT NULL,
  `favourite` tinyint(1) unsigned NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.parameters
CREATE TABLE IF NOT EXISTS `parameters` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `variable_name` varchar(75) DEFAULT NULL,
  `display_name` varchar(100) DEFAULT NULL,
  `short_description` varchar(250) DEFAULT NULL,
  `data_type_id` tinyint(3) unsigned NOT NULL,
  `prompt_id` bigint(20) unsigned DEFAULT NULL,
  `uom_id` bigint(20) unsigned DEFAULT NULL,
  `dimension_id` bigint(20) unsigned DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE KEY `variable_name` (`variable_name`) USING BTREE,
  KEY `data_type_id` (`data_type_id`) USING BTREE,
  KEY `uom_id` (`uom_id`) USING BTREE,
  KEY `prompt_id` (`prompt_id`) USING BTREE,
  KEY `FK_parameter_dimension` (`dimension_id`) USING BTREE,
  CONSTRAINT `FK_parameter_data_type` FOREIGN KEY (`data_type_id`) REFERENCES `data_types` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_parameter_dimension` FOREIGN KEY (`dimension_id`) REFERENCES `dimensions` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION,
  CONSTRAINT `FK_parameter_prompt` FOREIGN KEY (`prompt_id`) REFERENCES `prompts` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION,
  CONSTRAINT `FK_parameter_uom` FOREIGN KEY (`uom_id`) REFERENCES `uoms` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.prompts
CREATE TABLE IF NOT EXISTS `prompts` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(100) DEFAULT NULL,
  `prompt_group_id` bigint(20) unsigned DEFAULT NULL,
  `search_prompt` text DEFAULT NULL,
  `llm_prompt` text DEFAULT NULL,
  `embedding_768` vector(768) NULL DEFAULT NULL,
	`embedding_1024` vector(1024) NULL DEFAULT NULL,
	`embedding_4096` vector(4096) NULL DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  KEY `prompt_group_id` (`prompt_group_id`),
  CONSTRAINT `FK_prompt_prompt_group` FOREIGN KEY (`prompt_group_id`) REFERENCES `prompt_groups` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.prompt_groups
CREATE TABLE IF NOT EXISTS `prompt_groups` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(100) DEFAULT NULL,
  `order_number` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.reports
CREATE TABLE IF NOT EXISTS `reports` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `path` varchar(300) NOT NULL,
  `name` varchar(100) NOT NULL,
  `is_ignored` tinyint(1) unsigned NOT NULL DEFAULT 0,
  `notes` varchar(1000) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `report_path_plus_name` (`path`,`name`) USING BTREE,
  KEY `report_notes` (`notes`(100)) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.report_parameters
CREATE TABLE IF NOT EXISTS `report_parameters` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `batch_id` bigint(20) unsigned DEFAULT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `parameter_id` bigint(20) unsigned NOT NULL,
  `prompt_id` bigint(20) unsigned NOT NULL,
  `processing_cost` decimal(15,10) unsigned DEFAULT NULL,
  `error_notes` varchar(300) DEFAULT NULL,
  `verified` tinyint(1) unsigned NOT NULL DEFAULT 0,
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.roles
CREATE TABLE IF NOT EXISTS `roles` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(50) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.similarities
CREATE TABLE IF NOT EXISTS `similarities` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.steps
CREATE TABLE IF NOT EXISTS `steps` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(75) NOT NULL,
  `icon_name` varchar(25) NOT NULL,
  `order_number` tinyint(3) unsigned NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.tasks
CREATE TABLE IF NOT EXISTS `tasks` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `cancelled_at` timestamp NULL DEFAULT NULL,
  `batch_id` bigint(20) unsigned NOT NULL,
  `report_id` bigint(20) unsigned NOT NULL,
  `last_completed_step_id` tinyint(3) unsigned DEFAULT NULL,
  `task_status_id` tinyint(3) unsigned NOT NULL,
  `reviewed` tinyint(1) unsigned NOT NULL DEFAULT 0,
  `error_notes` text DEFAULT NULL,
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.task_statuses
CREATE TABLE IF NOT EXISTS `task_statuses` (
  `id` tinyint(3) unsigned NOT NULL AUTO_INCREMENT,
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(50) NOT NULL,
  `description` varchar(250) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.uoms
CREATE TABLE IF NOT EXISTS `uoms` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `name` varchar(100) DEFAULT NULL,
  `pint_name` varchar(100) DEFAULT NULL,
  `symbol` varchar(50) DEFAULT NULL,
  `pint_symbol` varchar(50) DEFAULT NULL,
  `from_pint` tinyint(1) unsigned DEFAULT 0,
  `dimension_id` bigint(20) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `uom_dimension_id` (`dimension_id`) USING BTREE,
  CONSTRAINT `FK_uom_dimension` FOREIGN KEY (`dimension_id`) REFERENCES `dimensions` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for table rudar.users
CREATE TABLE IF NOT EXISTS `users` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL,
  `is_deleted` tinyint(1) GENERATED ALWAYS AS (`deleted_at` IS NOT NULL) PERSISTENT,
  `first_name` varchar(75) NOT NULL,
  `last_name` varchar(75) NOT NULL,
  `user_name` varchar(75) NOT NULL,
  `password_hash` varchar(64) NOT NULL,
  `role_id` tinyint(3) unsigned DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE KEY `user_name` (`user_name`),
  KEY `FK_user_roles` (`role_id`),
  CONSTRAINT `FK_user_roles` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE SET NULL ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Data exporting was unselected.

-- Dumping structure for procedure rudar._delete_answers_by_report_and_prompt
DELIMITER //
CREATE PROCEDURE `_delete_answers_by_report_and_prompt`(
	IN `reportId` BIGINT,
	IN `promptId` BIGINT
)
BEGIN

	DELETE FROM answers
  WHERE report_id = reportId
  AND prompt_id = promptId
  AND NOT(is_deleted)
	AND verified = 0;
   
END//
DELIMITER ;

-- Dumping structure for procedure rudar._delete_blocks_by_report
DELIMITER //
CREATE PROCEDURE `_delete_blocks_by_report`(
	IN `reportId` BIGINT
)
BEGIN

	DELETE FROM blocks
  WHERE report_id = reportId
  AND NOT(is_deleted);
   
END//
DELIMITER ;

-- Dumping structure for procedure rudar._delete_evaluations_by_report_and_expression
DELIMITER //
CREATE PROCEDURE `_delete_evaluations_by_report_and_expression`(
	IN `reportId` BIGINT,
	IN `expressionId` BIGINT
)
BEGIN
	
	DELETE FROM evaluations
  WHERE report_id = reportId
  AND expression_id = expressionId
  AND NOT(is_deleted);

END//
DELIMITER ;

-- Dumping structure for procedure rudar._delete_report_parameters_by_report_and_parameter
DELIMITER //
CREATE PROCEDURE `_delete_report_parameters_by_report_and_parameter`(
	IN `reportId` BIGINT,
	IN `parameterId` BIGINT
)
BEGIN

  DELETE FROM report_parameters
  WHERE report_id = reportId
  AND parameter_id = parameterId
  AND NOT(is_deleted)
	AND verified = 0;

END//
DELIMITER ;

-- Dumping structure for procedure rudar._delete_similarities_by_report_and_prompt
DELIMITER //
CREATE PROCEDURE `_delete_similarities_by_report_and_prompt`(
	IN `reportId` BIGINT,
	IN `promptId` BIGINT
)
BEGIN

	DELETE FROM similarities
  WHERE report_id = reportId
  AND prompt_id = promptId
  AND NOT(is_deleted);

END//
DELIMITER ;

-- Dumping structure for procedure rudar._generate_similarities_by_report_and_prompt
DELIMITER //
CREATE PROCEDURE `_generate_similarities_by_report_and_prompt`(
	IN `reportId` BIGINT,
	IN `promptId` BIGINT,
	IN `topN` INT
)
BEGIN

	-- Declare variables for embeddings
    DECLARE prompt_embedding_768 VECTOR(768);
    DECLARE prompt_embedding_1024 VECTOR(1024);
    DECLARE prompt_embedding_4096 VECTOR(4096);

    -- Fetch embeddings from the prompts table
    SET prompt_embedding_768 = (SELECT embedding_768 FROM prompts WHERE id = promptId AND NOT(is_deleted));
    SET prompt_embedding_1024 = (SELECT embedding_1024 FROM prompts WHERE id = promptId AND NOT(is_deleted));
    SET prompt_embedding_4096 = (SELECT embedding_4096 FROM prompts WHERE id = promptId AND NOT(is_deleted));

    -- Create a temporary table to store similarity results
    CREATE TEMPORARY TABLE temp_similarities (
        report_id BIGINT,
        block_id BIGINT,
        prompt_id BIGINT,
        relatedness FLOAT,
        embedding_type VARCHAR(10)
    );

    -- Insert results from the 768-dimensional embedding query (if not NULL)
    IF prompt_embedding_768 IS NOT NULL THEN
        INSERT INTO temp_similarities (report_id, block_id, prompt_id, relatedness, embedding_type)
        SELECT b.report_id, b.id, promptId, VEC_DISTANCE_COSINE(b.embedding_768, prompt_embedding_768) AS relatedness, '768'
        FROM blocks AS b
        WHERE b.report_id = reportId AND NOT(b.is_deleted)
        ORDER BY relatedness DESC
        LIMIT topN;
    END IF;

    -- Insert results from the 1024-dimensional embedding query (if not NULL)
    IF prompt_embedding_1024 IS NOT NULL THEN
        INSERT INTO temp_similarities (report_id, block_id, prompt_id, relatedness, embedding_type)
        SELECT b.report_id, b.id, promptId, VEC_DISTANCE_COSINE(b.embedding_1024, prompt_embedding_1024) AS relatedness, '1024'
        FROM blocks AS b
        WHERE b.report_id = reportId AND NOT(b.is_deleted)
        ORDER BY relatedness DESC
        LIMIT topN;
    END IF;

    -- Insert results from the 4096-dimensional embedding query (if not NULL)
    IF prompt_embedding_4096 IS NOT NULL THEN
        INSERT INTO temp_similarities (report_id, block_id, prompt_id, relatedness, embedding_type)
        SELECT b.report_id, b.id, promptId, VEC_DISTANCE_COSINE(b.embedding_4096, prompt_embedding_4096) AS relatedness, '4096'
        FROM blocks AS b
        WHERE b.report_id = reportId AND NOT(b.is_deleted)
        ORDER BY relatedness DESC
        LIMIT topN;
    END IF;

    -- Select the top N results from the temporary table
    INSERT INTO similarities (report_id, block_id, prompt_id, relatedness)
    SELECT report_id, block_id, prompt_id, relatedness
    FROM temp_similarities
    ORDER BY relatedness DESC
    LIMIT topN;

    -- Drop the temporary table
    DROP TEMPORARY TABLE IF EXISTS temp_similarities;

END//
DELIMITER ;

-- Dumping structure for trigger rudar._before_insert_parameters
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_insert_parameters`
BEFORE INSERT ON `parameters`
FOR EACH ROW
BEGIN
    -- Check that if data_type_id is 1, then uom_id must be NULL
    IF NEW.data_type_id = 1 AND NEW.uom_id IS NOT NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'uom_id must be NULL when data_type is a string';
    END IF;

    -- Check that if data_type_id is 3, then dimension_id must be NULL
    IF NEW.data_type_id = 3 AND NEW.dimension_id IS NOT NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'dimension_id must be NULL when data_type is a number';
    END IF;
    
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger rudar._before_update_dimensions
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_dimensions` BEFORE UPDATE ON `dimensions` FOR EACH ROW BEGIN
    IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
        UPDATE uoms
        SET deleted_at = CURRENT_TIMESTAMP
        WHERE dimension_id = NEW.id AND NOT(is_deleted);
    END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger rudar._before_update_expressions
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_expressions` BEFORE UPDATE ON `expressions` FOR EACH ROW BEGIN
    -- cascading soft deletes
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      UPDATE evaluations
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE expression_id = NEW.id AND NOT(is_deleted);
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger rudar._before_update_parameters
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_parameters` BEFORE UPDATE ON `parameters` FOR EACH ROW BEGIN
	-- Check that if data_type_id is 1, then uom_id must be NULL
	IF NEW.data_type_id = 1 AND NEW.uom_id IS NOT NULL THEN
		SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'uom_id must be NULL when data_type is a string';
	END IF;
	
	-- Check that if data_type_id is 3, then dimension_id must be NULL
	IF NEW.data_type_id = 3 AND NEW.dimension_id IS NOT NULL THEN
		SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'dimension_id must be NULL when data_type is a number';
	END IF;

    -- cascading soft deletes
	IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
		UPDATE report_parameters
		SET deleted_at = CURRENT_TIMESTAMP
		WHERE parameter_id = NEW.id AND NOT(is_deleted);
	END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger rudar._before_update_prompts
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_prompts` BEFORE UPDATE ON `prompts` FOR EACH ROW BEGIN
	-- soft delete cascading
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      UPDATE similarities
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE prompt_id = NEW.id AND NOT(is_deleted);

      UPDATE answers
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE prompt_id = NEW.id AND NOT(is_deleted);

      UPDATE parameters
      SET prompt_id = NULL
      WHERE prompt_id = NEW.id;
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger rudar._before_update_reports
SET @OLDTMP_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_ZERO_IN_DATE,NO_ZERO_DATE,NO_ENGINE_SUBSTITUTION';
DELIMITER //
CREATE TRIGGER `_before_update_reports` BEFORE UPDATE ON `reports` FOR EACH ROW BEGIN
   -- If the parent is being soft deleted
   IF NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN
      -- Soft delete corresponding child rows in answers
      UPDATE answers
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND NOT(is_deleted);

      -- Soft delete corresponding child rows in blocks
      UPDATE blocks
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND NOT(is_deleted);

      -- Soft delete corresponding child rows in similarities
      UPDATE similarities
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND NOT(is_deleted);

      -- Soft delete corresponding child rows in report_parameters
      UPDATE report_parameters
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND NOT(is_deleted);

      -- Soft delete corresponding child rows in evaluations
      UPDATE evaluations
      SET deleted_at = CURRENT_TIMESTAMP
      WHERE report_id = NEW.id AND NOT(is_deleted);
   END IF;
END//
DELIMITER ;
SET SQL_MODE=@OLDTMP_SQL_MODE;

-- Dumping structure for trigger rudar._before_update_uoms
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
