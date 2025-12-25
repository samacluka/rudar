import pytest

from app.models.base import Column


def test_column_defaults():
    column = Column("db_name")

    assert column.db_column_name == "db_name"
    assert column.model_attr == "db_name"
    assert column.from_db_placeholder() == "db_name AS db_name"
    assert column.to_db_placeholder() == "%s"
    assert column.from_db_mapper("value") == "value"
    assert column.to_db_mapper("value") == "value"
    assert column.transient is False
    assert column.nullable is False


def test_column_custom_behaviour():
    column = Column(
        "db_name",
        model_attr="model",
        from_db_placeholder=lambda: "db AS model",
        to_db_placeholder=lambda: "custom",
        from_db_mapper=lambda value: value.upper(),
        to_db_mapper=lambda value: value.lower(),
        transient=True,
        nullable=True,
    )

    assert column.model_attr == "model"
    assert column.from_db_placeholder() == "db AS model"
    assert column.to_db_placeholder() == "custom"
    assert column.from_db_mapper("Ab") == "AB"
    assert column.to_db_mapper("AB") == "ab"
    assert column.transient is True
    assert column.nullable is True
    assert "Column(db_column_name=db_name" in repr(column)
