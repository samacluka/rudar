class Column:
    def __init__(self, db_column_name: str, cls_attribute_name: str = None):
        self.db_column_name = db_column_name
        self.cls_attribute_name = cls_attribute_name
