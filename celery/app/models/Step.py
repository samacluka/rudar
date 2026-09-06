from app.models.base import Base, Column

class Step(Base):
    __tablename__ = 'steps'
    
    REPORT_DISSECTION = 1
    EMBEDDING_GENERATION = 2
    ANSWERS_EXTRACTION = 3
    EXPRESSION_EVALUATION = 4

    # Step-specific RabbitMQ queues (used in Java & Python)
    STEP_QUEUE_MAP = {
        REPORT_DISSECTION: "step_1_report_dissection",
        EMBEDDING_GENERATION: "step_2_embedding_generation",
        ANSWERS_EXTRACTION: "step_3_answers_extraction",
        EXPRESSION_EVALUATION: "step_4_expression_evaluation",
    }

    # Celery task names (Python only, but referenced in Java headers)
    STEP_TASK_MAP = {
        REPORT_DISSECTION: "process_step_1_report_dissection",
        EMBEDDING_GENERATION: "process_step_2_embedding_generation",
        ANSWERS_EXTRACTION: "process_step_3_answers_extraction",
        EXPRESSION_EVALUATION: "process_step_4_expression_evaluation",
    }

    name = Column('name')
    icon_name = Column('icon_name')
    order_number = Column('order_number')
    
    def __init__(self, id=None, deleted_at=None, name=None, icon_name=None, order_number=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.icon_name = icon_name
        self.order_number = order_number

    @classmethod
    def get_queue_name(cls, step_id):
        return cls.STEP_QUEUE_MAP.get(step_id)

    @classmethod
    def get_task_name(cls, step_id):
        return cls.STEP_TASK_MAP.get(step_id)

    @classmethod
    def get_step_name(cls, step_id):
        step_names = {
            cls.REPORT_DISSECTION: "Report Dissection",
            cls.EMBEDDING_GENERATION: "Embedding Generation",
            cls.ANSWERS_EXTRACTION: "Answers Extraction",
            cls.EXPRESSION_EVALUATION: "Expression Evaluation",
        }
        return step_names.get(step_id, f"Unknown Step {step_id}")