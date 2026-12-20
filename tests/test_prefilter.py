"""The sentence pre-filter: each condition, rejecting and accepting, on hand-built parses."""
import pytest
from helpers import make_doc

from declension_analyzer import parse, prefilter

FIN = "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"


def sentence(*words, verb_form=FIN):
    """A sentence of the given words. bellt is a finite verb, digits are numbers, \\n is a line break."""
    rows = []
    for w in words:
        if w == "bellt":
            rows.append((w, "bellen", "VERB", "mo", 0, verb_form))
        elif w.isdigit():
            rows.append((w, w, "NUM", "nk", 0, ""))
        elif w == "\n":
            rows.append((w, w, "SPACE", "", 0, ""))
        elif w in "()[]„“”»«\".!?,":
            rows.append((w, "--", "PUNCT", "punct", 0, ""))
        else:
            rows.append((w, w, "NOUN", "sb", 0, ""))
    # Every word hangs under the first, so make the first word the root.
    rows[0] = rows[0][:3] + ("ROOT", 0) + rows[0][5:]
    return make_doc(rows)[:]


def rejection(*words, **kwargs):
    return prefilter.rejection(sentence(*words, **kwargs))


def test_a_plain_sentence_passes():
    assert rejection("Der", "Hund", "bellt", "laut", ".") is None


def test_too_short():
    assert rejection("Hund", "bellt", ".") == "too short"
    assert rejection("Der", "Hund", "bellt", ".") is None


def test_too_long():
    assert rejection(*["Hund"] * 39, "bellt", ".") == "too long"
    assert rejection(*["Hund"] * 38, "bellt", ".") is None


@pytest.mark.parametrize("end", [".", "!", "?"])
def test_final_punctuation(end):
    assert rejection("Der", "Hund", "bellt", "laut", end) is None


def test_no_final_punctuation():
    assert rejection("Der", "Hund", "bellt", "laut") == "no final punctuation"
    assert rejection("Der", "Hund", "bellt", "laut", ",") == "no final punctuation"


def test_no_finite_verb():
    assert rejection("Der", "Hund", "bellt", "laut", ".", verb_form="VerbForm=Inf") == "no finite verb"


def test_line_break():
    assert rejection("Der", "Hund", "\n", "bellt", "laut", ".") == "line break"


def test_a_paragraph_break_at_the_end_is_not_a_line_break():
    sent = parse.without_outer_space(sentence("\n", "Der", "Hund", "bellt", "laut", ".", "\n"))

    assert sent.text == "Der Hund bellt laut ."
    assert prefilter.rejection(sent) is None


@pytest.mark.parametrize("words", [
    ("Der", "Hund", "(", "Pudel", ")", "bellt", "."),
    ("Der", "Hund", "[", "Pudel", "]", "bellt", "."),
    ("Der", "„", "Hund", "“", "bellt", "laut", "."),
    ("Der", "“", "Hund", "”", "bellt", "laut", "."),
    ("Der", "»", "Hund", "«", "bellt", "laut", "."),
    ("Der", "«", "Hund", "»", "bellt", "laut", "."),
    ("Der", '"', "Hund", '"', "bellt", "laut", "."),
    ("Der", "(", "„", "Hund", "“", ")", "bellt", "."),
])  # fmt: skip
def test_balanced_brackets_and_quotes(words):
    assert rejection(*words) is None


@pytest.mark.parametrize("words", [
    ("Der", "Hund", "(", "Pudel", "bellt", "."),
    ("Der", "Hund", "Pudel", ")", "bellt", "."),
    ("Der", "Hund", "(", "Pudel", "]", "bellt", "."),
    ("Der", "„", "Hund", "bellt", "laut", "."),
    ("Der", "Hund", "”", "bellt", "laut", "."),
    ("Der", "(", "„", "Hund", ")", "“", "bellt", "."),
])  # fmt: skip
def test_unbalanced_brackets_or_quotes(words):
    assert rejection(*words) == "unbalanced brackets or quotes"


def test_more_than_one_bracket_pair():
    words = ("Der", "Hund", "(", "Pudel", ")", "bellt", "(", "laut", ")", ".")

    assert rejection(*words) == "more than one bracket pair"


def test_too_much_foreign_material_numbers_or_symbols():
    # 2 of 9 tokens are numbers: 22 % is too much; 1 of 9 (11 %) is not.
    assert rejection("Der", "Hund", "bellt", "1990", "und", "1991", "sehr", "laut", ".") == (
        "too much foreign material, numbers or symbols"
    )
    assert rejection("Der", "Hund", "bellt", "1990", "und", "auch", "sehr", "laut", ".") is None
