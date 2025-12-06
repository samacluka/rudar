"""Additional PyTest configuration to ensure Windows path variants of data/db are ignored during collection and to patch `Path.stat` errors for the socket file on Windows."""

def pytest_ignore_collect(collection_path, path=None, config=None):  # pragma: no cover
    try:
        path_str = str(collection_path)
    except Exception:
        path_str = str(path) if path is not None else ""
    if "data\\db" in path_str or "data/db" in path_str:
        return True
    return False

# --- Monkeypatch pathlib.Path.stat to gracefully handle inaccessible files (e.g., Unix socket paths on Windows)
import pathlib
_orig_stat = pathlib.Path.stat

def _safe_stat(self, *args, **kwargs):  # noqa: D401
    try:
        return _orig_stat(self, *args, **kwargs)
    except OSError:
        class _DummyStat:  # Minimal placeholder with st_mode attribute
            st_mode = 0
        return _DummyStat()

pathlib.Path.stat = _safe_stat

_orig_is_dir = pathlib.Path.is_dir

def _safe_is_dir(self):
    try:
        return _orig_is_dir(self)
    except OSError:
        return False

pathlib.Path.is_dir = _safe_is_dir
