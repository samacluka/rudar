import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest

# ---------------- helpers -----------------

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
    # Ensure db_util exists with dummy context manager
    db_util = _ensure("app.utils.db_util")
    class _Ctx:
        def __enter__(self):
            return None
        def __exit__(self, exc_type, exc, tb):
            pass
    db_util.get_db_connection = lambda: _Ctx()

    # app.models and related classes
    models = _ensure("app.models")

    class DataTypeStub:
        STRING = 1
        DATE = 2
        BOOLEAN = 3
        NUMBER = 4
    models.DataType = DataTypeStub

    class UOMStub(SimpleNamespace):
        @staticmethod
        def get_by_name(name):
            return name  # echo back
    models.UOM = UOMStub

    class ParameterStub(SimpleNamespace):
        pass
    models.Parameter = ParameterStub

    class ReportParameterStub(SimpleNamespace):
        @staticmethod
        def saveAll(items):
            # simply echo back for tests
            return items
    models.ReportParameter = ReportParameterStub

    class ReportStub(SimpleNamespace):
        pass
    models.Report = ReportStub

    class TaskStub(SimpleNamespace):
        def save_error_note(self, note, tag=None):
            setattr(self, "_saved_note", note)
    models.Task = TaskStub


# Module loader

_MODULE_PATH = Path(__file__).resolve().parents[3] / "app" / "services" / "ReportParametersService.py"


def _load_module():
    module_name = "tests.report_parameters_service_mod"
    if module_name in sys.modules:
        del sys.modules[module_name]
    _install_stubs()
    loader = SourceFileLoader(module_name, str(_MODULE_PATH))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def rp_mod():
    return _load_module()

# ---------------- tests -----------------

def test_parse_json_string_param(rp_mod):
    Param = sys.modules["app.models"].Parameter
    DataType = sys.modules["app.models"].DataType

    param = Param(id=1, variable_name="field", data_type_id=DataType.STRING, prompt_id=None, uom_id=None)
    report = sys.modules["app.models"].Report(id=5)
    task = sys.modules["app.models"].Task()

    json_str = '{"field": "hello"}'
    result = rp_mod.parse_json_to_report_parameters(json_str, [param], report, task, batch_id=3, processing_cost=0.1)

    assert len(result) == 1
    rp = result[0]
    assert rp.string_value == "hello"
    assert rp.error_notes is None


def test_parse_json_number_conversion(rp_mod, monkeypatch):
    Param = sys.modules["app.models"].Parameter
    DataType = sys.modules["app.models"].DataType
    UOM = sys.modules["app.models"].UOM

    param = Param(id=2, variable_name="num", data_type_id=DataType.NUMBER, prompt_id=None, uom_id=1, uom="m")
    report = sys.modules["app.models"].Report(id=8)
    task = sys.modules["app.models"].Task()

    json_str = '{"num": 2, "num_units": "cm"}'

    # converter returns value*10 by default; patch to inspect call
    called = {}
    def fake_conv(value, from_uom, to_uom, task):
        called["args"] = (value, from_uom, to_uom)
        return 99
    monkeypatch.setattr(rp_mod, "converter", fake_conv, raising=False)

    res = rp_mod.parse_json_to_report_parameters(json_str, [param], report, task, batch_id=1, processing_cost=0.2)
    rp = res[0]
    assert rp.number_value == 99
    assert called["args"] == (2, UOM.get_by_name("cm"), param.uom)


def test_parse_and_save_json_calls_saveall(rp_mod, monkeypatch):
    ReportParameter = sys.modules["app.models"].ReportParameter

    saved = {}
    def fake_save_all(items):
        saved["items"] = items
        return ["saved"]
    # Patch both global class and reference inside service module
    monkeypatch.setattr(ReportParameter, "saveAll", staticmethod(fake_save_all), raising=False)
    monkeypatch.setattr(rp_mod, "ReportParameter", ReportParameter, raising=False)

    Param = sys.modules["app.models"].Parameter
    DataType = sys.modules["app.models"].DataType
    param = Param(id=3, variable_name="s", data_type_id=DataType.STRING, prompt_id=None, uom_id=None)
    report = sys.modules["app.models"].Report(id=1)
    task = sys.modules["app.models"].Task()

    out = rp_mod.parse_and_save_json('{"s": "x"}', [param], report, task, batch_id=7, total_processing_cost=1.0)

    assert out == ["saved"]
    assert saved["items"][0].string_value == "x"
