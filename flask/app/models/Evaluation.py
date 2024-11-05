import logging
logger = logging.getLogger(__name__)

from app.models.base import Base, Column

class Evaluation(Base):
    __tablename__ = 'evaluations'

    report_id = Column('report_id')
    expression_id = Column('expression_id')
    verified = Column('verified')
    value = Column('value')
    error_notes = Column('error_notes')
    order_number = Column('order_number')
    
    report = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, expression_id=None, verified=None, value=None, error_notes=None, order_number=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.expression_id = expression_id
        self.verified = verified
        self.value = value
        self.error_notes = error_notes
        self.order_number = order_number
        
    @classmethod
    def beforeInsertHook(cls, connection, insert_instances):
        logger.info(f"Deleting old evaluations by report and expression")
        cursor = connection.cursor()
        seen = set()
        update_query = f"CALL _delete_evaluations_by_report_and_expression(%s, %s);"
        for instance in insert_instances:
            values = (instance.report_id, instance.expression_id)
            if values in seen and not all(values):
                logger.info(f"Skipping deletion hook for: {values}")
                continue
            seen.add(values)
            cursor.execute(update_query, values)