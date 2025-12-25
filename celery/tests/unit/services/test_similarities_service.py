import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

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
    # app.config.Config with numeric values
    config_pkg = _ensure("app.config")
    class ConfigStub:
        TOP_N_SIMANTIC = 3
        TOP_N_SEARCH = 3
    config_pkg.Config = ConfigStub

    # Stub PromptsService
    services_pkg = _ensure("app.services")
    ps_mod = _ensure("app.services.PromptsService")
    class PromptsServiceStub:
        called = {}
        @staticmethod
        def generate_and_save_prompt_embeddings(prompt_list):
            PromptsServiceStub.called["prompts"] = prompt_list
            # assign fake embeddings
            for p in prompt_list:
                p.embedding = [p.id]
            return prompt_list
    ps_mod.PromptsService = PromptsServiceStub
    services_pkg.PromptsService = ps_mod

    # Stub SearchService required by SimilaritiesService (but not used in these tests)
    ss_mod = _ensure("app.services.SearchService")
    class SearchServiceStub:
        def query(self, *_, **__):
            return {"listData": []}
    ss_mod.SearchService = SearchServiceStub
    services_pkg.SearchService = ss_mod


_MODULE_PATH = Path(__file__).resolve().parents[3] / "app" / "services" / "SimilaritiesService.py"


def _load_module():
    mname = "tests.similarities_service_mod"
    if mname in sys.modules:
        del sys.modules[mname]
    _install_stubs()
    loader = SourceFileLoader(mname, str(_MODULE_PATH))
    spec = spec_from_loader(mname, loader)
    mod = module_from_spec(spec)
    sys.modules[mname] = mod
    loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def sim_mod():
    return _load_module()