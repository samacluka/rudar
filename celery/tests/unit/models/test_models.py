import json

import pytest

from app.models import (
    Answer,
    Batch,
    Block,
    Constant,
    Conversion,
    DataType,
    Dimension,
    Evaluation,
    Expression,
    Parameter,
    Prompt,
    Report,
    ReportParameter,
    Similarity,
    Step,
    Task,
    TaskStatus,
    UOM,
)
from ...conftest import DummyConnection, DummyCursor


MODELS = (
    Answer,
    Batch,
    Block,
    Constant,
    Conversion,
    DataType,
    Dimension,
    Evaluation,
    Expression,
    Parameter,
    Prompt,
    Report,
    ReportParameter,
    Similarity,
    Step,
    Task,
    TaskStatus,
    UOM,
)


def reset_caches():
    for model in MODELS:
        model._db_columns = None
        model._all_columns = None
        model._batch_size = 100


@pytest.fixture(autouse=True)
def reset_model_caches():
    reset_caches()
    yield
    reset_caches()


@pytest.mark.parametrize(
    ("model_cls", "attrs", "expected_query", "expected_params"),
    [
        (
            Answer,
            {"report_id": None, "prompt_id": 2},
            "CALL _delete_answers_by_report_and_prompt(%s, %s);",
            (None, 2),
        ),
        (
            Block,
            {"report_id": None},
            "CALL _delete_blocks_by_report(%s);",
            (None,),
        ),
        (
            Evaluation,
            {"report_id": None, "expression_id": 5},
            "CALL _delete_evaluations_by_report_and_expression(%s, %s);",
            (None, 5),
        ),
        (
            ReportParameter,
            {"report_id": None, "parameter_id": 3},
            "CALL _delete_report_parameters_by_report_and_parameter(%s, %s);",
            (None, 3),
        ),
        (
            Similarity,
            {"report_id": None, "prompt_id": 7},
            "CALL _delete_similarities_by_report_and_prompt(%s, %s);",
            (None, 7),
        ),
    ],
)
def test_before_insert_hooks_skip_duplicate_when_values_missing(
    model_cls, attrs, expected_query, expected_params
):
    cursor = DummyCursor()
    connection = DummyConnection(cursor)

    instances = [model_cls(**attrs) for _ in range(2)]

    model_cls.beforeInsertHook(connection, instances)

    assert cursor.executed == [(expected_query, expected_params)]


@pytest.mark.parametrize(
    "kwargs",
    [
        {"request": {"foo": "bar"}},
        {"request_json": json.dumps({"foo": "bar"})},
    ],
)
def test_batch_request_roundtrip(kwargs):
    batch = Batch(**kwargs)

    assert batch.request["foo"] == "bar"
    assert json.loads(batch.request_json)["foo"] == "bar"


def test_block_embedding_property_switches_correctly():
    block = Block(embedding=[0] * 768)
    assert block.embedding == block.embedding_768

    block.embedding_768 = None
    block.embedding = [0] * 1024
    assert block.embedding_768 is None
    assert block.embedding == block.embedding_1024

    block.embedding_1024 = None
    block.embedding = [0] * 4096
    assert block.embedding_1024 is None
    assert block.embedding == block.embedding_4096

    block.embedding_4096 = None
    block.embedding = None
    assert block.embedding is None

    with pytest.raises(ValueError):
        block.embedding = [1, 2, 3]


@pytest.mark.parametrize(
    "model_cls, attributes",
    [
        (Constant, {"variable_name": "var", "display_name": "Display"}),
        (Conversion, {"expression": "x * 2"}),
        (DataType, {"name": "string"}),
        (Dimension, {"name": "length"}),
        (Evaluation, {"value": 0.5}),
        (Expression, {"expression": "x + 1"}),
        (Parameter, {"display_name": "param"}),
        (Prompt, {"name": "prompt"}),
        (Report, {"name": "report"}),
        (ReportParameter, {"string_value": "abc"}),
        (Similarity, {"relatedness": 0.9}),
        (Step, {"name": "step", "icon_name": "icon", "order_number": 1}),
        (TaskStatus, {"name": "queued", "description": "waiting"}),
        (UOM, {"name": "meter", "symbol": "m"}),
    ],
)
def test_model_initialization_assigns_attributes(model_cls, attributes):
    instance = model_cls(**attributes)
    for key, value in attributes.items():
        assert getattr(instance, key) == value


def test_report_note_helpers_handle_duplicates():
    report = Report(notes="")
    report.add_note("Body", "HEADER")
    report.add_note("Body", "HEADER")

    assert report.notes.count("HEADER") == 1
    assert "Body" in report.notes


def test_task_error_note_helpers_handle_duplicates():
    task = Task(error_notes="")
    task.add_error_note("Body", header="ERROR")
    task.add_error_note("Body", header="ERROR")

    assert task.error_notes.count("ERROR") == 1
    assert "Body" in task.error_notes


def test_task_save_error_note_calls_save(monkeypatch):
    captured = []

    def fake_save(instance):
        captured.append(instance)

    monkeypatch.setattr(Task, "save", fake_save)

    task = Task(error_notes="")
    task.save_error_note("note")

    assert captured == [task]
    assert "note" in task.error_notes


def test_report_save_note_calls_save(monkeypatch):
    captured = []

    def fake_save(instance):
        captured.append(instance)

    monkeypatch.setattr(Report, "save", fake_save)

    report = Report(notes="")
    report.save_note("note", "HEADER")

    assert captured == [report]
    assert "note" in report.notes


def test_uom_get_name_prefers_name_then_symbol():
    assert UOM(name="meter", symbol="m").get_name() == "meter"
    assert UOM(name=None, symbol="m").get_name() == "m"
    assert UOM().get_name() is None


def test_dimension_get_uoms_uses_uom_execute(monkeypatch):
    captured = {}

    def fake_execute(cls, query, params, raw=False):
        captured["query"] = query
        captured["params"] = params
        return ["uom"]

    monkeypatch.setattr(UOM, "execute_select_query", classmethod(fake_execute))

    result = Dimension.get_uoms(5)

    assert result == ["uom"]
    assert captured["params"] == (5,)


def test_dimension_get_uoms_with_none_returns_empty():
    assert Dimension.get_uoms(None) == []


def test_uom_get_by_name_returns_first_match(monkeypatch):
    calls = []

    def fake_execute(cls, query, params, raw=False):
        calls.append(params)
        return [UOM(name="meter")]

    monkeypatch.setattr(UOM, "execute_select_query", classmethod(fake_execute))

    result = UOM.get_by_name("meter")

    assert result.name == "meter"
    assert calls == [("meter", "meter")]


def test_uom_get_by_name_handles_none(monkeypatch):
    monkeypatch.setattr(
        UOM,
        "execute_select_query",
        classmethod(lambda cls, query, params, raw=False: []),
    )

    assert UOM.get_by_name(None) is None
    assert UOM.get_by_name("missing") is None


@pytest.mark.parametrize(
    "model_cls, expected_fragment",
    [
        (Prompt, "Prompt("),
        (Task, "Task("),
        (Similarity, "Similarity("),
    ],
)
def test_repr_methods_include_key_fields(model_cls, expected_fragment):
    assert expected_fragment in repr(model_cls())
