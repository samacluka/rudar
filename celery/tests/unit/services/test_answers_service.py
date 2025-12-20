import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


def _install_service_stubs():
    package_name = "app.services"
    package = sys.modules.get(package_name)
    if package is None or not getattr(package, "__test_stub__", False):
        package = types.ModuleType(package_name)
        package.__path__ = []  # mark as package
        package.__test_stub__ = True
        sys.modules[package_name] = package

    def register_module(name: str, attrs: dict) -> None:
        full_name = f"{package_name}.{name}"
        module = types.ModuleType(full_name)
        module.__test_stub__ = True
        for key, value in attrs.items():
            setattr(module, key, value)
        sys.modules[full_name] = module
        setattr(package, name, module)

    register_module("AgentService", {"ask_and_save": lambda *args, **kwargs: None})
    register_module("SimilaritiesService", {"get_similarities_by_report_and_prompt_ids": lambda *args, **kwargs: []})
    register_module("PromptsService", {"PromptsService": type("PromptsServiceStub", (), {})})
    register_module("ParametersService", {"ParametersService": type("ParametersServiceStub", (), {"get_unverified_parameters_by_prompt_id": staticmethod(lambda *args, **kwargs: [])})})


def _load_answers_service_module():
    module_name = "tests.answers_service"
    if module_name in sys.modules:
        del sys.modules[module_name]

    _install_service_stubs()

    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "AnswersService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


def test_load_prompt_data_populates_dependencies():
    module = _load_answers_service_module()

    report = SimpleNamespace(id=10)
    prompt = SimpleNamespace(id=3)

    module.ParametersService = SimpleNamespace(
        get_unverified_parameters_by_prompt_id=lambda report_id, prompt_ids: ["param", report_id, tuple(prompt_ids)]
    )
    module.get_similarities_by_report_and_prompt_ids = lambda report_id, prompt_ids: ["sim", report_id, tuple(prompt_ids)]

    result = module.AnswersService._load_prompt_data(report, prompt)

    assert result.parameters == ["param", report.id, (prompt.id,)]
    assert result.similarities == ["sim", report.id, (prompt.id,)]


def test_for_each_prompt_loads_and_sums_costs(monkeypatch):
    module = _load_answers_service_module()

    loaded = []

    def fake_loader(report, prompt):
        loaded.append(prompt.id)
        prompt.prepared = True
        return prompt

    monkeypatch.setattr(module.AnswersService, "_load_prompt_data", fake_loader)

    captured = {}

    def fake_ask(batch_id, prompt, report, task):
        captured.setdefault("calls", []).append((batch_id, prompt.id))
        return prompt.cost

    monkeypatch.setattr(module, "ask_and_save", fake_ask)

    prompts = [SimpleNamespace(id=1, cost=2), SimpleNamespace(id=2, cost=None), SimpleNamespace(id=3, cost=3)]
    report = SimpleNamespace(id=9)
    task = SimpleNamespace()

    total = module.AnswersService._for_each_prompt(7, prompts, report, task)

    assert loaded == [1, 2, 3]
    assert captured["calls"] == [(7, 1), (7, 2), (7, 3)]
    assert total == 5  # None cost skipped


def test_generate_and_save_answers_aggregates_costs(monkeypatch):
    module = _load_answers_service_module()

    sentinel_calls = {}

    def fake_get_unverified_prompts(**_kwargs):  # pragma: no cover - should not be called directly
        raise AssertionError("should be passed as callback only")

    module.PromptsService = SimpleNamespace(get_unverified_prompts=fake_get_unverified_prompts)

    def fake_for_each(func, query_args, callback, state, results_kw):
        sentinel_calls["func"] = func
        sentinel_calls["query_args"] = query_args
        sentinel_calls["callback"] = callback
        sentinel_calls["state"] = state
        sentinel_calls["results_kw"] = results_kw
        return [2, 5, 3]

    module.Prompt = SimpleNamespace(for_each_in=fake_for_each)

    batch_id = 11
    prompt_ids = [4, 5]
    report = SimpleNamespace(id=6)
    task = SimpleNamespace()

    result = module.AnswersService.generate_and_save_answers(batch_id, prompt_ids, report, task)

    assert result == 10
    assert sentinel_calls["func"] is module.PromptsService.get_unverified_prompts
    assert sentinel_calls["query_args"] == {
        "report_id": report.id,
        "prompt_ids": prompt_ids,
        "offset": 0,
        "limit": 100,
    }
    assert sentinel_calls["state"] == {
        "batch_id": batch_id,
        "prompts": [],
        "report": report,
        "task": task,
    }
    assert sentinel_calls["callback"] is module.AnswersService._for_each_prompt
    assert sentinel_calls["results_kw"] == "prompts"
