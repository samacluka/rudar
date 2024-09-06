from app.models.base import Base, Column

class Report(Base):
    __tablename__ = 'reports'

    path = Column('path')
    name = Column('name')
    report_status_id = Column('report_status_id')
    notes = Column('notes')
    is_ignored = Column('is_ignored')
    processing_milliseconds = Column('processing_milliseconds')
    processing_cost = Column('processing_cost')

    status = None
    
    def __init__(self, id=None, deleted_at=None, path=None, name=None, report_status_id=None, notes=None, is_ignored=None, processing_milliseconds=None, processing_cost=None):
        super().__init__(id, deleted_at)
        self.path = path
        self.name = name
        self.report_status_id = report_status_id
        self.notes = notes
        self.is_ignored = is_ignored
        self.processing_milliseconds = processing_milliseconds
        self.processing_cost = processing_cost