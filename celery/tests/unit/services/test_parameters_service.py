import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


# helper to build stub modules

def _ensure(name: str):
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
    # app.models.Parameter with from_mysql_dict_list
    models = _ensure("app.models")
    class ParameterStub(SimpleNamespace):
        @staticmethod
        def from_mysql_dict_list(rows):
            # convert dict to ParameterStub instances for assertion clarity
            return [ParameterStub(**row) for row in rows]
    models.Parameter = ParameterStub

    # app.utils.db_util.get_db_connection
    db_util = _ensure("app.utils.db_util")
    # We'll set monkeypatch in tests to modify behaviour
    def _ctx_mgr_factory(connection):
        class Ctx:
            def __enter__(self_inner):
                return connection
            def __exit__(self_inner, exc_type, exc, tb):
                return False
        return Ctx()
    db_util._ctx_mgr_factory = _ctx_mgr_factory  # expose helper for tests
    db_util.get_db_connection = lambda: _ctx_mgr_factory(None)


def _load_module():
    module_name = "tests.parameters_service"
    if module_name in sys.modules:
        del sys.modules[module_name]
    _install_stubs()
    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "ParametersService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    mod = module_from_spec(spec)
    sys.modules[module_name] = mod
    loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def params_module():
    return _load_module()


# -------- tests --------

def test_returns_empty_when_prompt_ids_empty(params_module):
    report = SimpleNamespace(id=1, name="test")
    prompt = SimpleNamespace(id=[], name="test_prompt")
    assert params_module.ParametersService.get_unverified_parameters_for_prompt(report, prompt) == []


def test_returns_empty_when_connection_none(params_module, monkeypatch):
    db_util = sys.modules["app.utils.db_util"]
    monkeypatch.setattr(db_util, "get_db_connection", lambda: db_util._ctx_mgr_factory(None))

    report = SimpleNamespace(id=1, name="test")
    prompt = SimpleNamespace(id=[2], name="test_prompt")
    result = params_module.ParametersService.get_unverified_parameters_for_prompt(report, prompt)
    assert result == []


def test_fetches_and_maps_results(params_module, monkeypatch):
    # Build fake cursor with fetchall returning rows
    rows = [{"id": 5, "name": "param"}]
    class DummyCursor:
        def __init__(self):
            self.executed_sql = None
            self.params = None
        def execute(self, sql, params):
            self.executed_sql = sql
            self.params = params
        def fetchall(self):
            return rows
        def close(self):
            pass
    cursor = DummyCursor()

    class DummyConn:
        def cursor(self, dictionary=True):
            return cursor
    db_util = sys.modules["app.utils.db_util"]
    cm = db_util._ctx_mgr_factory(DummyConn())
    monkeypatch.setattr(db_util, "get_db_connection", lambda: cm)
    # override imported reference inside ParametersService module
    monkeypatch.setattr(params_module, "get_db_connection", lambda: cm)

    report = SimpleNamespace(id=10, name="test")
    prompt = SimpleNamespace(id=[100, 101], name="test_prompt")
    result = params_module.ParametersService.get_unverified_parameters_for_prompt(report, prompt)

    # Returned list converted via Parameter.from_mysql_dict_list
    assert [r.__dict__ for r in result] == rows
    # Ensure SQL placeholders count matches prompt ids length
    assert cursor.executed_sql.count('%s') == 1 + len([100,101])  # one for report_id + prompt ids
    assert cursor.params[0] == 10 and cursor.params[1:] == [100, 101]
    db_util.get_db_connection = lambda: db_util._ctx_mgr_factory(DummyConn())
