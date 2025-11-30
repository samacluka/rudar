import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


# ---------- Stub helpers ----------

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
    # app.Config
    app_mod = _ensure("app")
    class DummyConfig:
        LLM_STANDARD_MODEL = "gpt-3.5-turbo"
        LLM_STRUCTURED_OUTPUT_MODEL = "gpt-3.5-turbo"
        OPENAI_API_KEY = "key"
        OPENAI_API_BASE_URL = "http://openai"
    app_mod.Config = DummyConfig

    # tiktoken encoding stub already exists but ensure deterministic length
    tk_mod = _ensure("tiktoken")
    if not hasattr(tk_mod, "encoding_for_model"):
        class DummyEnc:
            def encode(self, text):
                return list(text)
        tk_mod.encoding_for_model = lambda _model: DummyEnc()

    # app.models stubs
    models = _ensure("app.models")
    class AnswerStub(SimpleNamespace):
        def save(self):
            pass
    class DimensionStub:
        @staticmethod
        def get_uoms(_):
            return []
    class DataTypeStub:
        STRING = 1
        DATE = 2
        BOOLEAN = 3
        NUMBER = 4
    class ParameterStub(SimpleNamespace):
        def __init__(self, **kwargs):
            super().__init__(uom_id=None, dimension_id=None, parameters=None, **kwargs)
    class PromptStub(SimpleNamespace):
        pass
    class SimilarityStub(SimpleNamespace):
        pass
    class TaskStub(SimpleNamespace):
        def save_error_note(self, *_):
            pass
        def add_error_note(self, *_):
            pass
    models.Answer = AnswerStub
    models.Dimension = DimensionStub
    models.DataType = DataTypeStub
    models.Parameter = ParameterStub
    models.Prompt = PromptStub
    models.Similarity = SimilarityStub
    models.Task = TaskStub

    # openai minimal stub to avoid import side effects
    openai_mod = _ensure("openai")
    class DummyChat:
        def completions(self):
            return None
    class DummyClient:
        chat = SimpleNamespace(completions=SimpleNamespace(create=lambda **_: None))
    openai_mod.OpenAI = lambda *_, **__: DummyClient()

    # Patch units_util only for required inexpensive call
    import importlib
    uu_mod = importlib.import_module("app.utils.units_util")
    # ReportParametersService stub
    rps = _ensure("app.services.ReportParametersService")
    rps.parse_and_save_json = lambda *_: None


_loaded = None

def _load_llm_service():
    global _loaded
    if _loaded:
        return _loaded
    _install_stubs()
    module_name = "tests.llm_service"
    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "LLMService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    mod = module_from_spec(spec)
    sys.modules[module_name] = mod
    loader.exec_module(mod)
    _loaded = mod
    return mod


@pytest.fixture(scope="module")
def llm_module():
    return _load_llm_service()


# ---------- Tests ----------

def test_get_cost_simple(llm_module):
    cost = llm_module.get_cost(1000, "gpt-3.5-turbo")
    assert cost == pytest.approx(0.5 * 1000 / 1_000_000)


def test_get_num_tokens_counts_chars(llm_module):
    assert llm_module.get_num_tokens("abc", "gpt-3.5-turbo") == 3


def test_generate_json_creates_properties(llm_module):
    models = sys.modules["app.models"]
    Parameter = models.Parameter
    dt = models.DataType

    params = [
        Parameter(variable_name="str", data_type_id=dt.STRING, short_description="s"),
        Parameter(variable_name="num", data_type_id=dt.NUMBER, short_description="n"),
    ]

    schema = llm_module.generate_json(params)
    props = schema["json_schema"]["schema"]["properties"]
    required = schema["json_schema"]["schema"]["required"]

    assert props["str"]["type"] == "string"
    assert props["num"]["type"] == "number"
    # both parameters required
    assert set(required) >= {"str", "num"}


def test_build_message_includes_question(llm_module, monkeypatch):
    models = sys.modules["app.models"]
    Similarity = models.Similarity

    prompt = models.Prompt(llm_prompt="What is gold grade?", similarities=[Similarity(block=SimpleNamespace(text="Gold grade is 2 g/t"))])

    monkeypatch.setattr(llm_module, "get_num_tokens", lambda txt, mdl: 1)  # avoid token budget issues

    msg = llm_module.build_message(prompt.llm_prompt, prompt.similarities, "Intro", "gpt-3.5-turbo")
    assert "Question:" in msg and "Gold grade" in msg
