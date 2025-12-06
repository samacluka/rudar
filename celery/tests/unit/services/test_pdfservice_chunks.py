import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import pytest


def _load_chunks_module():
    """Dynamically load the *chunks.py* module without importing the whole *app.services* package.

    This avoids heavyweight dependencies pulled in by *app.services.__init__*.
    """
    module_name = "tests.pdf_chunks"
    if module_name in sys.modules:
        return sys.modules[module_name]

    # -- Provide lightweight stubs PRIOR to loading the target module --------
    if "torchvision" not in sys.modules:
        tv = types.ModuleType("torchvision")
        tv_tr = types.ModuleType("torchvision.transforms")

        class _NoOp:
            def __call__(self, x):
                return x

        tv_tr.Compose = lambda items: _NoOp()
        tv_tr.ToTensor = _NoOp
        tv_tr.Normalize = lambda *a, **kw: _NoOp()
        tv.transforms = tv_tr
        sys.modules["torchvision"] = tv
        sys.modules["torchvision.transforms"] = tv_tr

    # Provide stubs for application-level dependencies
    if "app.services" not in sys.modules:
        app_services_pkg = types.ModuleType("app.services")
        app_services_pkg.__path__ = []
        sys.modules["app.services"] = app_services_pkg

    # -- LLMService stub
    if "app.services.LLMService" not in sys.modules:
        llm_stub = types.ModuleType("app.services.LLMService")
        llm_stub.get_num_tokens = lambda text, model=None: len(text.split())
        sys.modules["app.services.LLMService"] = llm_stub
        setattr(sys.modules["app.services"], "LLMService", llm_stub)

    # -- EmbeddingService stub
    if "app.services.EmbeddingService" not in sys.modules:
        emb_stub = types.ModuleType("app.services.EmbeddingService")
        emb_stub.get_fast_text_similarity = lambda *a, **kw: 0.0
        emb_stub.generate_embeddings = lambda *a, **kw: []
        sys.modules["app.services.EmbeddingService"] = emb_stub
        setattr(sys.modules["app.services"], "EmbeddingService", emb_stub)

    # -- Ensure app.services.PDFService package & utils.images stub
    if "app.services.PDFService" not in sys.modules:
        pdf_pkg = types.ModuleType("app.services.PDFService")
        pdf_pkg.__path__ = []
        sys.modules["app.services.PDFService"] = pdf_pkg
        setattr(sys.modules["app.services"], "PDFService", pdf_pkg)
    else:
        pdf_pkg = sys.modules["app.services.PDFService"]

    if "app.services.PDFService.utils" not in sys.modules:
        utils_pkg = types.ModuleType("app.services.PDFService.utils")
        utils_pkg.__path__ = []
        sys.modules["app.services.PDFService.utils"] = utils_pkg
        setattr(pdf_pkg, "utils", utils_pkg)
    else:
        utils_pkg = sys.modules["app.services.PDFService.utils"]

    images_mod_name = "app.services.PDFService.utils.images"
    if images_mod_name not in sys.modules:
        images_stub = types.ModuleType(images_mod_name)
        images_stub.fitz_page_to_image = lambda *a, **kw: None
        images_stub.deskew = lambda x: x
        sys.modules[images_mod_name] = images_stub
        setattr(utils_pkg, "images", images_stub)

    # -- Globals stub (download_punkt, etc.)
    globals_mod_name = "app.services.PDFService.utils.globals"
    if globals_mod_name not in sys.modules:
        globals_stub = types.ModuleType(globals_mod_name)
        globals_stub.download_punkt = lambda: None
        globals_stub.download_stopwords = lambda: None
        globals_stub.get_nlp_pipeline = lambda: None
        sys.modules[globals_mod_name] = globals_stub

    # Provide minimal stubs for external heavy libraries
    if "pytesseract" not in sys.modules:
        pytesseract_stub = types.ModuleType("pytesseract")
        pytesseract_stub.image_to_string = lambda *a, **kw: ""
        sys.modules["pytesseract"] = pytesseract_stub

    if "nltk" not in sys.modules:
        nltk_stub = types.ModuleType("nltk")
        tokenize_mod = types.ModuleType("nltk.tokenize")
        tokenize_mod.sent_tokenize = lambda text: text.split(".")
        nltk_stub.tokenize = tokenize_mod
        sys.modules["nltk"] = nltk_stub
        sys.modules["nltk.tokenize"] = tokenize_mod

    if "sklearn" not in sys.modules:
        sklearn_stub = types.ModuleType("sklearn")
        fe_mod = types.ModuleType("sklearn.feature_extraction")
        fe_text_mod = types.ModuleType("sklearn.feature_extraction.text")
        fe_text_mod.TfidfVectorizer = lambda *a, **kw: types.SimpleNamespace(fit_transform=lambda s: [], fit=lambda s: None, transform=lambda s: [])
        fe_mod.text = fe_text_mod
        cluster_mod = types.ModuleType("sklearn.cluster")
        cluster_mod.KMeans = lambda *a, **kw: types.SimpleNamespace(fit_predict=lambda x: [], labels_=[])
        sys.modules.update({
            "sklearn": sklearn_stub,
            "sklearn.feature_extraction": fe_mod,
            "sklearn.feature_extraction.text": fe_text_mod,
            "sklearn.cluster": cluster_mod,
        })

    if "transformers" not in sys.modules:
        transformers_stub = types.ModuleType("transformers")

        class _DummyModel:
            @classmethod
            def from_pretrained(cls, *args, **kwargs):
                return cls()

            def to(self, *args, **kwargs):
                return self

            def __init__(self, *a, **kw):
                pass

            def __call__(self, *a, **kw):
                return types.SimpleNamespace(last_hidden_state=types.SimpleNamespace(mean=lambda *a, **kw: 0))

        transformers_stub.BertTokenizer = _DummyModel
        transformers_stub.BertModel = _DummyModel
        transformers_stub.TableTransformerForObjectDetection = _DummyModel
        transformers_stub.AutoModelForObjectDetection = _DummyModel
        sys.modules["transformers"] = transformers_stub

    # Stub out the massive *TableExtractionPipeline*
    tatr_mod_name = "app.services.PDFService.components.tables.TATRsource"
    if tatr_mod_name not in sys.modules:
        tatr_mod = types.ModuleType(tatr_mod_name)

        class _DummyPipeline:
            def __init__(self, *args, **kwargs):
                pass

            def extract(self, *args, **kwargs):
                return []

        tatr_mod.TableExtractionPipeline = _DummyPipeline
        sys.modules[tatr_mod_name] = tatr_mod

    # Finally, load the chunks.py file directly --------------------------------
    file_path = (
        Path(__file__).resolve().parents[4]
        / "celery" / "app" / "services" / "PDFService" / "components" / "chunks.py"
    )
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


chunks = _load_chunks_module()


def test_calculate_num_clusters():
    text = "word " * 1000  # 1000 words
    assert chunks._calculate_num_clusters(text) == 10  # min_clusters floor

    long_text = "word " * 10000  # 10k words -> 20 clusters (within bounds)
    assert chunks._calculate_num_clusters(long_text) == 20


def test_split_chunk_by_max_tokens(monkeypatch):
    # Patch external helpers to deterministic stubs
    monkeypatch.setattr(chunks, "sent_tokenize", lambda txt: txt.split("."))
    # Patch the private token counter to a deterministic implementation
    monkeypatch.setattr(chunks, "_get_num_tokens", lambda s, *_args, **_kw: len(s.split()))

    sample_sentences = [f"Sentence {i}." for i in range(60)]
    sample_text = " ".join(sample_sentences)

    pieces = chunks._split_chunk_by_max_tokens(sample_text, max_tokens=30)

    assert pieces, "Function should return at least one chunk"
    for part in pieces:
        assert len(part.split()) <= 30
