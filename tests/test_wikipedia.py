"""Fetching an article (with the HTTP call mocked) and analysing an article's text."""
import pytest
from helpers import make_doc

from declension_analyzer import wikipedia
from declension_analyzer.pipeline import FORMAT_VERSION, analyse_article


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


# Three sentences, hand-built: each has its own root, so spaCy splits them there. The second is too
# short; the third passes the pre-filter but has no Blank (pronouns have no Rule yet).
TEXT = make_doc([
    # word      lemma     pos      dep      head  morph
    ("Die",     "der",    "DET",   "nk",    1,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("Katze",   "Katze",  "NOUN",  "sb",    2,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("schläft", "schlafen", "VERB", "ROOT", 2,    "VerbForm=Fin"),
    (".",       "--",     "PUNCT", "punct", 2,    ""),
    ("Sie",     "sie",    "PRON",  "sb",    5,    "Case=Nom"),
    ("schläft", "schlafen", "VERB", "ROOT", 5,    "VerbForm=Fin"),
    (".",       "--",     "PUNCT", "punct", 5,    ""),
    ("Sie",     "sie",    "PRON",  "sb",    8,    "Case=Nom"),
    ("sieht",   "sehen",  "VERB",  "ROOT",  8,    "VerbForm=Fin"),
    ("ihn",     "er",     "PRON",  "oa",    8,    "Case=Acc"),
    (".",       "--",     "PUNCT", "punct", 8,    ""),
])  # fmt: skip


def test_analyse_article_lists_the_sentences_with_a_blank_and_counts_the_others():
    article = analyse_article("Katze", "(the hand-built text)", nlp=lambda text: TEXT)

    assert list(article) == ["format_version", "title", "origin", "sentences", "rejected"]
    assert article["format_version"] == FORMAT_VERSION == 1
    assert (article["title"], article["origin"]) == ("Katze", "Wikipedia")
    (sentence,) = article["sentences"]
    die, rest = sentence
    assert (die["observed"], die["correct"]) == ("Die", {"die": "standard"})
    assert rest == " Katze schläft ."
    assert article["rejected"] == {"too short": 1, "no Blank": 1}


def test_analyse_article_in_debug_lists_every_sentence_that_passes():
    article = analyse_article("Katze", "(the hand-built text)", nlp=lambda text: TEXT, debug=True)

    assert set(article) == {"title", "origin", "sentences", "rejected"}, "a debug dump has no format_version"
    assert [s["text"] for s in article["sentences"]] == ["Die Katze schläft .", "Sie sieht ihn ."]
    die = article["sentences"][0]["words"][0]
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

    def joined(sentence):
        return "".join(piece if isinstance(piece, str) else piece["observed"] for piece in sentence)

    assert [joined(s) for s in article["sentences"]] == [
        "Der Hund ist ein Haustier.",
        "Wegen des starken Windes blieben die Leute zu Hause.",
    ]
    des = next(p for p in article["sentences"][1] if isinstance(p, dict) and p["observed"] == "des")
    assert des["correct"] == {"des": "standard"}
    assert sum(article["rejected"].values()) >= 2  # the heading's pieces and "Er bellt."
    assert article["rejected"]["too short"] >= 2
