import sys
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path


def _load_tablehtml_module():
    module_name = "tests.pdf_tablehtml"
    if module_name in sys.modules:
        return sys.modules[module_name]

    file_path = (
        Path(__file__).resolve().parents[4]
        / "celery" / "app" / "services" / "PDFService" / "components" / "tables" / "TableHTML.py"
    )
    loader = SourceFileLoader(module_name, str(file_path))
    spec = spec_from_loader(module_name, loader)
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    loader.exec_module(module)
    return module


TableHTML = _load_tablehtml_module()


def test_baseelem_render():
    elem = TableHTML.BaseElem(tag="span", props={"class": "txt"})
    rendered = elem.render("hello")
    assert rendered == '<span class="txt">hello</span>'
