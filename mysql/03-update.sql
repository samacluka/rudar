ALTER TABLE `evaluations` 
    ADD COLUMN `verified` TINYINT(1) UNSIGNED NOT NULL DEFAULT 0 AFTER `expression_id`;

CREATE TABLE `prompt_groups` (
	`id` BIGINT(20) UNSIGNED NOT NULL AUTO_INCREMENT,
	`created_at` TIMESTAMP NOT NULL DEFAULT current_timestamp(),
	`updated_at` TIMESTAMP NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
	`deleted_at` TIMESTAMP NULL DEFAULT NULL,
	`name` VARCHAR(100) NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
	`order_number` INT(10) UNSIGNED NOT NULL,
	PRIMARY KEY (`id`) USING BTREE
)
COLLATE='utf8mb4_general_ci'
ENGINE=InnoDB;

ALTER TABLE `prompts`
	ADD COLUMN `prompt_group_id` BIGINT(20) UNSIGNED NULL DEFAULT NULL AFTER `name`,
	ADD INDEX `prompt_group_id` (`prompt_group_id`),
	ADD CONSTRAINT `FK_prompt_prompt_group` FOREIGN KEY (`prompt_group_id`) REFERENCES `prompt_groups` (`id`) ON UPDATE NO ACTION ON DELETE SET NULL;

ALTER TABLE `tasks`
	ADD COLUMN `reviewed` TINYINT(1) UNSIGNED NOT NULL DEFAULT 0 AFTER `task_status_id`;


--------------------------------------------------------------------------------------------
ALTER TABLE `filters` DROP COLUMN `hash`;
ALTER TABLE `blocks` DROP COLUMN `hash`;