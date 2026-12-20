"""Fetching an article (with the HTTP call mocked) and analysing an article's text."""
import pytest
from helpers import make_doc

from declension_analyzer import wikipedia
from declension_analyzer.pipeline import analyse_article


class FakeApi:
    """Stands in for the HTTP call: records each request and answers with its payload."""

    def __init__(self):
        self.requests = []
        self.payload = None

    def get(self, url, params, headers, timeout):
        self.requests.append({"url": url, "params": params, "headers": headers})
        return self

    def raise_for_status(self):
        pass

    def json(self):
        return self.payload


@pytest.fixture
def api(monkeypatch):
    fake = FakeApi()
    monkeypatch.setattr(wikipedia.requests, "get", fake.get)
    return fake


def test_fetch_extract_asks_the_api_for_the_plain_text(api):
    api.payload = {"query": {"pages": [{"title": "Hund", "extract": "Der Hund ist ein Haustier."}]}}

    assert wikipedia.fetch_extract("hund") == ("Hund", "Der Hund ist ein Haustier.")
    (request,) = api.requests
    assert request["url"] == "https://de.wikipedia.org/w/api.php"
    asked = {"action": "query", "prop": "extracts", "explaintext": 1, "titles": "hund"}
    assert request["params"].items() >= asked.items()
    assert request["headers"] == {"User-Agent": "declension-analyzer/0.1"}


def test_fetch_extract_of_a_missing_article_raises(api):
    api.payload = {"query": {"pages": [{"title": "Gibtsnicht", "missing": True}]}}

    with pytest.raises(wikipedia.ArticleNotFound):
        wikipedia.fetch_extract("Gibtsnicht")


# Two sentences, hand-built: each has its own root, so spaCy splits them there.
TEXT = make_doc([
    # word      lemma     pos      dep      head  morph
    ("Die",     "der",    "DET",   "nk",    1,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("Katze",   "Katze",  "NOUN",  "sb",    2,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("schläft", "schlafen", "VERB", "ROOT", 2,    "VerbForm=Fin"),
    (".",       "--",     "PUNCT", "punct", 2,    ""),
    ("Sie",     "sie",    "PRON",  "sb",    5,    "Case=Nom"),
    ("schläft", "schlafen", "VERB", "ROOT", 5,    "VerbForm=Fin"),
    (".",       "--",     "PUNCT", "punct", 5,    ""),
])  # fmt: skip


def test_analyse_article_analyses_the_sentences_that_pass_and_counts_the_others():
    article = analyse_article("Katze", "(the hand-built text)", nlp=lambda text: TEXT)

    assert set(article) == {"title", "origin", "sentences", "rejected"}
    assert (article["title"], article["origin"]) == ("Katze", "Wikipedia")
    (sentence,) = article["sentences"]
    assert sentence["text"] == "Die Katze schläft ."
    die = sentence["words"][0]
    assert (die["token"], die["observed"], die["forms"]) == (0, "Die", {"die": "standard"})
    assert set(die) >= {"explanation", "derivation", "blank"}
    assert article["rejected"] == {"too short": 1}


@pytest.mark.model
def test_analyse_article_on_a_short_text():
    text = (
        "Der Hund ist ein Haustier.\n\n"
        "== Geschichte ==\n"
        "Wegen des starken Windes blieben die Leute zu Hause.\n"
        "Er bellt."
    )

    article = analyse_article("Hund", text)

    assert [s["text"] for s in article["sentences"]] == [
        "Der Hund ist ein Haustier.",
        "Wegen des starken Windes blieben die Leute zu Hause.",
    ]
    des = next(w for w in article["sentences"][1]["words"] if w["observed"] == "des")
    assert des["blank"]["suitable"] is True
    assert sum(article["rejected"].values()) >= 2  # the heading's pieces and "Er bellt."
    assert article["rejected"]["too short"] >= 2
