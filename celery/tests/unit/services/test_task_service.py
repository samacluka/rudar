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
    # app.models stub with needed classes
    models = _ensure("app.models")

    class StepStub:
        REPORT_DISSECTION = 1
        EMBEDDING_GENERATION = 2
        SIMILARITIES_COMPARISON = 3
        ANSWERS_EXTRACTION = 4
        EXPRESSION_EVALUATION = 5
    models.Step = StepStub

    class TaskStatusStub:
        QUEUED = 1
        EXECUTING = 2
        COMPLETED = 3
        CANCELLED = 4
    models.TaskStatus = TaskStatusStub

    class TaskStub(SimpleNamespace):
        def save(self):
            self._saved = True
        def save_error_note(self, note, tag=None):
            self.error_note = note
    models.Task = TaskStub

    class ReportStub(SimpleNamespace):
        def save_note(self, *_):
            pass
    models.Report = ReportStub

    class BatchStub(SimpleNamespace):
        pass
    models.Batch = BatchStub

    # db util
    db_util = _ensure("app.utils.db_util")
    class _Ctx:
        def __enter__(self):
            return None
        def __exit__(self, exc_type, exc, tb):
            pass
    db_util.get_db_connection = lambda: _Ctx()

    # other service stubs referenced but not used in tests
    _ensure("app.services.BlocksService")
    _ensure("app.services.AnswersService")
    services_pkg = _ensure("app.services")
    # SimilaritiesService stub
    sim_mod = _ensure("app.services.SimilaritiesService")
    sim_mod.generate_similarities = lambda *_, **__: None
    services_pkg.SimilaritiesService = sim_mod
    # SearchService stub with required members
    services_pkg = _ensure("app.services")
    ss_mod = _ensure("app.services.SearchService")
    class SearchServiceStub:
        @staticmethod
        def index_pdf(*_):
            pass
        def query(self, *_ , **__):
            return {}
    ss_mod.SearchService = SearchServiceStub
    services_pkg.SearchService = ss_mod

    ps_mod = _ensure("app.services.PromptsService")
    class PromptsServiceStub:
        get_unverified_prompts = staticmethod(lambda *_, **__: [])
    ps_mod.PromptsService = PromptsServiceStub
    services_pkg.PromptsService = ps_mod
    # PDFService stub hierarchy
    pdf_pkg = _ensure("app.services.PDFService")
    pdf_mod = _ensure("app.services.PDFService.PDFService")
    pdf_mod.get_and_save_blocks_by_report = staticmethod(lambda *_, **__: None)
    services_pkg.PDFService = pdf_pkg
    ev_mod = _ensure("app.services.EvaluationsService")
    ev_mod.evaluate_expressions = lambda *_, **__: None
    services_pkg.EvaluationsService = ev_mod


_MODULE_PATH = Path(__file__).resolve().parents[3] / "app" / "services" / "TaskService.py"


def _load_module():
    name = "tests.task_service_mod"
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
def ts_mod():
    return _load_module()

# ---------------- tests -----------------

def _make_service(ts_mod, monkeypatch):
    Step = sys.modules["app.models"].Step
    TaskStatus = sys.modules["app.models"].TaskStatus

    # first call returns task not cancelled
    first_task = sys.modules["app.models"].Task(id=1, task_status_id=TaskStatus.QUEUED, cancelled_at=None)
    report_stub = sys.modules["app.models"].Report(id=10)

    def first_loader(task_id):
        return first_task, report_stub
    monkeypatch.setattr(ts_mod.TaskService, "load_task_and_report", staticmethod(first_loader))

    batch = sys.modules["app.models"].Batch(end_step_id=Step.SIMILARITIES_COMPARISON)
    service = ts_mod.TaskService(batch, task_id=1)
    service.task = first_task  # ensure reference
    return service


def test_is_task_cancelled_false(ts_mod, monkeypatch):
    svc = _make_service(ts_mod, monkeypatch)
    Step = sys.modules["app.models"].Step

    # second loader returns still not cancelled
    monkeypatch.setattr(ts_mod.TaskService, "load_task_and_report", staticmethod(lambda tid: (svc.task, svc.report)))

    assert svc.is_task_cancelled(Step.REPORT_DISSECTION) is False


def test_is_task_cancelled_sets_completed(ts_mod, monkeypatch):
    Step = sys.modules["app.models"].Step
    TaskStatus = sys.modules["app.models"].TaskStatus

    svc = _make_service(ts_mod, monkeypatch)

    # Provide cancelled task
    cancelled_task = sys.modules["app.models"].Task(id=1, task_status_id=TaskStatus.CANCELLED, cancelled_at="now")

    monkeypatch.setattr(ts_mod.TaskService, "load_task_and_report", staticmethod(lambda tid: (cancelled_task, svc.report)))

    result = svc.is_task_cancelled(Step.SIMILARITIES_COMPARISON)

    assert result is True
    # since batch.end_step_id equals last_completed_step_id, expect COMPLETED
    assert svc.task.task_status_id == TaskStatus.COMPLETED
    assert svc.task.cancelled_at == "now"
