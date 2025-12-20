import sys
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace

import pytest


def _load_search_service_module():
    module_name = "tests.search_service"
    if module_name in sys.modules:
        return sys.modules[module_name]

    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "SearchService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


@pytest.fixture
def search_service_module(monkeypatch):
    module = _load_search_service_module()
    service = module.SearchService

    monkeypatch.setattr(module, "get_spring_url", lambda: "http://spring" )
    monkeypatch.setattr(module.Config, "SPRING_API_KEY", "secret", raising=False)

    return module, service


def test_index_pdf_success(monkeypatch, search_service_module):
    module, service = search_service_module

    captured = {}

    def fake_post(url, headers):
        captured["url"] = url
        captured["headers"] = headers
        return SimpleNamespace(status_code=200, text="ok")

    monkeypatch.setattr(module.requests, "post", fake_post)

    assert service.index_pdf(42) is True
    assert captured["url"] == "http://spring/api/search/index/42"
    assert captured["headers"] == {"X-API-KEY": "secret"}


def test_index_pdf_failure_status(monkeypatch, search_service_module, caplog):
    module, service = search_service_module

    def fake_post(url, headers):
        return SimpleNamespace(status_code=500, text="error")

    monkeypatch.setattr(module.requests, "post", fake_post)

    assert service.index_pdf(42) is False
    assert any("Indexing failed" in message for message in caplog.text.splitlines())


def test_index_pdf_exception(monkeypatch, search_service_module, caplog):
    module, service = search_service_module

    def fake_post(url, headers):  # pragma: no cover - for defensive branch
        raise RuntimeError("boom")

    monkeypatch.setattr(module.requests, "post", fake_post)

    assert service.index_pdf(42) is False
    assert "boom" in caplog.text


def test_query_success(monkeypatch, search_service_module):
    module, service = search_service_module

    payload = {"items": [1, 2, 3]}

    def fake_get(url, params, headers):
        assert url == "http://spring/api/search/query"
        assert params == {"q": "term", "reportId": 1, "page": 1, "size": 5}
        assert headers == {"X-API-KEY": "secret"}
        return SimpleNamespace(json=lambda: payload)

    monkeypatch.setattr(module.requests, "get", fake_get)

    assert service.query("term", 1, page=1, size=5) is payload


def test_query_exception(monkeypatch, search_service_module, caplog):
    module, service = search_service_module

    def fake_get(url, params, headers):
        raise ValueError("bad request")

    monkeypatch.setattr(module.requests, "get", fake_get)

    assert service.query("term", 1) == []
    assert "bad request" in caplog.text
