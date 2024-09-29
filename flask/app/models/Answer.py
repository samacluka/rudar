import logging
logger = logging.getLogger(__name__)

from app.models.base import Base, Column

class Answer(Base):
    __tablename__ = 'answers'

    batch_id = Column('batch_id')
    report_id = Column('report_id')
    prompt_id = Column('prompt_id')
    answer = Column('answer')
    processing_cost = Column('processing_cost')

    report = None
    prompt = None
    
    def __init__(self, id=None, deleted_at=None, batch_id=None, report_id=None, prompt_id=None, answer=None, processing_cost=None):
        super().__init__(id, deleted_at)
        self.batch_id = batch_id
        self.report_id = report_id
        self.prompt_id = prompt_id
        self.answer = answer
        self.processing_cost = processing_cost
        
    @classmethod
    def beforeInsertHook(cls, connection, insert_instances):
        logger.info(f"Deleting old answers by report and prompt")
        cursor = connection.cursor()
        seen = set()
        update_query = f"CALL _delete_answers_by_report_and_prompt(%s, %s);"
        for instance in insert_instances:
            values = (instance.report_id, instance.prompt_id)
            if values in seen and not all(values):
                logger.info(f"Skipping deletion hook for: {values}")
                continue
            seen.add(values)
            cursor.execute(update_query, values)