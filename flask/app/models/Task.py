from app.models.base import Base, Column

class Task(Base):
    __tablename__ = 'tasks'

    cancelled_at = Column('cancelled_at')
    batch_id = Column('batch_id')
    report_id = Column('report_id')
    last_completed_step_id = Column('last_completed_step_id')
    task_status_id = Column('task_status_id')
    reviewed = Column('reviewed')
    error_notes = Column('error_notes')
    processing_milliseconds = Column('processing_milliseconds')
    processing_cost = Column('processing_cost')
    
    def __init__(self, id=None, deleted_at=None, cancelled_at=None, batch_id=None, report_id=None, last_completed_step_id=None, task_status_id=None, reviewed=None, error_notes=None, processing_milliseconds=None, processing_cost=None):
        super().__init__(id, deleted_at)
        self.cancelled_at = cancelled_at
        self.batch_id = batch_id
        self.report_id = report_id
        self.last_completed_step_id = last_completed_step_id
        self.task_status_id = task_status_id
        self.reviewed = reviewed
        self.error_notes = error_notes
        self.processing_milliseconds = processing_milliseconds
        self.processing_cost = processing_cost
        
    def __repr__(self):
        return f"Task(batch_id={self.batch_id}, report_id={self.report_id}, last_completed_step_id={self.last_completed_step_id}, task_status_id={self.task_status_id}, error_notes={self.error_notes}, processing_milliseconds={self.processing_milliseconds}, processing_cost={self.processing_cost})"
    
    def __add_error_note_body(self, note: str):
        loc = self.error_notes.find(note) if self.error_notes is not None else -1
        if loc == -1:
            self.error_notes = f"{self.error_notes}\n- {note}" if self.error_notes is not None else f"{note}"
    
    def __add_error_note_header(self, index: str):
        lines = self.error_notes.splitlines() if self.error_notes is not None else []
        if len(lines) == 0:
            lines.append("")
        
        index_str = lines[0]
        loc = index_str.find(index)
        
        if loc == -1:
            if index_str:
                index_str = f"{index_str}, {index}"
            else:
                index_str = index
        
        lines[0] = index_str
        self.error_notes = "\n".join(lines)

    
    def add_error_note(self, body: str, header: str = "ERROR"):
        self.__add_error_note_header(header)
        self.__add_error_note_body(body)
        
    def save_error_note(self, body: str, header: str = "ERROR"):
        self.add_error_note(body, header)
        self.save()