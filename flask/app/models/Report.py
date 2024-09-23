from app.models.base import Base, Column

class Report(Base):
    __tablename__ = 'reports'

    path = Column('path')
    name = Column('name')
    is_ignored = Column('is_ignored')
    notes = Column('notes')
    
    def __init__(self, id=None, deleted_at=None, path=None, name=None, is_ignored=None, notes=None):
        super().__init__(id, deleted_at)
        self.path = path
        self.name = name
        self.is_ignored = is_ignored
        self.notes = notes
        
    def __repr__(self):
        return f"Report(path={self.path}, name={self.name}, is_ignored={self.is_ignored})"
    
    def add_note(self, note: str):
        self.notes = f"{self.notes}\n{note}" if self.notes is not None else f"{note}"
    
    def add_note_index(self, index: str):
        self.notes = f"{index}, {self.notes}" if self.notes is not None else f"{index}"
    
    def add_error_note(self, note: str):
        self.add_note_index("ERROR")
        self.add_note(note)