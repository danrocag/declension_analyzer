import os

import pytest
import requests
from helpers import ToyNoun, swap_form_question

from declension_analyzer import parse

# The tests never read the Wiktionary table this machine may have. Set here, not in a fixture, because
# test modules build their default_lexicon() when they are imported.
os.environ["DECLENSION_ANALYZER_WIKTIONARY"] = ""


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Tests never touch the network: any HTTP request through requests fails."""

    def refuse(*args, **kwargs):
        raise RuntimeError("tests must not touch the network; mock the HTTP call")

    monkeypatch.setattr(requests.sessions.Session, "request", refuse)


@pytest.fixture
def toy_noun_rule(monkeypatch):
    """Nouns get the toy Rule ToyNoun, so that they can be Blanks while the noun Rules are missing."""
    swap_form_question(monkeypatch, parse.SUBSTANTIV, ToyNoun)
