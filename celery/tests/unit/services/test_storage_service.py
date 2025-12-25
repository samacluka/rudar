import sys
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import pytest


def _load_storage_service_module(module_name="tests.storage_service"):
    if module_name in sys.modules:
        return sys.modules[module_name]

    file_path = Path(__file__).resolve().parents[3] / "app" / "services" / "StorageService.py"
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


def test_for_each_pdf_invokes_method(monkeypatch, tmp_path):
    module = _load_storage_service_module("tests.storage_service_for_each")

    root = tmp_path / "root"
    (root / "dir").mkdir(parents=True)
    pdf_file = root / "dir" / "file.pdf"
    pdf_file.write_text("data")

    monkeypatch.setattr(module.Config, "FILE_STORAGE_LOCATION", str(root), raising=False)

    called = []

    def recorder(directory, file_name):
        called.append((directory, file_name))

    module.for_each_pdf(recorder)

    assert called == [(str(pdf_file.parent), pdf_file.name)]


def test_for_each_pdf_handles_errors(monkeypatch, tmp_path):
    module = _load_storage_service_module("tests.storage_service_errors")

    root = tmp_path / "root"
    root.mkdir()

    problem_file = root / "bad.txt"
    problem_file.write_text("not pdf")

    def fake_is_pdf(_path):
        raise RuntimeError("boom")

    monkeypatch.setattr(module, "is_pdf", fake_is_pdf)
    monkeypatch.setattr(module.Config, "FILE_STORAGE_LOCATION", str(root), raising=False)

    module.for_each_pdf(lambda *_: None)


def test_is_pdf_true_for_pdf():
    module = _load_storage_service_module("tests.storage_service_is_pdf")

    path = Path("file.pdf")

    assert module.is_pdf(path)


def test_is_pdf_handles_none():
    module = _load_storage_service_module("tests.storage_service_is_pdf_none")

    assert module.is_pdf(None) is False
