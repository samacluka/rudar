import importlib
from types import SimpleNamespace

import pytest


@pytest.fixture
def units_util_module():
    module = importlib.import_module("app.utils.units_util")
    return module


def _make_task():
    task = SimpleNamespace(notes=[])

    def save_error(message):
        task.notes.append(message)

    task.save_error_note = save_error
    return task


def test_converter_returns_same_value_when_uoms_equal(monkeypatch, units_util_module):
    module = units_util_module
    task = _make_task()

    from_uom = SimpleNamespace(id=1, name="from")
    to_uom = SimpleNamespace(id=1, name="to")

    called = False

    def fail_if_called(*args, **kwargs):  # pragma: no cover
        nonlocal called
        called = True
        return 0

    monkeypatch.setattr(module.ExpressionsUtil, "evaluate_conversions", fail_if_called)

    result = module.converter(5.0, from_uom, to_uom, task)

    assert result == 5.0
    assert called is False


@pytest.mark.parametrize("from_uom,to_uom,value,error_message", [
    (None, SimpleNamespace(id=2, name="to"), 1.0, "From-Unit cannot be None"),
    (SimpleNamespace(id=None, name="from"), SimpleNamespace(id=2, name="to"), 1.0, "From-Unit cannot be None"),
    (SimpleNamespace(id=1, name="from"), None, 1.0, "To-Unit cannot be None"),
    (SimpleNamespace(id=1, name="from"), SimpleNamespace(id=None, name="to"), 1.0, "To-Unit cannot be None"),
])
def test_converter_validates_inputs(from_uom, to_uom, value, error_message, units_util_module):
    module = units_util_module
    task = _make_task()

    with pytest.raises(ValueError) as excinfo:
        module.converter(value, from_uom, to_uom, task)

    assert error_message in str(excinfo.value)


def test_converter_raises_when_no_path(monkeypatch, units_util_module):
    module = units_util_module
    task = _make_task()

    from_uom = SimpleNamespace(id=1, name="from")
    to_uom = SimpleNamespace(id=3, name="to")

    monkeypatch.setattr(module, "get_by_conversions_leading_to", lambda _id, clazz: [])
    monkeypatch.setattr(module.ExpressionsUtil, "evaluate_conversions", lambda *_: pytest.fail("Should not evaluate conversions"))

    with pytest.raises(ValueError) as excinfo:
        module.converter(2.0, from_uom, to_uom, task)

    assert "No possible path" in str(excinfo.value)


def test_converter_successful_path(monkeypatch, units_util_module):
    module = units_util_module
    task = _make_task()

    from_uom = SimpleNamespace(id=1, name="from")
    to_uom = SimpleNamespace(id=3, name="to")

    conversions = [
        SimpleNamespace(from_uom_id=1, to_uom_id=2, expression="$x + 1"),
        SimpleNamespace(from_uom_id=2, to_uom_id=3, expression="$x * 2"),
    ]

    monkeypatch.setattr(module, "get_by_conversions_leading_to", lambda _id, clazz: conversions)

    captured = {}

    def fake_eval(value, conv_path, task_arg):
        captured["value"] = value
        captured["path"] = conv_path
        captured["task"] = task_arg
        return 42.0

    monkeypatch.setattr(module.ExpressionsUtil, "evaluate_conversions", fake_eval)

    result = module.converter(5.0, from_uom, to_uom, task)

    assert result == 42.0
    assert captured["value"] == 5.0
    assert captured["path"] == conversions
    assert captured["task"] is task


def test_find_conversion_path_returns_sequence(units_util_module):
    module = units_util_module

    conversions = [
        SimpleNamespace(from_uom_id=1, to_uom_id=2),
        SimpleNamespace(from_uom_id=2, to_uom_id=3),
        SimpleNamespace(from_uom_id=3, to_uom_id=4),
    ]

    path = module.find_conversion_path(conversions, 1, 4)

    assert len(path) == 3
    assert path[0].from_uom_id == 1
    assert path[-1].to_uom_id == 4


def test_find_conversion_path_returns_none_when_unreachable(units_util_module):
    module = units_util_module

    conversions = [
        SimpleNamespace(from_uom_id=1, to_uom_id=2),
        SimpleNamespace(from_uom_id=5, to_uom_id=6),
    ]

    assert module.find_conversion_path(conversions, 1, 4) is None


@pytest.mark.parametrize("clazz, attribute", [
    ("uom", "execute_select_query"),
    ("conversion", "execute_select_query"),
])
def test_get_by_conversions_calls_correct_model(monkeypatch, clazz, attribute, units_util_module):
    module = units_util_module

    recorded = {}

    def fake_execute(query, params):
        recorded["query"] = query
        recorded["params"] = params
        return ["rows"]

    dummy_model = SimpleNamespace(execute_select_query=fake_execute)

    if clazz == "uom":
        monkeypatch.setattr(module, "UOM", dummy_model)
    else:
        monkeypatch.setattr(module, "Conversion", dummy_model)

    result = module.get_by_conversions_leading_to(5, clazz)

    assert result == ["rows"]
    assert recorded["params"] == (5,)
    assert isinstance(recorded["query"], str)
    assert recorded["query"]


def test_get_by_conversions_invalid_class_raises(units_util_module):
    module = units_util_module

    with pytest.raises(ValueError):
        module.get_by_conversions_leading_to(1, "invalid")


def test_get_by_conversions_returns_empty_when_id_none(units_util_module):
    module = units_util_module

    assert module.get_by_conversions_leading_to(None, "uom") == []
