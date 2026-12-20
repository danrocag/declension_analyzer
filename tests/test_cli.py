import json

import pytest
import requests

from declension_analyzer import wikipedia
from declension_analyzer.cli import main


def run_sentence(capsys, text):
    """The --debug output for one sentence, by observed word."""
    status = main(["sentence", text, "--debug"])
    assert status == 0
    sentence = json.loads(capsys.readouterr().out)
    assert sentence["text"] == text
    return {w["observed"]: w for w in sentence["words"]}


def subrules(derivation):
    """Every Decision of the Derivation as (Subrule id, params), depth first."""
    yield derivation["subrule"], derivation["params"]
    for child in derivation["children"]:
        yield from subrules(child)


@pytest.mark.model
def test_sentence_regenerates_the_definite_article(capsys):
    words = run_sentence(capsys, "Ich gebe dem kleinen Kind ein rotes Buch.")

    dem = words["dem"]
    assert dem["forms"] == {"dem": "standard"}
    assert dem["regenerated"] is True
    found = dict(subrules(dem["derivation"]))
    assert found["kasus/funktion"] == {"funktion": "Dativobjekt", "nomen": "Kind"}
    assert found["numerus/aus-parse"] == {"wort": "Kind"}
    assert found["genus/lexikon"] == {"lemma": "Kind"}


@pytest.mark.model
def test_sentence_leaves_words_without_a_rule_undetermined(capsys):
    words = run_sentence(capsys, "Ich gebe dem kleinen Kind ein rotes Buch.")

    others = {observed: w for observed, w in words.items() if observed not in ("dem", "kleinen", "ein", "rotes")}
    assert list(others) == ["Ich", "Kind", "Buch"]
    assert {w["derivation"]["undetermined"]["kind"] for w in others.values()} == {"rule"}
    assert {w["regenerated"] for w in others.values()} == {False}


@pytest.mark.model
def test_sentence_shows_a_form_that_is_not_regenerated(capsys):
    words = run_sentence(capsys, "Die Katze sieht der Hund.")

    # The parser makes Hund the Akkusativobjekt, so the Rules regenerate den.
    assert words["der"]["forms"] == {"den": "standard"}
    assert words["der"]["regenerated"] is False
    # The clause rule: the mismatch counts against the other phrases of the clause.
    for observed in ("Die", "Katze", "Hund"):
        assert "a word in its clause did not regenerate: der" in words[observed]["blank"]["reasons"]


@pytest.mark.model
def test_sentence_prints_the_sentence_as_text_and_blanks(capsys):
    text = "Ich gebe dem kleinen Kind ein rotes Buch."
    assert main(["sentence", text]) == 0

    sentence = json.loads(capsys.readouterr().out)
    assert "".join(p if isinstance(p, str) else p["observed"] for p in sentence) == text
    blanks = [p for p in sentence if isinstance(p, dict)]
    assert [b["observed"] for b in blanks] == ["dem", "kleinen", "ein", "rotes"]
    fields = {"observed", "lemma", "role", "correct", "candidates", "explanation", "topics"}
    assert all(set(b) == fields for b in blanks)
    kleinen = blanks[1]
    assert (kleinen["lemma"], kleinen["role"], kleinen["correct"]) == ("klein", "Adjektiv", {"kleinen": "standard"})


@pytest.mark.model
def test_sentence_without_a_blank_prints_the_whole_sentence(capsys):
    assert main(["sentence", "Die Katze sieht der Hund."]) == 0

    assert json.loads(capsys.readouterr().out) == ["Die Katze sieht der Hund."]


@pytest.mark.model
def test_sentence_with_blanks_prints_that_exercise(capsys):
    status = main(["sentence", "Ich gebe dem kleinen Kind ein rotes Buch.", "--blanks", "2,3"])

    assert status == 0
    sentence = json.loads(capsys.readouterr().out)
    assert [p if isinstance(p, str) else p["observed"] for p in sentence] == [
        "Ich gebe ", "dem", " ", "kleinen", " Kind ein rotes Buch.",
    ]  # fmt: skip
    assert sentence[3]["correct"] == {"kleinen": "standard"}


