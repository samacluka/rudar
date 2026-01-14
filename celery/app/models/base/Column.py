import logging
logger = logging.getLogger(__name__)

import json
from datetime import datetime
from app.utils.validator_util import validate_date

class Column:
    def __init__(
        self,
        db_column_name: str,
        model_attr: str = None,
        from_db_placeholder: callable = None,
        to_db_placeholder: callable = None,
        from_db_mapper: callable = None,
        to_db_mapper: callable = None,
        transient: bool = False,
        nullable: bool = False,
        validators: list = None,
        max_length: int = None,
        is_date: bool = False,
        vector_size: int = None
    ):
        self.db_column_name = db_column_name
        self.model_attr = model_attr if model_attr is not None else db_column_name
        self.from_db_placeholder = from_db_placeholder if from_db_placeholder is not None else self._default_from_db_placeholder
        self.to_db_placeholder = to_db_placeholder if to_db_placeholder is not None else self._default_to_db_placeholder
        self.from_db_mapper = from_db_mapper if from_db_mapper is not None else self._default_from_db_mapper
        self.to_db_mapper = to_db_mapper if to_db_mapper is not None else self._default_to_db_mapper
        self.transient = transient
        self.nullable = nullable
        self.validators = validators if validators is not None else []
        self.max_length = max_length
        
        if is_date:
            if to_db_mapper is None: self.to_db_mapper = lambda dt: dt.strftime("%Y-%m-%d %H:%M:%S") if dt else None
            if from_db_mapper is None: self.from_db_mapper = lambda db_val: datetime.strptime(db_val, "%Y-%m-%d %H:%M:%S") if db_val else None
            if validators is None: self.validators = [validate_date]
                
        elif vector_size is not None and vector_size > 0:
            if to_db_placeholder is None: self.to_db_placeholder = lambda: "Vec_FromText(%s)"
            if from_db_placeholder is None: self.from_db_placeholder = lambda: f"VEC_ToText(`embedding_{vector_size}`) AS embedding_{vector_size}"
            if to_db_mapper is None: self.to_db_mapper = json.dumps
            if from_db_mapper is None: self.from_db_mapper = json.loads
            self.nullable=True
        
    def __repr__(self):
        return f"Column(db_column_name={self.db_column_name}, model_attr={self.model_attr}, transient={self.transient}, nullable={self.nullable})"

    def _default_from_db_placeholder(self):
        return f"{self.db_column_name} AS {self.model_attr}"

    def _default_to_db_placeholder(self):
        return "%s"

    def _default_from_db_mapper(self, value=None):
        return value

    def _default_to_db_mapper(self, value=None):
        if self.max_length is not None and value is not None:
            return value[:self.max_length]
        return value
    
    def validate(self, value) -> bool:
        errors = []
        for validator in self.validators:
            is_valid, error = validator(value)
            if not is_valid:
                errors.append(error)
        
        for err in errors:
            logger.error(err)
        
        return len(errors) == 0