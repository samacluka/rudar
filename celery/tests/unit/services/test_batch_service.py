import builtins
import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


def _load_batch_service_module(name: str):
    module_name = f"tests.batch_service_{name}"
    if module_name in sys.modules:
        del sys.modules[module_name]

    services_pkg_name = "app.services"
    task_service_mod_name = f"{services_pkg_name}.TaskService"

    # Provide lightweight stubs so BatchService imports do not pull heavy dependencies
    services_pkg = sys.modules.get(services_pkg_name)
    if services_pkg is None or not getattr(services_pkg, "__test_stub__", False):
        services_pkg = types.ModuleType(services_pkg_name)
        services_pkg.__path__ = []
        services_pkg.__test_stub__ = True
        sys.modules[services_pkg_name] = services_pkg

    task_service_module = types.ModuleType(task_service_mod_name)
    task_service_module.__test_stub__ = True

    class TaskServiceStub:
        def __init__(self, *args, **kwargs):
            raise RuntimeError("TaskService stub invoked; tests should monkeypatch BatchService.TaskService")

    task_service_module.TaskService = TaskServiceStub
    sys.modules[task_service_mod_name] = task_service_module
    setattr(services_pkg, "TaskService", TaskServiceStub)

    service_path = Path(__file__).resolve().parents[3] / "app" / "services" / "BatchService.py"
    loader = SourceFileLoader(module_name, str(service_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


def _configure_steps_and_status(module):
    module.Step = SimpleNamespace(
        REPORT_DISSECTION=1,
        EMBEDDING_GENERATION=2,
        SIMILARITIES_COMPARISON=3,
        ANSWERS_EXTRACTION=4,
        EXPRESSION_EVALUATION=5,
    )
    module.TaskStatus = SimpleNamespace(
        QUEUED=1,
        EXECUTING=2,
        COMPLETED=3,
        CRITICAL_FAILURE=4,
    )


def _make_batch_module(module, batch_obj):
    if not hasattr(batch_obj, "id"):
        batch_obj.id = 1
    module.Batch = type(
        "BatchStub",
        (),
        {"getById": staticmethod(lambda _batch_id, result=batch_obj: result)},
    )


def test_init_initializes_task_service(monkeypatch):
    module = _load_batch_service_module("init")
    _configure_steps_and_status(module)

    captured = {}
    batch = SimpleNamespace(request={"promptIds": [1]}, start_step_id=1, end_step_id=5)
    _make_batch_module(module, batch)

    class DummyTaskService:
        def __init__(self, batch_arg, task_id, prompt_ids):
            captured["batch"] = batch_arg
            captured["task_id"] = task_id
            captured["prompt_ids"] = prompt_ids
            self.task = SimpleNamespace(cancelled_at=None, task_status_id=module.TaskStatus.QUEUED, save=lambda: None)
            self.report = SimpleNamespace(name="rep", id=1)

    module.TaskService = DummyTaskService
    module.trigger_overview_query = lambda: None

    service = module.BatchService(5, 9)

    assert captured == {"batch": batch, "task_id": 9, "prompt_ids": [1]}
    assert isinstance(service.task_service, DummyTaskService)


def test_init_raises_when_batch_missing():
    module = _load_batch_service_module("missing")
    _configure_steps_and_status(module)

    module.Batch = type("BatchStub", (), {"getById": staticmethod(lambda _batch_id: None)})

    with pytest.raises(ValueError):
        module.BatchService(1, 2)


def test_execute_skips_when_batch_cancelled(monkeypatch):
    module = _load_batch_service_module("cancelled")
    _configure_steps_and_status(module)

    batch = SimpleNamespace(
        cancelled_at=object(),
        request={},
        start_step_id=1,
        end_step_id=5,
        name="Batch",
        id=1,
    )
    _make_batch_module(module, batch)

    class DummyTaskService:
        def __init__(self, *_args, **_kwargs):
            self.task = SimpleNamespace(cancelled_at=None, task_status_id=module.TaskStatus.QUEUED, save=lambda: None)
            self.report = SimpleNamespace(name="rep", id=1)
        def set_execution_time(self, *_args, **_kwargs):
            raise AssertionError("set_execution_time should not be called")

    module.TaskService = DummyTaskService
    module.trigger_overview_query = lambda: (_ for _ in ()).throw(AssertionError("trigger should not be called"))

    service = module.BatchService(1, 2)
    service.orchestrate = lambda: (_ for _ in ()).throw(AssertionError("orchestrate should not run"))

    service.execute()


def test_execute_runs_orchestrate_and_updates(monkeypatch):
    module = _load_batch_service_module("execute")
    _configure_steps_and_status(module)

    saved_calls = []
    exec_times = []
    triggers = []

    batch = SimpleNamespace(
        cancelled_at=None,
        request={},
        start_step_id=1,
        end_step_id=5,
        name="Batch",
        id=2,
    )
    _make_batch_module(module, batch)

    class DummyTaskService:
        def __init__(self, *_args, **_kwargs):
            self.report = SimpleNamespace(id=10, name="Report")
            self.task = SimpleNamespace(
                cancelled_at=None,
                task_status_id=module.TaskStatus.QUEUED,
                save=lambda: saved_calls.append(True),
            )
        def set_execution_time(self, ms):
            exec_times.append(ms)
        def set_task_status_id(self, *_args, **_kwargs):
            pass

    module.TaskService = DummyTaskService
    module.trigger_overview_query = lambda: triggers.append(True)

    times = iter([1_000_000_000_000, 1_000_050_000_000])
    monkeypatch.setattr(module.time, "time_ns", lambda: next(times))

    service = module.BatchService(1, 2)

    orchestrated = []
    service.orchestrate = lambda: orchestrated.append(True)

    service.execute()

    assert orchestrated == [True]
    assert len(saved_calls) == 1
    assert len(exec_times) == 1
    assert triggers == [True]


def test_execute_returns_when_task_cancelled():
    module = _load_batch_service_module("task_cancelled")
    _configure_steps_and_status(module)

    batch = SimpleNamespace(
        cancelled_at=None,
        request={},
        start_step_id=1,
        end_step_id=5,
        name="Batch",
    )
    _make_batch_module(module, batch)

    class DummyTaskService:
        def __init__(self, *_args, **_kwargs):
            self.task = SimpleNamespace(cancelled_at=object(), task_status_id=module.TaskStatus.QUEUED, save=lambda: None)
            self.report = SimpleNamespace(name="rep", id=1)
        def set_execution_time(self, *_args, **_kwargs):
            raise AssertionError("set_execution_time should not be called")

    module.TaskService = DummyTaskService
    module.trigger_overview_query = lambda: (_ for _ in ()).throw(AssertionError("trigger should not be called"))

    service = module.BatchService(1, 2)
    service.orchestrate = lambda: (_ for _ in ()).throw(AssertionError("orchestrate should not run"))

    service.execute()


def test_orchestrate_runs_steps_and_completes(monkeypatch):
    module = _load_batch_service_module("orchestrate")
    _configure_steps_and_status(module)

    calls = []
    status_changes = []
    triggers = []

    batch = SimpleNamespace(
        cancelled_at=None,
        request={},
        start_step_id=module.Step.REPORT_DISSECTION,
        end_step_id=module.Step.EXPRESSION_EVALUATION,
        name="Batch",
        id=4,
    )
    _make_batch_module(module, batch)

    class DummyTaskService:
        def __init__(self, *_args, **_kwargs):
            self.report = SimpleNamespace(name="Rep", id=1)
            self.task = SimpleNamespace(cancelled_at=None, task_status_id=module.TaskStatus.QUEUED)
        def run_blocks_step(self):
            calls.append("blocks")
            return False
        def run_embeddings_step(self):
            calls.append("embeddings")
            return False
        def run_similarities_step(self):
            calls.append("similarities")
            return False
        def run_answers_step(self, batch_id):
            calls.append(("answers", batch_id))
            return False
        def run_evaluations_step(self):
            calls.append("evaluations")
        def all_blocks_have_valid_embeddings(self):
            return False
        def set_task_status_id(self, status, message=None):
            status_changes.append((status, message))
        def dump_state(self):
            raise AssertionError("dump_state should not be called")

    module.TaskService = DummyTaskService
    module.trigger_overview_query = lambda: triggers.append(True)
    module.logger.error = lambda *_args, **_kwargs: None

    service = module.BatchService(1, 2)
    service.orchestrate()

    assert calls == [
        "blocks",
        "embeddings",
        "similarities",
        ("answers", batch.id),
        "evaluations",
    ]
    assert status_changes[-1][0] == module.TaskStatus.COMPLETED
    assert len(triggers) == 4


def test_orchestrate_handles_exception(monkeypatch):
    module = _load_batch_service_module("orchestrate_error")
    _configure_steps_and_status(module)

    status_changes = []
    triggers = []

    batch = SimpleNamespace(
        cancelled_at=None,
        request={},
        start_step_id=module.Step.REPORT_DISSECTION,
        end_step_id=module.Step.EXPRESSION_EVALUATION,
        name="Batch",
    )
    _make_batch_module(module, batch)

    class DummyTaskService:
        def __init__(self, *_args, **_kwargs):
            self.report = SimpleNamespace(name="Rep", id=1)
            self.task = SimpleNamespace(cancelled_at=None, task_status_id=module.TaskStatus.QUEUED)
            self.dumped = False
        def run_blocks_step(self):
            raise ValueError("failure")
        def set_task_status_id(self, status, message=None):
            status_changes.append((status, message))
        def dump_state(self):
            self.dumped = True
        def all_blocks_have_valid_embeddings(self):
            return False
        def run_embeddings_step(self):
            raise AssertionError("should not be called")
        def run_similarities_step(self):
            raise AssertionError("should not be called")
        def run_answers_step(self, *_args, **_kwargs):
            raise AssertionError("should not be called")
        def run_evaluations_step(self):
            raise AssertionError("should not be called")

    module.TaskService = DummyTaskService
    module.trigger_overview_query = lambda: triggers.append(True)
    module.logger.error = lambda *_args, **_kwargs: None
    monkeypatch.setattr(builtins, "print", lambda *_args, **_kwargs: None)

    service = module.BatchService(1, 2)
    service.task_service.dumped = False

    service.orchestrate()

    assert status_changes[-1][0] == module.TaskStatus.CRITICAL_FAILURE
    assert status_changes[-1][1] == "failure"
    assert triggers == [True]
    assert service.task_service.dumped is True
