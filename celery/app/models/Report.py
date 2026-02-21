from app.models.base import Base, Column

class Report(Base):
    __tablename__ = 'reports'

    path = Column('path')
    name = Column('name')
    notes = Column('notes', max_length=1000)
    has_blocks = Column('has_blocks')
    has_embeddings = Column('has_embeddings')
    
    def __init__(self, id=None, deleted_at=None, path=None, name=None, notes=None, has_blocks=None, has_embeddings=None):
        super().__init__(id, deleted_at)
        self.path = path
        self.name = name
        self.notes = notes
        self.has_blocks = has_blocks
        self.has_embeddings = has_embeddings
        
    def __repr__(self):
        return f"Report(id={self.id}, path={self.path}, name={self.name}, note_len={None if self.notes is None else len(self.notes)}, has_blocks={self.has_blocks}, has_embeddings={self.has_embeddings})"
    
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