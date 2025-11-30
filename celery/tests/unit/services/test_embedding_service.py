import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


# ---------------- Loader helpers ----------------


def _ensure_stub(name: str) -> types.ModuleType:
    """Return existing stub module or create a new empty one (marking __test_stub__)."""
    if name in sys.modules and getattr(sys.modules[name], "__test_stub__", False):
        return sys.modules[name]

    module = types.ModuleType(name)
    module.__test_stub__ = True
    if "." in name:
        parent, child = name.rsplit(".", 1)
        parent_mod = _ensure_stub(parent)
        setattr(parent_mod, child, module)
    sys.modules[name] = module
    return module


def _install_stubs():
    # app.Config with EMBEDDING_MODEL constant
    app_mod = _ensure_stub("app")
    if not hasattr(app_mod, "Config"):
        class DummyConfig:
            EMBEDDING_MODEL = "dummy/model"
        app_mod.Config = DummyConfig

    # sentence_transformers stub already in global conftest but ensure minimal API
    st_mod = _ensure_stub("sentence_transformers")
    if not hasattr(st_mod, "SentenceTransformer"):
        class DummySeq(list):
            def tolist(self):
                return list(self)
        class DummyModel:
            def __init__(self, *_, **__):
                pass
            def encode(self, texts, convert_to_tensor=False, **kwargs):
                if isinstance(texts, str):
                    texts = [texts]
                return DummySeq([[len(t)]] * len(texts))
        st_mod.SentenceTransformer = DummyModel
        st_mod.util = types.SimpleNamespace(pytorch_cos_sim=lambda a,b: SimpleNamespace(item=lambda: 0))

    # torch stub (minimal functions used at import)
    torch_mod = _ensure_stub("torch")
    torch_mod.device = lambda name: name
    class DummyCuda:
        @staticmethod
        def is_available():
            return False
        @staticmethod
        def empty_cache():
            return None
    torch_mod.cuda = DummyCuda()

    # scipy.spatial.distance.cosine function used in default relatedness_fn
    spatial_dist = _ensure_stub("scipy.spatial.distance")
    spatial_dist.cosine = lambda a,b: 0

    # pandas stub
    pd_mod = _ensure_stub("pandas")
    class DummyDF(list):
        def iterrows(self):
            for idx, row in enumerate(self):
                yield idx, row
    pd_mod.DataFrame = lambda records: DummyDF(records)
    pd_mod.Series = DummyDF


def _load_embedding_service(module_name: str = "tests.embedding_service"):
    if module_name in sys.modules:
        del sys.modules[module_name]

    _install_stubs()

    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "EmbeddingService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def embedding_service_module():
    return _load_embedding_service()


# ---------------- Tests ----------------

def test_generate_embeddings_basic(embedding_service_module, monkeypatch):
    module = embedding_service_module
    called = {}
    def fake_encode(texts, convert_to_tensor=False, device=None):
        called["texts"] = texts
        class Dummy(list):
            def tolist(self_inner):
                return list(self_inner)
        return Dummy([[i] for i,_ in enumerate(texts)])
    monkeypatch.setattr(module.embedding_model, "encode", fake_encode, raising=True)

    texts = ["alpha", "beta"]
    result = module.generate_embeddings(texts, batch_size=2)

    assert result == [[0], [1]]
    assert called["texts"] == texts


def test_generate_embeddings_recovers_after_exception(embedding_service_module, monkeypatch):
    module = embedding_service_module
    attempts = {"count": 0}
    def flaky_encode(texts, convert_to_tensor=False, device=None):
        attempts["count"] += 1
        if attempts["count"] == 1:
            raise RuntimeError("temporary")
        class Dummy(list):
            def tolist(self_inner):
                return [[42] for _ in texts]
        return Dummy([[42] for _ in texts])

    monkeypatch.setattr(module.embedding_model, "encode", flaky_encode, raising=True)

    result = module.generate_embeddings(["x", "y"], batch_size=2)
    assert result == [[42], [42]]
    assert attempts["count"] >= 2  # one failure then success


def test_get_top_search_results_orders_by_relatedness(embedding_service_module):
    module = embedding_service_module

    # simple df using stubbed pandas
    df = module.pd.DataFrame([
        {"id": 1, "embedding": [1]},
        {"id": 2, "embedding": [2]},
    ])

    # relatedness based on embedding first value so row with id 2 should be first
    def rel(a,b):
        return b[0]  # just return row's embedding value

    results = module.get_top_search_results([0], df, relatedness_fn=rel, top_n=2)
    assert [r["id"] for r in results] == [2, 1]
    assert "relatedness" in results[0]
