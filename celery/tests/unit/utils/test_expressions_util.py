import importlib
import sys
import math
from types import SimpleNamespace

import pytest


@pytest.fixture
def expressions_util_module(monkeypatch):
    # Use a fresh copy of the module so earlier stubs from other test modules
    # (e.g. services tests) do not override the behavior under test here.
    # Some service tests create stub "app" / "app.utils" packages using a
    # custom _ensure helper; detect those via the __test_stub__ flag and
    # remove them so Python can import the real package from the project.
    for name in ("app.utils.expressions_util", "app.utils", "app"):
        mod = sys.modules.get(name)
        if mod is not None and getattr(mod, "__test_stub__", False):
            sys.modules.pop(name, None)
        elif name == "app.utils.expressions_util":
            # Always drop the leaf module so we get a clean reload.
            sys.modules.pop(name, None)

    module = importlib.import_module("app.utils.expressions_util")
    return module, module.ExpressionsUtil


def test_get_variables_sorts_by_length(expressions_util_module):
    module, ExpressionsUtil = expressions_util_module

    variables = ExpressionsUtil.get_variables("$total + $x + $another_var")

    assert variables == ["another_var", "total", "x"]


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("sin(0) + 2 ^ 3 + 4 / 2 - 1", 9.0),
        ("-3 + 5 * (2 + 1)", 12.0),
    ],
)
def test_evaluate_expression_computes(expression, expected, expressions_util_module):
    module, ExpressionsUtil = expressions_util_module

    result = ExpressionsUtil.evaluate_expression(expression)

    assert pytest.approx(result, rel=1e-6) == expected


def test_evaluate_raises_for_missing_variable(expressions_util_module):
    module, ExpressionsUtil = expressions_util_module

    with pytest.raises(ValueError) as excinfo:
        ExpressionsUtil.evaluate({"x": 1}, "$missing + 1")

    assert "Variable missing" in str(excinfo.value)


def test_evaluate_expressions_builds_results(monkeypatch, expressions_util_module):
    module, ExpressionsUtil = expressions_util_module

    class DummyEvaluation:
        def __init__(self):
            self.expression_id = None
            self.value = None
            self.error_notes = None
            self.order_number = None

    monkeypatch.setattr(module, "Evaluation", DummyEvaluation)

    task = SimpleNamespace(notes=[], save_error_note=lambda message: task.notes.append(message))

    variables = {"x": 2}
    expressions = {
        "y": SimpleNamespace(id=1, order_number=1, expression="$x + 1"),
        "z": SimpleNamespace(id=2, order_number=2, expression="$missing + 5"),
    }

    evaluations = ExpressionsUtil.evaluate_expressions(variables, expressions, task)

    assert len(evaluations) == 2
    first, second = evaluations
    assert first.expression_id == 1
    assert first.value == pytest.approx(3.0)
    assert first.error_notes is None

    assert second.expression_id == 2
    assert second.error_notes is not None
    assert "Variable missing" in second.error_notes
    assert task.notes  # error recorded

    assert variables["y"] == pytest.approx(3.0)
    assert variables["z"] is None


def test_evaluate_conversions_updates_value_and_task(monkeypatch, expressions_util_module):
    module, ExpressionsUtil = expressions_util_module

    task = SimpleNamespace(notes=[], save_error_note=lambda message: task.notes.append(message))

    conversions = ["$x + 1", "$x * 2", "$missing - 3"]

    result = ExpressionsUtil.evaluate_conversions(1.0, conversions, task)

    # After two successful steps: ((1 + 1) * 2) = 4. Missing variable stops progress but keeps previous value
    assert result == pytest.approx(4.0)
    assert len(task.notes) == 1


def test_handle_functions_supports_registered_math(expressions_util_module):
    module, ExpressionsUtil = expressions_util_module

    expression = "cos(0) + hypot(3,4)"
    result = ExpressionsUtil.evaluate_expression(expression)

    assert pytest.approx(result, rel=1e-6) == math.cos(0) + math.hypot(3, 4)