@pytest.mark.model
def test_sentence_with_blanks_that_are_not_solvable_prints_the_whole_sentence(capsys):
    text = "Ich gebe dem kleinen Kind ein rotes Buch."
    assert main(["sentence", text, "--blanks", "2,4"]) == 0

    assert json.loads(capsys.readouterr().out) == [text]


@pytest.mark.model
def test_sentence_with_blanks_and_debug_judges_them_together(capsys):
    status = main(["sentence", "Ich gebe dem kleinen Kind ein rotes Buch.", "--blanks", "2,4", "--debug"])

    assert status == 0
    result = json.loads(capsys.readouterr().out)
    assert result["blanks"] == [2, 4]
    assert result["suitable"] is False  # Kind has no Rule yet
    dem, kind = result["words"]
    assert (dem["observed"], dem["blank"]["suitable"]) == ("dem", True)
    assert (kind["observed"], kind["blank"]["suitable"]) == ("Kind", False)
    assert kind["blank"]["reasons"]


@pytest.mark.model
def test_sentence_with_a_blank_that_is_not_declined_is_an_error(capsys):
    with pytest.raises(SystemExit) as exit:
        main(["sentence", "Ich gebe dem kleinen Kind ein rotes Buch.", "--blanks", "1"])

    assert exit.value.code == 2
    assert "not a declined word: 1 (gebe)" in capsys.readouterr().err


def test_blanks_must_be_token_indices(capsys):
    with pytest.raises(SystemExit):
        main(["sentence", "Ich gebe.", "--blanks", "zwei"])

    assert "expected token indices like 2,3" in capsys.readouterr().err


ARTICLE = "Der Hund ist ein Haustier. Er bellt.\n\nDie Katze sieht den Hund."


@pytest.mark.model
def test_wikipedia_prints_the_article_json(capsys, monkeypatch):
    monkeypatch.setattr(wikipedia, "fetch_extract", lambda title: ("Hund", ARTICLE))

    status = main(["wikipedia", "hund"])

    assert status == 0
    article = json.loads(capsys.readouterr().out)
    assert (article["title"], article["origin"]) == ("Hund", "Wikipedia")
    assert [[p for p in s if isinstance(p, str)] for s in article["sentences"]] == [
        [" Hund ist ", " Haustier."],
        [" Katze sieht ", " Hund."],
    ]
    assert article["rejected"] == {"too short": 1}


@pytest.mark.model
def test_wikipedia_with_debug_prints_every_word(capsys, monkeypatch):
    monkeypatch.setattr(wikipedia, "fetch_extract", lambda title: ("Hund", ARTICLE))

    assert main(["wikipedia", "hund", "--debug"]) == 0

    article = json.loads(capsys.readouterr().out)
    assert [s["text"] for s in article["sentences"]] == ["Der Hund ist ein Haustier.", "Die Katze sieht den Hund."]
    assert article["sentences"][0]["words"][0]["observed"] == "Der"
    assert article["rejected"] == {"too short": 1}


def test_wikipedia_without_such_an_article_is_an_error(capsys, monkeypatch):
    def missing(title):
        raise wikipedia.ArticleNotFound(title)

    monkeypatch.setattr(wikipedia, "fetch_extract", missing)

    assert main(["wikipedia", "Gibtsnicht"]) == 1
    assert "no German Wikipedia article titled 'Gibtsnicht'" in capsys.readouterr().err


def test_wikipedia_reports_a_failed_request(capsys, monkeypatch):
    def offline(title):
        raise requests.ConnectionError("offline")

    monkeypatch.setattr(wikipedia, "fetch_extract", offline)

    assert main(["wikipedia", "Hund"]) == 1
    assert "could not fetch the article: offline" in capsys.readouterr().err
