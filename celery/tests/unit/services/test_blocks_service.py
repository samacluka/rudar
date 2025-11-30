import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import pytest


def _ensure_stub_package(name: str) -> types.ModuleType:
    module = sys.modules.get(name)
    if module is not None and getattr(module, "__test_stub__", False):
        return module

    parts = name.split(".")
    if len(parts) > 1:
        parent_name = ".".join(parts[:-1])
        parent_module = _ensure_stub_package(parent_name)
    else:
        parent_module = None

    module = types.ModuleType(name)
    module.__test_stub__ = True
    module.__path__ = []
    sys.modules[name] = module

    if parent_module is not None:
        setattr(parent_module, parts[-1], module)

    return module


def _install_dependency_stubs():
    """Create minimal stub modules so BlocksService can be imported in isolation."""
    _ensure_stub_package("app")

    # Stub app.models with Block and Task
    models_module = sys.modules.get("app.models")
    if models_module is None or not getattr(models_module, "__test_stub__", False):
        models_module = types.ModuleType("app.models")
        models_module.__test_stub__ = True

        class BlockStub:
            execute_select_query = staticmethod(lambda *_, **__: (_ for _ in ()).throw(RuntimeError("execute_select_query stub not set")))
            saveAll = staticmethod(lambda *_: None)

        class TaskStub:
            def __init__(self):
                self.error_notes = []

            def save_error_note(self, message):
                self.error_notes.append(message)

        models_module.Block = BlockStub
        models_module.Task = TaskStub
        sys.modules["app.models"] = models_module
        sys.modules["app"].models = models_module  # type: ignore[attr-defined]

    # Stub app.services.EmbeddingService with generate_embeddings
    services_pkg = _ensure_stub_package("app.services")

    if "app.services.EmbeddingService" not in sys.modules:
        embedding_module = types.ModuleType("app.services.EmbeddingService")
        embedding_module.__test_stub__ = True

        def _default_generate_embeddings(texts):
            # simple numeric embedding for test determinism
            return [[len(text)]] * len(texts)

        embedding_module.generate_embeddings = _default_generate_embeddings
        sys.modules["app.services.EmbeddingService"] = embedding_module
        services_pkg.EmbeddingService = embedding_module  # type: ignore[attr-defined]


def _load_blocks_service_module(module_name: str = "tests.blocks_service"):
    """Dynamically load BlocksService with dependencies stubbed."""
    if module_name in sys.modules:
        del sys.modules[module_name]

    _install_dependency_stubs()

    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "BlocksService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def blocks_service_module():
    return _load_blocks_service_module()


# ---------------------- Tests ----------------------

def test_all_blocks_have_embedding_returns_true(blocks_service_module, monkeypatch):
    module = blocks_service_module
    called = {}

    def fake_query(query, params, single):
        called["params"] = params
        called["single"] = single
        return [{"num_blocks_without_embedding": 0}]

    monkeypatch.setattr(module.Block, "execute_select_query", staticmethod(fake_query), raising=False)

    assert module.BlocksService.all_blocks_have_embedding(42) is True
    assert called["params"] == (42,)
    assert called["single"] is True


def test_all_blocks_have_embedding_returns_false(blocks_service_module, monkeypatch):
    module = blocks_service_module
    monkeypatch.setattr(
        module.Block,
        "execute_select_query",
        staticmethod(lambda *_: [{"num_blocks_without_embedding": 5}]),
        raising=False,
    )
    assert module.BlocksService.all_blocks_have_embedding(99) is False


def test_all_blocks_have_embedding_raises_when_empty(blocks_service_module, monkeypatch):
    module = blocks_service_module
    monkeypatch.setattr(module.Block, "execute_select_query", staticmethod(lambda *_: []), raising=False)
    with pytest.raises(ValueError):
        module.BlocksService.all_blocks_have_embedding(1)


def test_get_blocks_by_report_id_passes_params(blocks_service_module, monkeypatch):
    module = blocks_service_module
    captured = {}

    def fake_query(query, params):
        captured["params"] = params
        return ["dummy"]

    monkeypatch.setattr(module.Block, "execute_select_query", staticmethod(fake_query), raising=False)

    result = module.BlocksService.get_blocks_by_report_id(report_id=7, limit=10, offset=2)
    assert result == ["dummy"]
    assert captured["params"] == (7, 10, 2)


def test_generate_and_save_embeddings_success(blocks_service_module, monkeypatch):
    module = blocks_service_module
    blocks = [types.SimpleNamespace(text="a", embedding=None), types.SimpleNamespace(text="bb", embedding=None)]
    saved = []

    def fake_generate(texts):
        return [[t.upper()] for t in texts]

    def fake_save_all(iterable):
        saved.extend(iterable)

    monkeypatch.setattr(module, "generate_embeddings", fake_generate, raising=False)
    monkeypatch.setattr(module.Block, "saveAll", staticmethod(fake_save_all), raising=False)

    task = module.Task()
    assert module.BlocksService.generate_and_save_embeddings(task, blocks) is True
    assert [b.embedding for b in blocks] == [["A"], ["BB"]]
    assert saved == blocks
    assert task.error_notes == []


def test_generate_and_save_embeddings_failure_records_error(blocks_service_module, monkeypatch):
    module = blocks_service_module
    blocks = [types.SimpleNamespace(text="fail", embedding=None)]

    monkeypatch.setattr(module, "generate_embeddings", lambda *_: (_ for _ in ()).throw(RuntimeError("boom")), raising=False)
    monkeypatch.setattr(module.Block, "saveAll", staticmethod(lambda *_: None), raising=False)

    task = module.Task()
    assert module.BlocksService.generate_and_save_embeddings(task, blocks) is False
    assert task.error_notes == ["Failed to generate embeddings: boom"]
