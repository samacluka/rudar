from app.models.base import Base, Column

class Evaluation(Base):
    __tablename__ = 'evaluations'

    report_id = Column('report_id')
    expression_id = Column('expression_id')
    value = Column('value')
    error_notes = Column('error_notes')
    order_number = Column('order_number')
    
    report = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, expression_id=None, value=None, error_notes=None, order_number=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.expression_id = expression_id
        self.value = value
        self.error_notes = error_notes
        self.order_number = order_number
        
    @classmethod
    def beforeInsertHook(self, connection, insert_instances):
        cursor = connection.cursor()
        for instance in insert_instances:
            values = (instance.report_id, instance.expression_id)
            update_query = f"CALL _soft_delete_evaluations_by_report_and_expression(%s, %s);"
            cursor.execute(update_query, values)