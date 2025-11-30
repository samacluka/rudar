import pytest

from app.models.base import Base, Column
from ....conftest import DummyCursor


class SampleModel(Base):
    __tablename__ = "samples"

    name = Column("name")
    optional = Column("optional", nullable=True)
    transient_value = Column("transient_value", transient=True)

    @classmethod
    def beforeInsertHook(cls, connection, insert_instances):
        return None


@pytest.fixture(autouse=True)
def reset_sample_model():
    SampleModel._db_columns = None
    SampleModel._all_columns = None
    SampleModel._batch_size = 100
    yield
    SampleModel._db_columns = None
    SampleModel._all_columns = None
    SampleModel._batch_size = 100


def test_get_columns_handles_transient():
    columns = SampleModel.get_columns()
    assert set(columns.keys()) == {"id", "deleted_at", "name", "optional"}

    all_columns = SampleModel.get_columns(include_transient=True)
    assert set(all_columns.keys()) == {"id", "deleted_at", "name", "optional", "transient_value"}


def test_get_columns_caching(reset_base_column_cache):
    first = SampleModel.get_columns()
    SampleModel.name = Column("name")  # change attribute to verify cache reuse
    second = SampleModel.get_columns()
    assert first is second


def test_get_columns_string(reset_base_column_cache):
    result = SampleModel._get_columns_str()
    assert "id AS id" in result
    assert "deleted_at AS deleted_at" in result
    assert "name AS name" in result
    assert "optional AS optional" in result


def test_execute_select_query_returns_instances(patch_get_db_connection, reset_base_column_cache):
    result_rows = [[{"id": 1, "name": "Alpha", "optional": "maybe"}]]
    cursor = DummyCursor(results=result_rows)
    patch_get_db_connection(cursor)

    models = SampleModel.execute_select_query("SELECT $columns$ FROM $table_name$ WHERE id = %s", [1])

    assert len(models) == 1
    instance = models[0]
    assert isinstance(instance, SampleModel)
    assert instance.id == 1
    assert instance.name == "Alpha"
    assert (
        cursor.executed[0][0]
        == "SELECT id AS id, deleted_at AS deleted_at, name AS name, optional AS optional FROM samples WHERE id = %s"
    )


def test_execute_select_query_raw(patch_get_db_connection, reset_base_column_cache):
    rows = [[{"id": 2, "name": "Beta"}]]
    cursor = DummyCursor(results=rows)
    patch_get_db_connection(cursor)

    data = SampleModel.execute_select_query("SELECT $columns$ FROM $table_name$", [], raw=True)

    assert data == rows[0]
    assert cursor.executed[0][0] == "SELECT id AS id, deleted_at AS deleted_at, name AS name, optional AS optional FROM samples"


def test_execute_select_query_in_batches(patch_get_db_connection, reset_base_column_cache):
    SampleModel._batch_size = 2
    rows = [[{"id": 1, "name": "Alpha", "optional": None}], []]
    cursor = DummyCursor(results=rows)
    patch_get_db_connection(cursor)

    query_template = "SELECT $columns$ FROM $table_name$ LIMIT $limit$ OFFSET $offset$"
    models = SampleModel.execute_select_query_in_batches(query_template, [])

    assert len(models) == 1
    assert models[0].name == "Alpha"
    assert (
        cursor.executed[0][0]
        == "SELECT id AS id, deleted_at AS deleted_at, name AS name, optional AS optional FROM samples LIMIT 2 OFFSET 0"
    )
    assert (
        cursor.executed[1][0]
        == "SELECT id AS id, deleted_at AS deleted_at, name AS name, optional AS optional FROM samples LIMIT 2 OFFSET 2"
    )


class RecordingCursor(DummyCursor):
    def __init__(self, lastrowid_sequence=None):
        super().__init__(results=None)
        self._lastrowid_iter = iter(lastrowid_sequence or [])

    def execute(self, query, params):
        super().execute(query, params)
        try:
            self.lastrowid = next(self._lastrowid_iter)
        except StopIteration:
            pass


