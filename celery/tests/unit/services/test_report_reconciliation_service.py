import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import pytest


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
    # Stub app.config.Config
    config_pkg = _ensure("app.config")
    class ConfigStub:
        FILE_STORAGE_LOCATION = "/tmp"
        TOP_N_SIMANTIC = 5
        TOP_N_SEARCH = 5
    config_pkg.Config = ConfigStub

    # Stub db connection utility
    db_util = _ensure("app.utils.db_util")
    class _Ctx:
        def __enter__(self):
            return types.SimpleNamespace(cursor=lambda **_: types.SimpleNamespace(fetchall=lambda: []), commit=lambda: None)
        def __exit__(self, exc_type, exc, tb):
            pass
    db_util.get_db_connection = lambda: _Ctx()


_MODULE_PATH = Path(__file__).resolve().parents[3] / "app" / "services" / "ReportReconciliationService.py"


def _load_module():
    name = "tests.report_reconciliation_mod"
    if name in sys.modules:
        del sys.modules[name]
    _install_stubs()
    loader = SourceFileLoader(name, str(_MODULE_PATH))
    spec = spec_from_loader(name, loader)
    mod = module_from_spec(spec)
    sys.modules[name] = mod
    loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def rr_mod():
    return _load_module()


# --------------- tests ---------------

def test_process_batch_updates_sets(rr_mod):
    svc = rr_mod.ReportReconciliationService()
    disk_batch = {"a", "b", "c"}
    db_iter = iter(["b", "d"])
    missing_in_db = set()
    missing_on_disk = set()

    svc._process_batch(disk_batch, db_iter, missing_in_db, missing_on_disk)

    assert missing_in_db == {"a", "c"}
    assert missing_on_disk == {"d"}
