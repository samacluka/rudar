from app.models.base import Base, Column
from app.utils.crypto_util import sha256

class Similarity(Base):
    __tablename__ = 'similarities'

    report_id = Column('report_id')
    block_id = Column('block_id')
    prompt_id = Column('prompt_id')
    prompt_text = Column('prompt_text')
    hash = Column('hash')
    relatedness = Column('relatedness')

    report = None
    block = None
    prompt = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, block_id=None, prompt_id=None, prompt_text=None, hash=None, relatedness=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.block_id = block_id
        self.prompt_id = prompt_id
        self.prompt_text = prompt_text
        self.hash = hash
        self.relatedness = relatedness
        
    @property
    def prompt_text(self):
        return self.prompt_text

    @prompt_text.setter
    def prompt_text(self, value):
        self.prompt_text = value
        self.hash = sha256(value)