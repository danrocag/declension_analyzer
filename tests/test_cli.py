import json

import pytest

from declension_analyzer.cli import main


def run_sentence(capsys, text):
    status = main(["sentence", text])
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
    assert found["kasus/funktion"] == {"funktion": "Dativobjekt"}
    assert found["numerus/aus-parse"] == {"wort": "Kind"}
    assert found["genus/lexikon"] == {"lemma": "Kind"}


@pytest.mark.model
def test_sentence_leaves_words_without_a_rule_undetermined(capsys):
    words = run_sentence(capsys, "Ich gebe dem kleinen Kind ein rotes Buch.")

    others = {observed: w for observed, w in words.items() if observed != "dem"}
    assert list(others) == ["Ich", "kleinen", "Kind", "ein", "rotes", "Buch"]
    assert {w["derivation"]["undetermined"]["kind"] for w in others.values()} == {"rule"}
    assert {w["regenerated"] for w in others.values()} == {False}


@pytest.mark.model
def test_sentence_shows_a_form_that_is_not_regenerated(capsys):
    words = run_sentence(capsys, "Die Katze sieht der Hund.")

    # The parser makes Hund the Akkusativobjekt, so the Rules regenerate den.
    assert words["der"]["forms"] == {"den": "standard"}
    assert words["der"]["regenerated"] is False


def test_wikipedia_is_not_implemented_yet(capsys):
    status = main(["wikipedia", "Berlin"])

    assert status == 1
    assert "not implemented yet" in capsys.readouterr().err
