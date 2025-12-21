import sys
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch, MagicMock

import pytest

# Add the app directory to Python path
app_path = Path(__file__).resolve().parents[3] / "app"
sys.path.insert(0, str(app_path))

class MockSimilarity:
    def __init__(self, report_id=None, block_id=None, relatedness=None):
        self.report_id = report_id
        self.block_id = block_id
        self.relatedness = relatedness
        
class MockBlock:
    def __init__(self, id=None, report_id=None, text=None):
        self.id = id
        self.report_id = report_id
        self.text = text

def _load_search_service_module():
    """Load SearchService module dynamically to avoid dependency issues"""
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
    """Load real SearchService with minimal mocking for import issues only"""
    module = _load_search_service_module()
    
    monkeypatch.setattr(module, "get_spring_url", lambda: "http://spring")
    monkeypatch.setattr(module.Config, "SPRING_API_KEY", "secret", raising=False)
    
    return module, module.SearchService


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
    
    def fake_post(url, headers):
        raise RuntimeError("boom")

    monkeypatch.setattr(module.requests, "post", fake_post)

    assert service.index_pdf(42) is False
    assert "boom" in caplog.text


def test_query_success(monkeypatch, search_service_module):
    module, service = search_service_module
    
    payload = [
        {"blockId": 1, "text": "result 1", "relatedness": 0.9},
        {"blockId": 2, "text": "result 2", "relatedness": 0.8},
        {"blockId": 3, "text": "result 3", "relatedness": 0.7}
    ]

    def fake_get(url, params, headers):
        assert url == "http://spring/api/search/query"
        assert params == {"q": "term", "reportId": 10, "page": 1, "size": 5}
        assert headers == {"X-API-KEY": "secret"}
        return SimpleNamespace(json=lambda: payload)

    monkeypatch.setattr(module.requests, "get", fake_get)
    monkeypatch.setattr(module, "Similarity", MockSimilarity)
    monkeypatch.setattr(module, "Block", MockBlock)

    result = service.query("term", 10, page=1, size=5)
    assert len(result) == 3
    assert result[0].block_id == 1
    assert result[0].report_id == 10
    assert result[0].block.text == "result 1"
    assert result[0].relatedness == -1


def test_query_exception(monkeypatch, search_service_module, caplog):
    module, service = search_service_module
    
    def fake_get(url, params, headers):
        raise ValueError("bad request")

    monkeypatch.setattr(module.requests, "get", fake_get)

    assert service.query("term", 1) == []
    assert "bad request" in caplog.text
