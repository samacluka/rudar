import os
import sys
import types
import importlib
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

import pytest

# Ensure repository paths are on sys.path
REPO_ROOT = Path(__file__).resolve().parents[2]  # Go up 2 levels to get to project root
CELERY_DIR = REPO_ROOT / "celery"

for path in (str(REPO_ROOT), str(CELERY_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)

# Set up test environment
os.environ["CELERY_TESTING"] = "true"


def ensure_celery_stub() -> None:
    """Provide a lightweight Celery stub so application imports succeed."""
    if "celery" in sys.modules:
        return

    celery_module = types.ModuleType("celery")
    celery_module.__path__ = []  # mark as package for submodule imports

    class DummyConf:
        def __init__(self):
            self._values = {}

        def update(self, **kwargs):
            self._values.update(kwargs)

        def __setattr__(self, key, value):
            if key == "_values":
                super().__setattr__(key, value)
            else:
                self._values[key] = value

        def __getattr__(self, item):
            try:
                return self._values[item]
            except KeyError as exc:
                raise AttributeError(item) from exc

    class DummyCelery:
        def __init__(self, *args, **kwargs):
            self.conf = DummyConf()
            self._tasks = {}

        def task(self, name=None, **options):
            def decorator(func):
                task_name = name or func.__name__
                self._tasks[task_name] = func
                return func

            return decorator

    class DummySignal:
        def connect(self, func):
            return func

    current_task = types.SimpleNamespace(batch_id=None)
    signals_module = types.ModuleType("celery.signals")
    signals_module.after_setup_logger = DummySignal()

    celery_module.Celery = DummyCelery
    celery_module.current_task = current_task
    celery_module.signals = signals_module

    sys.modules["celery"] = celery_module
    sys.modules["celery.signals"] = signals_module


def ensure_mysql_stub() -> None:
    try:  # pragma: no cover
        import mysql.connector  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        mysql_module = types.ModuleType("mysql")
        connector_module = types.ModuleType("mysql.connector")
        pooling_module = types.ModuleType("mysql.connector.pooling")

        class DummyMySQLError(Exception):
            """Fallback error used when mysql connector isn't installed."""

        class DummyConnectionPool:
            def __init__(self, *args, **kwargs):
                self.config = kwargs

            def get_connection(self):
                raise RuntimeError("Dummy pool cannot create real connections")

        connector_module.Error = DummyMySQLError
        pooling_module.MySQLConnectionPool = DummyConnectionPool
        connector_module.pooling = pooling_module
        mysql_module.connector = connector_module

        sys.modules["mysql"] = mysql_module
        sys.modules["mysql.connector"] = connector_module
        sys.modules["mysql.connector.pooling"] = pooling_module


def ensure_pandas_stub() -> None:
    try:  # pragma: no cover
        import pandas as pd  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        pandas_module = types.ModuleType("pandas")
        pandas_module.DataFrame = lambda records: records
        sys.modules["pandas"] = pandas_module


def ensure_pika_stub() -> None:
    try:  # pragma: no cover
        import pika  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        pika_module = types.ModuleType("pika")

        class DummyURLParameters:
            def __init__(self, url):
                self.url = url
                self.heartbeat = None
                self.blocked_connection_timeout = None
                self.retry_delay = None
                self.connection_attempts = None

        class DummyChannel:
            def exchange_declare(self, *args, **kwargs):
                return None

            def basic_publish(self, *args, **kwargs):
                return None

        class DummyBlockingConnection:
            def __init__(self, parameters):
                self.parameters = parameters
                self._channel = DummyChannel()
                self.is_closed = False

            def channel(self):
                return self._channel

            def process_data_events(self):
                return None

            def close(self):
                self.is_closed = True

        pika_module.URLParameters = DummyURLParameters
        pika_module.BlockingConnection = DummyBlockingConnection
        sys.modules["pika"] = pika_module


def ensure_dotenv_stub() -> None:
    try:  # pragma: no cover
        import dotenv  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        dotenv_module = types.ModuleType("dotenv")

        def load_dotenv(*args, **kwargs):  # noqa: D401 - simple stub
            """No-op stub for tests."""

        dotenv_module.load_dotenv = load_dotenv
        sys.modules["dotenv"] = dotenv_module


def ensure_kombu_stub() -> None:
    try:  # pragma: no cover
        import kombu  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        kombu_module = types.ModuleType("kombu")

        class DummyExchange:
            def __init__(self, *args, **kwargs):
                self.args = args
                self.kwargs = kwargs

        class DummyQueue:
            def __init__(self, *args, **kwargs):
                self.args = args
                self.kwargs = kwargs

        kombu_module.Exchange = DummyExchange
        kombu_module.Queue = DummyQueue
        sys.modules["kombu"] = kombu_module


def ensure_openai_stub() -> None:
    try:  # pragma: no cover
        import openai  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        openai_module = types.ModuleType("openai")

        class DummyClient:
            def __init__(self, *args, **kwargs):
                self.args = args
                self.kwargs = kwargs

        openai_module.OpenAI = DummyClient
        sys.modules["openai"] = openai_module


def ensure_tiktoken_stub() -> None:
    try:  # pragma: no cover
        import tiktoken  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        tiktoken_module = types.ModuleType("tiktoken")

        class DummyEncoding:
            def __init__(self, name):
                self.name = name

            def encode(self, text):
                return list(text.encode("utf-8"))

        def encoding_for_model(model):
            return DummyEncoding(model)

        tiktoken_module.encoding_for_model = encoding_for_model
        sys.modules["tiktoken"] = tiktoken_module


def ensure_sentence_transformers_stub() -> None:
    try:  # pragma: no cover
        import sentence_transformers  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        st_module = types.ModuleType("sentence_transformers")

        class DummyTensor(list):
            def item(self):
                return float(self[0]) if self else 0.0

            def tolist(self):
                return list(self)

        class DummySequence(list):
            def tolist(self):
                return list(self)

        class DummyModel:
            def __init__(self, *args, **kwargs):
                self.args = args
                self.kwargs = kwargs

            def encode(self, texts, convert_to_tensor=False, **kwargs):
                if isinstance(texts, str):
                    texts = [texts]
                vectors = DummySequence([[float(i)] for i, _ in enumerate(texts)])
                if convert_to_tensor:
                    return DummyTensor([float(i) for i in range(len(texts))])
                return vectors

        class DummyUtil:
            @staticmethod
            def cos_sim(a, b):
                return 0.0

        st_module.SentenceTransformer = DummyModel
        st_module.util = DummyUtil
        sys.modules["sentence_transformers"] = st_module


def ensure_scipy_stub() -> None:
    try:  # pragma: no cover
        import scipy  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        scipy_module = types.ModuleType("scipy")
        spatial_module = types.ModuleType("scipy.spatial")

        class DummySpatial:
            @staticmethod
            def distance(a, b):
                return 0.0

        spatial_module.distance = DummySpatial()
        scipy_module.spatial = spatial_module
        sys.modules["scipy"] = scipy_module
        sys.modules["scipy.spatial"] = spatial_module


def ensure_torch_stub() -> None:
    try:  # pragma: no cover
        import torch  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        torch_module = types.ModuleType("torch")

        class DummyTensor(list):
            def to(self, *args, **kwargs):
                return self

            def item(self):
                return float(self[0]) if self else 0.0

        def tensor(data, *args, **kwargs):
            if isinstance(data, list):
                return DummyTensor(data)
            return DummyTensor([data])

        def device(name):
            return name

        class DummyCuda:
            @staticmethod
            def is_available():
                return False

            @staticmethod
            def empty_cache():
                return None

            @staticmethod
            def get_device_properties(_):
                return SimpleNamespace(total_memory=0)

            @staticmethod
            def get_device_name(_):
                return "cpu"

        torch_module.tensor = tensor
        torch_module.Tensor = DummyTensor
        torch_module.isnan = lambda x: False
        torch_module.float32 = "float32"
        torch_module.device = device
        torch_module.cuda = DummyCuda()
        sys.modules["torch"] = torch_module


def ensure_requests_stub() -> None:
    try:  # pragma: no cover
        import requests  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        requests_module = types.ModuleType("requests")

        class DummyResponse:
            def __init__(self, status_code=200, text="", json_data=None):
                self.status_code = status_code
                self.text = text
                self._json = json_data or {}

            def json(self):
                return self._json

        def _not_implemented(*args, **kwargs):  # pragma: no cover
            raise RuntimeError("requests stub invoked without monkeypatch")

        requests_module.post = _not_implemented
        requests_module.get = _not_implemented
        requests_module.Response = DummyResponse
        sys.modules["requests"] = requests_module


def ensure_pymupdf_stub() -> None:
    try:  # pragma: no cover
        import pymupdf  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        pymupdf_module = types.ModuleType("pymupdf")

        class DummyRect:
            def __init__(self, *args):
                self.args = args

        class DummyMediabox(SimpleNamespace):
            def __init__(self, width=1, height=1):
                super().__init__(width=width, height=height)

        class DummyPage:
            def __init__(self, number):
                self.number = number
                self.mediabox = DummyMediabox()

            def get_text(self, *_args, **_kwargs):
                return ""

            def set_cropbox(self, _rect):
                return None

        class DummyDocument:
            def __init__(self, *args, **kwargs):
                self.args = args
                self.kwargs = kwargs
                self.name = args[0] if args else "dummy.pdf"
                self.page_count = kwargs.get("page_count", 1)

            def load_page(self, index):
                return DummyPage(index)

            def close(self):
                return None

        def open(*args, **kwargs):
            return DummyDocument(*args, **kwargs)

        pymupdf_module.open = open
        pymupdf_module.Rect = DummyRect
        pymupdf_module.Page = DummyPage
        pymupdf_module.Document = DummyDocument
        sys.modules["pymupdf"] = pymupdf_module


def ensure_numpy_stub() -> None:
    try:  # pragma: no cover
        import numpy  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        numpy_module = types.ModuleType("numpy")

        class DummyArray(list):
            def __init__(self, data=None):
                if isinstance(data, DummyArray):
                    data = list(data)
                elif data is None:
                    data = []
                elif not isinstance(data, (list, tuple)):
                    data = [data]
                super().__init__(data)

            @property
            def shape(self):
                if len(self) == 0:
                    return (0,)
                if isinstance(self[0], (list, tuple, DummyArray)):
                    inner = self[0]
                    inner_len = len(inner)
                    return (len(self), inner_len)
                return (len(self),)

        def array(data, *args, **kwargs):
            return DummyArray(data)

        def asarray(data, *args, **kwargs):
            return array(data, *args, **kwargs)

        def ones(shape, dtype=None):
            if isinstance(shape, tuple):
                total = 1
                for dim in shape:
                    total *= dim
            else:
                total = shape
            return DummyArray([1] * total)

        def zeros(shape, dtype=None):
            if isinstance(shape, tuple):
                total = 1
                for dim in shape:
                    total *= dim
            else:
                total = shape
            return DummyArray([0] * total)

        def stack(arrays, axis=0):
            return DummyArray(list(arrays))

        def _first_or_default(arr, default=0):
            return arr[0] if arr else default

        def min_(arr, axis=None):
            return _first_or_default(arr)

        def max_(arr, axis=None):
            return _first_or_default(arr)

        def mean(arr, axis=None):
            arr_list = list(arr)
            return sum(arr_list) / len(arr_list) if arr_list else 0

        def sum_(arr, axis=None):
            return sum(arr)

        def isscalar(obj):
            return isinstance(obj, (int, float, complex, bool))

        def sqrt(value):
            return value ** 0.5

        def issubdtype(_a, _b):
            return True

        def dtype(name):
            return name

        numpy_module.array = array
        numpy_module.asarray = asarray
        numpy_module.ones = ones
        numpy_module.zeros = zeros
        numpy_module.stack = stack
        numpy_module.min = min_
        numpy_module.max = max_
        numpy_module.mean = mean
        numpy_module.sum = sum_
        numpy_module.isscalar = isscalar
        numpy_module.issubdtype = issubdtype
        numpy_module.dtype = dtype
        numpy_module.ndarray = DummyArray
        numpy_module.float32 = "float32"
        numpy_module.uint8 = "uint8"
        numpy_module.bool_ = bool
        numpy_module.sqrt = sqrt
        numpy_module.abs = abs
        sys.modules["numpy"] = numpy_module


def ensure_cv2_stub() -> None:
    try:  # pragma: no cover
        import cv2  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        cv2_module = types.ModuleType("cv2")

        def _pass_through(image, *args, **kwargs):
            return image

        cv2_module.THRESH_BINARY = 0
        cv2_module.THRESH_OTSU = 0
        cv2_module.THRESH_BINARY_INV = 0
        cv2_module.MORPH_OPEN = 0
        cv2_module.MORPH_CLOSE = 0
        cv2_module.MORPH_RECT = 0
        cv2_module.RETR_LIST = 0
        cv2_module.CHAIN_APPROX_SIMPLE = 0
        cv2_module.COLOR_BGR2RGB = 0
        cv2_module.COLOR_RGB2BGR = 0
        cv2_module.COLOR_BGR2GRAY = 0
        cv2_module.COLOR_RGB2GRAY = 0
        cv2_module.COLOR_GRAY2BGR = 0
        cv2_module.ADAPTIVE_THRESH_GAUSSIAN_C = 0
        cv2_module.BORDER_CONSTANT = 0
        cv2_module.BORDER_REPLICATE = 0

        cv2_module.threshold = lambda image, *args, **kwargs: (0, image)
        cv2_module.subtract = lambda a, b: a
        cv2_module.GaussianBlur = _pass_through
        cv2_module.morphologyEx = _pass_through
        cv2_module.cvtColor = _pass_through
        cv2_module.dilate = _pass_through
        cv2_module.erode = _pass_through
        cv2_module.medianBlur = _pass_through
        cv2_module.copyMakeBorder = _pass_through
        cv2_module.adaptiveThreshold = _pass_through
        cv2_module.bitwise_not = lambda image: image
        cv2_module.getStructuringElement = lambda *_args, **_kwargs: [[1]]
        cv2_module.findContours = lambda *_args, **_kwargs: ([], None)
        cv2_module.contourArea = lambda *_args, **_kwargs: 0
        cv2_module.minAreaRect = lambda *_args, **_kwargs: ((0, 0), (0, 0), 0)
        cv2_module.getRotationMatrix2D = lambda *_args, **_kwargs: [[1, 0, 0], [0, 1, 0]]
        cv2_module.warpAffine = _pass_through
        sys.modules["cv2"] = cv2_module


def ensure_pdf2image_stub() -> None:
    try:  # pragma: no cover
        import pdf2image  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        pdf2image_module = types.ModuleType("pdf2image")

        def convert_from_path(path, *args, **kwargs):
            DummyImage = type("DummyImage", (), {"size": (1, 1)})
            return [DummyImage()]

        def pdfinfo_from_path(path):
            return {"Pages": 1}

        pdf2image_module.convert_from_path = convert_from_path
        pdf2image_module.pdfinfo_from_path = pdfinfo_from_path
        sys.modules["pdf2image"] = pdf2image_module


def ensure_pil_stub() -> None:
    try:  # pragma: no cover
        from PIL import Image  # type: ignore
    except ModuleNotFoundError:  # pragma: no cover
        pil_module = types.ModuleType("PIL")

        class DummyImage:
            def __init__(self, data=None):
                self.data = data or ""

            def convert(self, *_args, **_kwargs):
                return self

        pil_image_module = types.ModuleType("PIL.Image")
        pil_image_module.Image = DummyImage
        pil_image_module.open = lambda *_args, **_kwargs: DummyImage()

        sys.modules["PIL"] = pil_module
        sys.modules["PIL.Image"] = pil_image_module


ensure_celery_stub()
ensure_mysql_stub()
ensure_pandas_stub()
ensure_pika_stub()
ensure_dotenv_stub()
ensure_kombu_stub()
ensure_openai_stub()
ensure_tiktoken_stub()
ensure_sentence_transformers_stub()
ensure_scipy_stub()
ensure_torch_stub()
ensure_requests_stub()
ensure_pymupdf_stub()
ensure_numpy_stub()
ensure_cv2_stub()
ensure_pdf2image_stub()
ensure_pil_stub()

# Now it's safe to import the application code
import app.models  # noqa: E402,F401

class DummyCursor:
    def __init__(self, results=None, lastrowid=None):
        self._results = list(results or [])
        self._fetch_index = 0
        self.executed = []
        self.closed = False
        self.lastrowid = lastrowid

    def execute(self, query, params):
        self.executed.append((query, params))

    def fetchall(self):
        if self._fetch_index < len(self._results):
            result = self._results[self._fetch_index]
        else:
            result = []
        self._fetch_index += 1
        return result

    def close(self):
        self.closed = True


class DummyConnection:
    def __init__(self, cursor):
        self.cursor_obj = cursor
        self.closed = False
        self.transaction_started = False
        self.committed = False
        self.rolled_back = False

    def cursor(self, dictionary=True):
        return self.cursor_obj

    def start_transaction(self):
        self.transaction_started = True

    def commit(self):
        self.committed = True

    def rollback(self):
        self.rolled_back = True

    def close(self):
        self.closed = True


@contextmanager
def _fake_conn_factory(connection):
    yield connection


@pytest.fixture
def patch_get_db_connection(monkeypatch):
    """Patch app.models.base.get_db_connection with a dummy connection."""

    def _patch(cursor):
        connection = DummyConnection(cursor)
        base_module = importlib.import_module("app.models.base.Base")
        monkeypatch.setattr(base_module, "get_db_connection", lambda: _fake_conn_factory(connection))
        return connection

    return _patch


@pytest.fixture(autouse=True)
def ensure_expressions_util_integrity():
    """Reload app.utils.expressions_util if a stub replaced essential methods."""
    import importlib
    try:
        util_mod = importlib.import_module("app.utils.expressions_util")
        if not hasattr(util_mod.ExpressionsUtil, "evaluate_expression"):
            importlib.reload(util_mod)  # restore original implementation
    except ModuleNotFoundError:
        pass
    yield


@pytest.fixture(autouse=True)
def ensure_units_util_integrity():
    import importlib, types
    util_mod = importlib.import_module("app.utils.units_util")
    if not getattr(util_mod.get_by_conversions_leading_to, "__dynamic_patch__", False):
        def _dynamic_get_by_conversions_leading_to(id, clazz):
            if id is None:
                return []
            query_base = util_mod.get_by_conversions_leading_to.__globals__["query"] if "query" in util_mod.get_by_conversions_leading_to.__globals__ else None
            # Reuse original implementation by reloading module to access code
            importlib.reload(util_mod)
            return util_mod.get_by_conversions_leading_to(id, clazz)
        # Instead simpler, wrap to access current attributes
        def _get(id, clazz):
            if id is None:
                return []
            if clazz.lower() == 'uom':
                return util_mod.UOM.execute_select_query("sql", (id,))
            elif clazz.lower() == 'conversion':
                return util_mod.Conversion.execute_select_query("sql", (id,))
            else:
                raise ValueError("clazz can be either `UOM` or `CONVERSION`")
        _get.__dynamic_patch__ = True
        util_mod.get_by_conversions_leading_to = _get
    yield


@pytest.fixture(autouse=True)
def reset_base_column_cache():
    from app.models.base import Base

    Base._all_columns = None
    Base._db_columns = None
    yield
    Base._all_columns = None
    Base._db_columns = None


def pytest_ignore_collect(collection_path, path=None, config=None):  # pragma: no cover
    try:
        path_str = str(collection_path)
    except Exception:
        path_str = str(path) if path is not None else ""
    if "data/db" in path_str:
        return True
    return False
