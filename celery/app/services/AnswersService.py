import logging
logger = logging.getLogger(__name__)

from typing import List, Dict

from app.models import Answer, Prompt, Report, Task
from app.services.AgentService import ask_and_save
from app.services.PromptsService import PromptsService
from app.services.ParametersService import ParametersService
from app.utils.db_util import get_db_connection

class AnswersService:

    @staticmethod
    def generate_and_save_answers(batch_id: int, prompt_ids: List[int], report: Report, task: Task):
        costs = Prompt.for_each_in(
            PromptsService.get_unverified_prompts,
            {"report_id": report.id, "prompt_ids": prompt_ids, "offset": 0, "limit": 100},
            AnswersService._for_each_prompt,
            {"batch_id": batch_id, "prompts": [], "report": report, "task": task},
            results_kw="prompts"
        )
        return sum(costs)
        
    @staticmethod
    def _for_each_prompt(batch_id: int, prompts: List[Prompt], report: Report, task: Task):
        AnswersService.populate_chained_answers(report.id, prompts)
        total_cost = 0
        for prompt in prompts:
            prompt.parameters = ParametersService.get_unverified_parameters_for_prompt(report, prompt)
            cost = ask_and_save(batch_id, prompt, report, task)
            total_cost += cost if cost is not None else 0
        return total_cost

    @staticmethod
    def populate_chained_answers(report_id: int, prompts: List[Prompt]) -> List[Prompt]:
        if not prompts:
            return []

        prompt_ids = [prompt.id for prompt in prompts if prompt and prompt.id]
        if not prompt_ids:
            for prompt in prompts:
                prompt.chained_answers = []
            return prompts

        chained_answers_map = AnswersService.get_chained_answers_map(report_id, prompt_ids)
        for prompt in prompts:
            prompt.chained_answers = chained_answers_map.get(prompt.id, [])

        return prompts

    @staticmethod
    def get_chained_answers_map(report_id: int, prompt_ids: List[int]) -> Dict[int, List[Answer]]:
        if not prompt_ids:
            return {}

        with get_db_connection() as connection:
            if connection is None:
                logger.error("Couldn't establish database connection")
                return {}

            cursor = None
            try:
                cursor = connection.cursor(dictionary=True)

                answer_alias = "a"
                answer_prefix = "answer_"
                answer_columns = Answer.get_columns()
                answer_columns_sql = [f"{answer_alias}.{column.db_column_name} AS {answer_prefix}{column.db_column_name}" for column in answer_columns.values()]
                answer_columns_sql = ', '.join(answer_columns_sql)
                answer_fieldmap = {f"{answer_prefix}{column.db_column_name}": column.model_attr for column in answer_columns.values()}

                prompt_alias = "p"
                prompt_prefix = "prompt_"
                prompt_columns = Prompt.get_columns()
                prompt_columns_sql = [f"{prompt_alias}.{column.db_column_name} AS {prompt_prefix}{column.db_column_name}" for column in prompt_columns.values()]
                prompt_columns_sql = ', '.join(prompt_columns_sql)
                prompt_fieldmap = {f"{prompt_prefix}{column.db_column_name}": column.model_attr for column in prompt_columns.values()}

                placeholders = ', '.join(['%s'] * len(prompt_ids))
                query = f"""
                    SELECT {answer_columns_sql}, {prompt_columns_sql}, pc.prompt_id AS base_prompt_id
                    FROM answers AS {answer_alias}
                    JOIN prompt_chains pc ON {answer_alias}.prompt_id = pc.chained_prompt_id AND pc.is_deleted = 0
                    LEFT JOIN prompts AS {prompt_alias} ON {prompt_alias}.id = {answer_alias}.prompt_id AND {prompt_alias}.is_deleted = 0
                    WHERE {answer_alias}.is_deleted = 0
                    AND {answer_alias}.report_id = %s
                    AND pc.prompt_id IN ({placeholders})
                    ORDER BY pc.prompt_id, {answer_alias}.prompt_id, {answer_alias}.verified DESC, {answer_alias}.id DESC
                """

                params = [report_id] + prompt_ids
                cursor.execute(query, params)
                rows = cursor.fetchall()

                chained_answers: Dict[int, List[Answer]] = {prompt_id: [] for prompt_id in prompt_ids}
                seen_pairs = set()

                for row in rows:
                    base_prompt_id = row.get("base_prompt_id")
                    answer_prompt_id = row.get(f"{answer_prefix}prompt_id")
                    if base_prompt_id is None or answer_prompt_id is None:
                        continue

                    pair_key = (base_prompt_id, answer_prompt_id)
                    if pair_key in seen_pairs:
                        continue

                    answer_data = {answer_fieldmap[col]: row[col] for col in answer_fieldmap if col in row}
                    answer = Answer(**answer_data)
                    if answer.answer is None or str(answer.answer).strip() == "":
                        continue

                    prompt_data = {prompt_fieldmap[col]: row[col] for col in prompt_fieldmap if col in row}
                    if any(value is not None for value in prompt_data.values()):
                        chained_prompt = Prompt(**prompt_data)
                        answer.prompt = chained_prompt

                    chained_answers.setdefault(base_prompt_id, []).append(answer)
                    seen_pairs.add(pair_key)

                return chained_answers
            except Exception as e:
                logger.error(f"Error fetching chained prompt answers. {e}")
                return {}
            finally:
                if cursor:
                    cursor.close()

        