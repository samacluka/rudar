ALTER TABLE prompts
ADD COLUMN llm_output_format TEXT DEFAULT NULL COLLATE 'utf8mb4_general_ci'
AFTER llm_prompt