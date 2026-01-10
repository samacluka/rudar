import logging
logger = logging.getLogger(__name__)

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
        validators: list = None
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
        
    def __repr__(self):
        return f"Column(db_column_name={self.db_column_name}, model_attr={self.model_attr}, from_db_placeholder={self.from_db_placeholder()}, to_db_placeholder={self.to_db_placeholder()}, transient={self.transient}, nullable={self.nullable})"

    def _default_from_db_placeholder(self):
        return f"{self.db_column_name} AS {self.model_attr}"

    def _default_to_db_placeholder(self):
        return "%s"

    def _default_from_db_mapper(self, value=None):
        return value

    def _default_to_db_mapper(self, value=None):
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