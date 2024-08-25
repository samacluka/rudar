import pandas as pd
from sqlalchemy import Column, TIMESTAMP
from flask import g
from app.config.database import db

class Base(db.Model):
    __abstract__ = True  # Ensures no table is created for this base class
    
    deleted_at = Column(TIMESTAMP)

    def save(self):
        """Save the current instance to the database."""
        g.db_session.add(self)
        g.db_session.commit()

    def delete(self):
        """Delete the current instance from the database."""
        g.db_session.delete(self)
        g.db_session.commit()

    def from_dict(self, data_dict):
        """Populate the model's fields from a dictionary."""
        for key, value in data_dict.items():
            if hasattr(self, key):
                setattr(self, key, value)

    @classmethod
    def from_dict_list(cls, dict_list):
        """Create a list of model instances from a list of dictionaries."""
        instances = []
        for data_dict in dict_list:
            instance = cls()  # Create a new instance of the model (cls refers to the subclass)
            instance.from_dict(data_dict)  # Populate the instance
            instances.append(instance)
        return instances

    @classmethod
    def from_dataframe(cls, df: pd.DataFrame):
        """Create a list of model instances from a pandas DataFrame."""
        instances = []
        for _, row in df.iterrows():
            instance = cls()  # Create a new instance of the model (cls refers to the subclass)
            instance.from_dict(row.to_dict())  # Populate the instance using the from_dict method
            instances.append(instance)
        return instances
