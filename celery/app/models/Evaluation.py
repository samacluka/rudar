import logging
logger = logging.getLogger(__name__)

from app.models.base import Base, Column

class Evaluation(Base):
    __tablename__ = 'evaluations'

    report_id = Column('report_id')
    expression_id = Column('expression_id')
    data_type_id = Column('data_type_id')
    verified = Column('verified')
    date_value = Column('date_value', is_date=True)
    string_value = Column('string_value')
    number_value = Column('number_value')
    boolean_value = Column('boolean_value')
    error_notes = Column('error_notes', max_length=300)
    order_number = Column('order_number')
    
    report = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, expression_id=None, data_type_id=None, verified=None, date_value=None, string_value=None, number_value=None, boolean_value=None, error_notes=None, order_number=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.expression_id = expression_id
        self.data_type_id = data_type_id
        self.verified = verified
        self.date_value = date_value
        self.string_value = string_value
        self.number_value = number_value
        self.boolean_value = boolean_value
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