def test_save_all_insert_and_update(patch_get_db_connection, monkeypatch, reset_base_column_cache):
    cursor = RecordingCursor(lastrowid_sequence=[123])
    connection = patch_get_db_connection(cursor)

    new_instance = SampleModel()
    new_instance.name = "New"
    new_instance.optional = None

    existing_instance = SampleModel()
    existing_instance.id = 5
    existing_instance.name = "Existing"
    existing_instance.optional = "Present"

    hook_calls = []

    def fake_before_insert(cls, conn, instances):
        hook_calls.append((conn, instances))

    monkeypatch.setattr(SampleModel, "beforeInsertHook", classmethod(fake_before_insert))

    saved = SampleModel.saveAll([new_instance, existing_instance])

    assert saved == [new_instance, existing_instance]
    assert new_instance.id == 123
    assert existing_instance.id == 5

    assert connection.transaction_started is True
    assert connection.committed is True
    assert connection.rolled_back is False

    assert cursor.executed[0][0].startswith("INSERT INTO samples (")
    assert "name" in cursor.executed[0][0]
    assert "VALUES" in cursor.executed[0][0]
    assert cursor.executed[0][1][cursor.executed[0][0].split("(")[1].split(")")[0].split(",").index(" name")] == "New"

    assert cursor.executed[1][0].startswith("UPDATE samples SET")
    assert cursor.executed[1][1][-1] == 5

    assert hook_calls == [(connection, [new_instance])]


def test_save_calls_save_all(monkeypatch):
    instance = SampleModel()
    instance.name = "Solo"

    saved_instances = []

    def fake_save_all(instances):
        saved_instances.extend(instances)
        return instances

    monkeypatch.setattr(SampleModel, "saveAll", classmethod(lambda cls, instances: fake_save_all(instances)))

    assert instance.save() is instance
    assert saved_instances == [instance]


def test_delete_methods(monkeypatch):
    captured = []

    def fake_execute(query, params):
        captured.append((query, params))
        return []

    monkeypatch.setattr(
        SampleModel,
        "execute_select_query",
        classmethod(lambda cls, query, params: fake_execute(query, params)),
    )

    instances = []
    for idx in (1, 2, 3):
        inst = SampleModel()
        inst.id = idx
        instances.append(inst)

    SampleModel.deleteAll(instances)
    assert captured[-1][0].startswith("DELETE FROM $table_name$")

    captured.clear()
    SampleModel.deleteById(5)
    assert captured[-1][1] == (5,)

    captured.clear()
    SampleModel.deleteByIds([7, 8], hard=False)
    assert captured[-1][0].startswith("UPDATE $table_name$ SET deleted_at = CURRENT_TIMESTAMP()")
    assert captured[-1][1] == (7, 8)


def test_for_each_in_batches():
    calls = []

    def query_method(offset, limit):
        data = {
            (0, 2): ["a", "b"],
            (2, 2): ["c"],
            (4, 2): [],
        }
        return data.get((offset, limit), [])

    def task_method(results):
        calls.append(list(results))
        return len(results)

    outputs = SampleModel.for_each_in(
        query_method=query_method,
        query_kwargs={},
        task_method=task_method,
        task_kwargs={},
        batch_size=2,
        results_kw="results",
    )

    assert outputs == [2, 1]
    assert calls == [["a", "b"], ["c"]]


def test_dict_conversions():
    instance = SampleModel()
    instance.id = 10
    instance.name = "Alpha"
    instance.optional = "Maybe"
    instance.transient_value = "Transient"

    data = instance.to_dict()
    assert data["id"] == 10
    assert data["name"] == "Alpha"
    assert data["optional"] == "Maybe"
    assert data["transient_value"] == "Transient"

    rebuilt = SampleModel.from_dict(data)
    assert rebuilt.id == 10
    assert rebuilt.name == "Alpha"

    list_dict = SampleModel.to_dict_list([instance])
    assert list_dict == [data]

    rebuilt_list = SampleModel.from_dict_list([data])
    assert rebuilt_list[0].name == "Alpha"


def test_mysql_dict_conversions(reset_base_column_cache):
    data = {"id": 11, "name": "Beta", "optional": "Yes"}
    instance = SampleModel.from_mysql_dict(data)
    assert isinstance(instance, SampleModel)
    assert instance.name == "Beta"

    instances = SampleModel.from_mysql_dict_list([data])
    assert len(instances) == 1
    assert instances[0].optional == "Yes"

    assert SampleModel.from_mysql_dict(None) is None
