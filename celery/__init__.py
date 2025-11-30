import os
import sys
from types import SimpleNamespace


def _build_testing_celery() -> tuple[object, type, SimpleNamespace]:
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

    def _noop_task(*_args, **_kwargs):
        def decorator(func):
            return func

        return decorator

    celery_app_stub = DummyCelery()
    celery_app_stub.task = _noop_task

    current_task_stub = SimpleNamespace(batch_id=None)

    return celery_app_stub, DummyCelery, current_task_stub


if os.environ.get("CELERY_TESTING") == "true" or "pytest" in sys.modules:
    celery_app, Celery, current_task = _build_testing_celery()
else:
    from .celery_app import celery_app, Celery, current_task

__all__ = ["celery_app", "Celery", "current_task"]