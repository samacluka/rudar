from app.models.base import Base, Column

class Report(Base):
    __tablename__ = 'reports'

    path = Column('path')
    name = Column('name')
    report_status_id = Column('report_status_id')
    notes = Column('notes')
    is_ignored = Column('is_ignored')

    status = None
    
    def __init__(self, id=None, deleted_at=None, path=None, name=None, report_status_id=None, notes=None, is_ignored=None):
        super().__init__(id, deleted_at)
        self.path = path
        self.name = name
        self.report_status_id = report_status_id
        self.notes = notes
        self.is_ignored = is_ignored