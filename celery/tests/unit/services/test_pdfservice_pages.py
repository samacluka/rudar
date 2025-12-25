import sys
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path


def _load_pages_module():
    module_name = "tests.pdf_pages"
    if module_name in sys.modules:
        return sys.modules[module_name]

    # Keep import isolation – no stubs needed because pages.py has no heavy deps
    file_path = (
        Path(__file__).resolve().parents[4]
        / "celery" / "app" / "services" / "PDFService" / "components" / "pages.py"
    )
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


pages = _load_pages_module()


def test_is_likely_section_title():
    assert pages.is_likely_section_title("Introduction", ["Introduction"])
    assert not pages.is_likely_section_title("Random", ["Introduction"])


def test_fill_to_first_page():
    result = pages.fill_to_first_page([3, 5])
    assert 0 in result and 4 in result and 5 in result


def test_fill_to_last_page():
    result = pages.fill_to_last_page([5, 6], 10)
    assert 5 in result and 9 in result
