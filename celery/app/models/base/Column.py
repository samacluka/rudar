class Column:
    def __init__(self, field_name: str, aliased_name: str = None):
        self.field_name = field_name
        self.aliased_name = aliased_name if aliased_name is not None else field_name
