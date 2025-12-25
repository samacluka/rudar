import importlib


def test_get_rabbit_url_defaults(monkeypatch):
    url_util = importlib.import_module("app.utils.url_util")

    monkeypatch.setattr(url_util.Config, "RABBITMQ_HOST", "localhost", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_VHOST", "/", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_USERNAME", "guest", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_PASSWORD", "guest", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_PORT", 5672, raising=False)

    url = url_util.get_rabbit_url()

    assert url == "amqp://guest:guest@localhost:5672//"


def test_get_rabbit_url_encodes_and_uses_ssl(monkeypatch):
    url_util = importlib.import_module("app.utils.url_util")

    monkeypatch.setattr(url_util.Config, "RABBITMQ_HOST", "prod-host", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_VHOST", "special vhost", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_USERNAME", "user", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_PASSWORD", "pass", raising=False)
    monkeypatch.setattr(url_util.Config, "RABBITMQ_PORT", 5671, raising=False)

    url = url_util.get_rabbit_url(encodeVhost=True)

    assert url.startswith("amqps://user:pass@prod-host:5671/")
    assert "%20" in url  # encoded space


def test_get_spring_url(monkeypatch):
    url_util = importlib.import_module("app.utils.url_util")

    monkeypatch.setattr(url_util.Config, "SPRING_HOST", "api", raising=False)
    monkeypatch.setattr(url_util.Config, "SPRING_PORT", 8080, raising=False)

    assert url_util.get_spring_url() == "http://api:8080"

    monkeypatch.setattr(url_util.Config, "SPRING_PORT", 443, raising=False)
    assert url_util.get_spring_url() == "https://api:443"
