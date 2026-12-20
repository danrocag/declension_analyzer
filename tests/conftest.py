import pytest
import requests


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Tests never touch the network: any HTTP request through requests fails."""

    def refuse(*args, **kwargs):
        raise RuntimeError("tests must not touch the network; mock the HTTP call")

    monkeypatch.setattr(requests.sessions.Session, "request", refuse)
