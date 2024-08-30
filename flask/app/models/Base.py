import pandas as pd
from sqlalchemy import Column, TIMESTAMP
from app import db, get_db_session

class Base(db.Model):
    __abstract__ = True  # Ensures no table is created for this base class
    
    deleted_at = Column(TIMESTAMP)

    def save(self):
        """Save the current instance to the database."""
        session = get_db_session()
        try:
            session.add(self)
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error saving instance: {e}")
            return None

    def delete(self):
        """Delete the current instance from the database."""
        session = get_db_session()
        try:
            session.delete(self)
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error deleting instance: {e}")
            return None

    @classmethod
    def getById(cls, id):
        """Fetch an instance by its ID."""
        session = get_db_session()
        try:
            instance = session.query(cls).get(id)
            return instance
        except Exception as e:
            print(f"Error fetching instance by ID: {e}")
            return None

    @classmethod
    def getAll(cls):
        """Fetch all instances of the model."""
        session = get_db_session()
        try:
            instances = session.query(cls).all()
            return instances
        except Exception as e:
            print(f"Error fetching all instances: {e}")
            return None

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
