import pytest

from declension_analyzer.cli import main


@pytest.mark.model
def test_sentence_prints_one_line_per_token(capsys):
    status = main(["sentence", "Ich gebe dem kleinen Kind ein rotes Buch."])

    assert status == 0
    lines = capsys.readouterr().out.splitlines()
    # index, text, lemma, POS, dep, head, morph
    tokens = {fields[1]: fields for fields in (line.split() for line in lines)}
    assert list(tokens) == ["Ich", "gebe", "dem", "kleinen", "Kind", "ein", "rotes", "Buch", "."]
    assert tokens["dem"][:6] == ["2", "dem", "der", "DET", "nk", "Kind(4)"]
    assert tokens["kleinen"][4:6] == ["nk", "Kind(4)"]
    assert tokens["Kind"][4:6] == ["da", "gebe(1)"]
    assert tokens["Kind"][6] == "Case=Dat|Gender=Neut|Number=Sing"


def test_wikipedia_is_not_implemented_yet(capsys):
    status = main(["wikipedia", "Berlin"])

    assert status == 1
    assert "not implemented yet" in capsys.readouterr().err
