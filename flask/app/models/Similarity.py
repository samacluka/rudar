import logging
logger = logging.getLogger(__name__)

from app.models.base import Base, Column
from app.utils.crypto_util import sha256

class Similarity(Base):
    __tablename__ = 'similarities'

    report_id = Column('report_id')
    block_id = Column('block_id')
    prompt_id = Column('prompt_id')
    relatedness = Column('relatedness')

    report = None
    block = None
    prompt = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, block_id=None, prompt_id=None, relatedness=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.block_id = block_id
        self.prompt_id = prompt_id        
        self.relatedness = relatedness
        
    def __repr__(self):
        return f"Similarity(report_id={self.report_id}, block_id={self.block_id}, prompt_id={self.prompt_id}, relatedness={self.relatedness})"
        
    @classmethod
    def beforeInsertHook(cls, connection, insert_instances):
        logger.info(f"Deleting old similarities by report and prompt")
        cursor = connection.cursor()
        seen = set()
        update_query = f"CALL _delete_similarities_by_report_and_prompt(%s, %s);"
        for instance in insert_instances:
            values = (instance.report_id, instance.prompt_id)
            if values in seen and not all(values):
                logger.info(f"Skipping deletion hook for: {values}")
                continue
            seen.add(values)
            cursor.execute(update_query, values)