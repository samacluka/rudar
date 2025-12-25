import importlib
import sys

import pytest


class FakeConnection:
    def __init__(self):
        self.closed = False
        self.close_calls = 0

    def close(self):
        self.closed = True
        self.close_calls += 1


class FakePool:
    def __init__(self, error_type):
        self.error_type = error_type
        self.get_connection_calls = 0
        self.should_raise = False
        self.connection = FakeConnection()

    def get_connection(self):
        self.get_connection_calls += 1
        if self.should_raise:
            raise self.error_type("boom")
        return self.connection


@pytest.fixture
def db_util_module(monkeypatch):
    # Ensure we use the real implementation, not any prior test stub.
    # Service tests may have installed stub "app" / "app.utils" modules
    # using a custom _ensure helper; detect those via the __test_stub__ flag
    # and remove them so that Python can import the real package.
    for name in ("app.utils.db_util", "app.utils", "app"):
        mod = sys.modules.get(name)
        if mod is not None and getattr(mod, "__test_stub__", False):
            sys.modules.pop(name, None)
        elif name == "app.utils.db_util":
            # Always drop the leaf module so we get a clean reload.
            sys.modules.pop(name, None)

    db_util = importlib.import_module("app.utils.db_util")

    mysql_module = importlib.import_module("mysql")
    pool = FakePool(mysql_module.connector.Error)
    monkeypatch.setattr(db_util, "connection_pool", pool)

    return db_util, pool


def test_get_db_connection_returns_connection(db_util_module):
    db_util, pool = db_util_module

    with db_util.get_db_connection() as connection:
        assert connection is pool.connection

    assert pool.get_connection_calls == 1
    assert pool.connection.closed is True
    assert pool.connection.close_calls == 1


def test_get_db_connection_logs_and_raises(db_util_module, caplog):
    db_util, pool = db_util_module
    pool.should_raise = True

    with pytest.raises(Exception) as excinfo:
        with db_util.get_db_connection():
            pass

    assert "boom" in str(excinfo.value)
    assert pool.get_connection_calls == 1
    # Ensure error message logged
    assert any("Error while connecting to MySQL" in message for message in caplog.text.splitlines())
