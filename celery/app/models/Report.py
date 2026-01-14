from app.models.base import Base, Column

class Report(Base):
    __tablename__ = 'reports'

    path = Column('path')
    name = Column('name')
    is_ignored = Column('is_ignored')
    notes = Column('notes', max_length=1000)
    
    def __init__(self, id=None, deleted_at=None, path=None, name=None, is_ignored=None, notes=None):
        super().__init__(id, deleted_at)
        self.path = path
        self.name = name
        self.is_ignored = is_ignored
        self.notes = notes
        
    def __repr__(self):
        return f"Report(path={self.path}, name={self.name}, is_ignored={self.is_ignored})"
    
    def __add_note_body(self, body: str):
        if body is None:
            return
        
        loc = self.notes.find(body) if self.notes is not None else -1
        if loc == -1:
            self.notes = f"{self.notes}\n- {body}" if self.notes is not None else f"{body}"
    
    def __add_note_header(self, header: str):
        if header is None:
            return
        
        lines = self.notes.splitlines() if self.notes is not None else []
        if len(lines) == 0:
            lines.append("")
        
        header_line = lines[0]
        loc = header_line.find(header)
        
        if loc == -1:
            if header_line:
                header_line = f"{header_line}, {header}"
            else:
                header_line = header
        
        lines[0] = header_line
        self.notes = "\n".join(lines)

    
    def add_note(self, body: str, header: str):
        self.__add_note_header(header)
        self.__add_note_body(body)
        
    def save_note(self, body: str, header: str):
        self.add_note(body, header)
        self.save()