import pytest

from degen import sources


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    monkeypatch.setattr(sources, "pump_detail", lambda mint: None)
