import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest

# ---------------- helpers -----------------

def _ensure(name: str):
    """Ensure a module exists in sys.modules and mark it as test stub."""
    if name in sys.modules and getattr(sys.modules[name], "__test_stub__", False):
        return sys.modules[name]
    mod = types.ModuleType(name)
    mod.__test_stub__ = True
    if "." in name:
        parent, child = name.rsplit(".", 1)
        parent_mod = _ensure(parent)
        setattr(parent_mod, child, mod)
    else:
        # treat as namespace package
        mod.__path__ = []
    sys.modules[name] = mod
    return mod


def _install_stubs():
    # Stub app.models.Prompt
    models = _ensure("app.models")

    class PromptStub(SimpleNamespace):
        @staticmethod
        def execute_select_query(sql, params):  # will be monkey-patched per test
            return [sql, params]

        @staticmethod
        def saveAll(prompts):  # simply echo list back
            return prompts

    models.Prompt = PromptStub

    # Stub embedding generation
    emb_srv = _ensure("app.services.EmbeddingService")
    emb_srv.generate_embeddings = lambda texts: [f"emb:{t}" for t in texts]


_DEF_PATH = Path(__file__).resolve().parents[3] / "app" / "services" / "PromptsService.py"


def _load_module():
    module_name = "tests.prompts_service_mod"
    if module_name in sys.modules:
        del sys.modules[module_name]
    _install_stubs()
    loader = SourceFileLoader(module_name, str(_DEF_PATH))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def prompts_mod():
    return _load_module()

# ---------------- tests -----------------

def test_query_without_prompt_ids(prompts_mod, monkeypatch):
    captured = {}

    def fake_exec(sql, params):
        captured["sql"] = sql
        captured["params"] = params
        return ["ok"]

    monkeypatch.setattr(prompts_mod.Prompt, "execute_select_query", fake_exec)

    result = prompts_mod.PromptsService.get_unverified_prompts(4, None, offset=2, limit=5)

    assert result == ["ok"]
    assert "IN (" not in captured["sql"]
    # params: report_id *3 + limit + offset => 5 entries
    assert captured["params"] == [4, 4, 4, 5, 2]


def test_query_with_prompt_ids(prompts_mod, monkeypatch):
    captured = {}

    def fake_exec(sql, params):
        captured["sql"] = sql
        captured["params"] = params
        return ["done"]

    monkeypatch.setattr(prompts_mod.Prompt, "execute_select_query", fake_exec)

    result = prompts_mod.PromptsService.get_unverified_prompts(1, [7, 8], offset=0, limit=10)

    assert result == ["done"]
    assert "IN (%s, %s)" in captured["sql"]
    # Expected params: [1]*3 + [7,8] + [10,0]
    assert captured["params"] == [1, 1, 1, 7, 8, 10, 0]


def test_generate_and_save_prompt_embeddings(prompts_mod, monkeypatch):
    # Prepare prompts
    p = prompts_mod.Prompt(id=1, search_prompt="hello", embedding=None)

    # Patch imported generate_embeddings reference inside module
    monkeypatch.setattr(prompts_mod, "generate_embeddings", lambda texts: [[0]*768 for _ in texts])

    saved = {}

    def fake_save_all(prompts):
        saved["prompts"] = prompts
        return prompts

    monkeypatch.setattr(prompts_mod.Prompt, "saveAll", staticmethod(fake_save_all))

    result = prompts_mod.PromptsService.generate_and_save_prompt_embeddings([p])

    assert result is saved["prompts"]
    assert isinstance(p.embedding, list) and len(p.embedding) == 768
