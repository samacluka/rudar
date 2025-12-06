import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import pytest


def _load_helpers_module():
    """Load utils.helpers directly without importing the entire app.services package."""
    module_name = "tests.pdf_helpers"
    if module_name in sys.modules:
        return sys.modules[module_name]

    # Provide a minimal stub for pymupdf beforehand (conftest may already do this)
    if "pymupdf" not in sys.modules:
        pymupdf_stub = types.ModuleType("pymupdf")

        class _Rect(tuple):
            pass

        pymupdf_stub.Rect = _Rect
        pymupdf_stub.open = lambda *a, **kw: types.SimpleNamespace(
            insert_page=lambda *a, **kw: None,
            convert_to_pdf=lambda: b"PDF",
            close=lambda: None,
        )
        sys.modules["pymupdf"] = pymupdf_stub

    file_path = (
        Path(__file__).resolve().parents[4]
        / "celery" / "app" / "services" / "PDFService" / "utils" / "helpers.py"
    )
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


helpers = _load_helpers_module()


def test_expand_bbox_upwards():
    bbox = (0, 0, 100, 100)
    assert helpers.expand_bbox(bbox, True, 10) == (0, -10, 100, 100)


def test_expand_bbox_downwards():
    bbox = (0, 0, 100, 100)
    assert helpers.expand_bbox(bbox, False, 10) == (0, 0, 100, 110)


class DummyPage:
    """Minimal stub mimicking a PyMuPDF page used for redaction tests."""

    def __init__(self):
        self.number = 1
        self.add_redact_calls = 0
        self.redactions_applied = False

    def add_redact_annot(self, rect, fill=(0, 0, 0)):
        self.add_redact_calls += 1
        self.last_rect = rect

    def apply_redactions(self):
        self.redactions_applied = True


def test_redact_bbox_from_page():
    page = DummyPage()
    returned = helpers.redact_bbox_from_page(page, (0, 0, 10, 10))
    assert returned is page
    assert page.add_redact_calls == 1
    assert page.redactions_applied


def test_replace_page_in_pdf(monkeypatch):
    class DummyPDF:
        def __init__(self):
            self.deleted_pages = []
            self.inserted_pages = []

        def delete_page(self, num):
            self.deleted_pages.append(num)

        def insert_pdf(self, *args, **kwargs):
            self.inserted_pages.append((args, kwargs))

    class DummyTempDoc:
        def insert_page(self, *args, **kwargs):
            pass

        def convert_to_pdf(self):
            return b"PDFDATA"

        def close(self):
            pass

    # Patch pymupdf.open inside helpers
    monkeypatch.setattr(helpers, "pymupdf", helpers.pymupdf, raising=False)
    monkeypatch.setattr(helpers.pymupdf, "open", lambda *a, **kw: DummyTempDoc())

    pdf_doc = DummyPDF()
    dummy_page = types.SimpleNamespace(get_text=lambda mode: "dummy text")

    helpers.replace_page_in_pdf(pdf_doc, 0, dummy_page)

    assert pdf_doc.deleted_pages == [0]
    assert pdf_doc.inserted_pages



class DummyPage:
    """Minimal stub mimicking a PyMuPDF page used only for redaction testing."""

    def __init__(self):
        self.number = 1
        self.add_redact_calls = 0
        self.redactions_applied = False

    # The helpers module calls these two methods – we just record the calls.
    def add_redact_annot(self, rect, fill=(0, 0, 0)):
        self.add_redact_calls += 1
        self.last_rect = rect

    def apply_redactions(self):
        self.redactions_applied = True


def test_redact_bbox_from_page():
    page = DummyPage()
    returned = helpers.redact_bbox_from_page(page, (0, 0, 10, 10))

    # Function returns the original page instance and applies the redaction.
    assert returned is page
    assert page.add_redact_calls == 1
    assert page.redactions_applied is True


def test_replace_page_in_pdf(monkeypatch):
    """Ensure helpers.replace_page_in_pdf deletes & inserts pages as expected.

    We monkey-patch pymupdf.open so no real file operations are performed.
    """

    class DummyPDF:
        def __init__(self):
            self.deleted_pages = []
            self.inserted_pages = []

        def delete_page(self, num):
            self.deleted_pages.append(num)

        def insert_pdf(self, *args, **kwargs):
            # Record args – content itself isn't important for the test.
            self.inserted_pages.append((args, kwargs))

    class DummyTempDoc:
        def insert_page(self, *args, **kwargs):
            return None

        def convert_to_pdf(self):
            return b"PDFDATA"

        def close(self):
            pass

    # Patch pymupdf.open inside the helpers module.
    monkeypatch.setattr(helpers, "pymupdf", helpers.pymupdf, raising=False)
    monkeypatch.setattr(helpers.pymupdf, "open", lambda *a, **kw: DummyTempDoc())

    pdf_doc = DummyPDF()
    dummy_page = types.SimpleNamespace(get_text=lambda mode: "dummy text")

    helpers.replace_page_in_pdf(pdf_doc, 0, dummy_page)

    assert pdf_doc.deleted_pages == [0]
    assert pdf_doc.inserted_pages, "insert_pdf should have been called at least once"
