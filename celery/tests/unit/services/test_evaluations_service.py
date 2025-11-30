import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


# ---------------- Stub/loader helpers ----------------

def _ensure(name: str) -> types.ModuleType:
    if name in sys.modules and getattr(sys.modules[name], "__test_stub__", False):
        return sys.modules[name]
    mod = types.ModuleType(name)
    mod.__test_stub__ = True
    if "." in name:
        parent, child = name.rsplit(".", 1)
        parent_mod = _ensure(parent)
        setattr(parent_mod, child, mod)
    else:
        mod.__path__ = []
    sys.modules[name] = mod
    return mod


def _install_stubs():
    """Install minimal stubs for dependent modules."""
    # app.models with Constant, Evaluation, Expression, Report, Task
    models = _ensure("app.models")

    class ConstantStub(SimpleNamespace):
        @staticmethod
        def getAll():
            return [ConstantStub(variable_name="CONST", value=1)]

    class EvaluationStub(SimpleNamespace):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
        @staticmethod
        def get_columns():
            return {}
        @staticmethod
        def saveAll(evals):
            # echo back for assertions
            return evals
    class ExpressionStub(SimpleNamespace):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
        @staticmethod
        def get_columns():
            return {}

    class ReportStub(SimpleNamespace):
        pass
    class TaskStub(SimpleNamespace):
        pass

    models.Constant = ConstantStub
    models.Evaluation = EvaluationStub
    models.Expression = ExpressionStub
    models.Report = ReportStub
    models.Task = TaskStub

    # app.utils.db_util.get_db_connection
    util_db = _ensure("app.utils.db_util")
    def dummy_ctx():
        class CtxMgr:
            def __enter__(self_inner):
                return None  # simulate failed connection
            def __exit__(self_inner, exc_type, exc, tb):
                return False
        return CtxMgr()
    util_db.get_db_connection = dummy_ctx
    # Expose a placeholder connection_pool so other tests can monkeypatch it
    util_db.connection_pool = None

    # app.services.ReportParametersService
    rps_mod = _ensure("app.services.ReportParametersService")
    rps_mod.get_number_types_by_report_id_with_parameters = lambda _rid: [
        SimpleNamespace(parameter=SimpleNamespace(variable_name="RP"), number_value=2)
    ]

    # Patch only evaluate_expressions method of real ExpressionsUtil
    import importlib
    expr_util_mod = importlib.import_module("app.utils.expressions_util")
    def fake_eval(vars_dict, expressions_dict, task):
        evs = []
        for var in expressions_dict:
            evs.append(models.Evaluation(variable_name=var, value=vars_dict.get(var, 0)))
        return evs
    setattr(expr_util_mod.ExpressionsUtil, "evaluate_expressions", staticmethod(fake_eval))


def _load_module():
    module_name = "tests.evaluations_service"
    if module_name in sys.modules:
        del sys.modules[module_name]
    _install_stubs()
    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "EvaluationsService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def evaluations_service_module():
    return _load_module()


# ---------------- Tests ----------------

def test_get_expressions_returns_empty_when_connection_none(evaluations_service_module):
    module = evaluations_service_module
    assert module.get_expressions() == []


def test_evaluate_expressions_combines_variables_and_saves(evaluations_service_module):
    module = evaluations_service_module
    models = sys.modules["app.models"]

    # monkeypatch module.get_expressions to supply pending expressions
    expr1 = models.Expression(variable_name="E1", evaluation=None)
    module.get_expressions = lambda: [expr1]

    report = models.Report(id=10)
    task = models.Task()

    evaluations = module.evaluate_expressions(report, task)

    # Should return Evaluation list with report_id set
    assert all(ev.report_id == 10 for ev in evaluations)
    # Should include evaluation for expression variable E1
    assert any(ev.variable_name == "E1" for ev in evaluations)
