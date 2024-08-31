from app.models.base import Base, Column

class Answer(Base):
    __tablename__ = 'answers'

    report_id = Column('reports_id')
    prompt_id = Column('prompts_id')
    prompt_text = Column('prompt_text')
    answer = Column('answer')

    report = None
    prompt = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, prompt_id=None, prompt_text=None, answer=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.prompt_id = prompt_id
        self.prompt_text = prompt_text
        self.answer = answer