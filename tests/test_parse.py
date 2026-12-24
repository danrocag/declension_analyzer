"""The query module's queries and helpers that later Rules rely on, on a hand-built parse."""
import pytest
from helpers import make_doc

from declension_analyzer import parse
from declension_analyzer.derivation import Source, WordRef

GEBE = make_doc([
    # word      lemma    pos      dep      head  morph
    ("Ich",     "ich",   "PRON",  "sb",    1,    "Case=Nom|Number=Sing|Person=1|PronType=Prs"),
    ("gebe",    "geben", "VERB",  "ROOT",  1,    "Mood=Ind|Number=Sing|Person=1|Tense=Pres|VerbForm=Fin"),
    ("dem",     "der",   "DET",   "nk",    4,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("kleinen", "klein", "ADJ",   "nk",    4,    "Case=Dat|Degree=Pos|Gender=Neut|Number=Sing"),
    ("Kind",    "Kind",  "NOUN",  "da",    1,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("ein",     "ein",   "DET",   "nk",    7,    "Case=Acc|Gender=Neut|Number=Sing"),
    ("rotes",   "rot",   "ADJ",   "nk",    7,    "Case=Acc|Degree=Pos|Gender=Neut|Number=Sing"),
    ("Buch",    "Buch",  "NOUN",  "oa",    1,    "Case=Acc|Gender=Neut|Number=Sing"),
    (".",       "--",    "PUNCT", "punct", 1,    ""),
])
ICH, GEBE_, DEM, KLEINEN, KIND, EIN, ROTES, BUCH, PUNKT = GEBE


def test_role():
    assert [parse.role(t) for t in GEBE] == [
        "Pronomen", None, "Artikelwort", "Adjektiv", "Substantiv", "Artikelwort", "Adjektiv", "Substantiv", None,
    ]


def test_phrase_words_are_the_noun_then_its_declined_words_left_to_right():
    assert parse.phrase_words(KIND) == [KIND, DEM, KLEINEN]


def test_head_noun_of_a_declined_word_and_of_the_noun_itself():
    assert parse.head_noun(KLEINEN).value == WordRef(4)
    assert parse.head_noun(KIND).value == WordRef(4)
    assert parse.head_noun(GEBE_) is None


def test_artikelwort_before_an_adjective():
    premise = parse.artikelwort_before(ROTES)

    assert premise.value == WordRef(5)
    assert premise.source is Source.PARSE_RELATION


def test_artikelwort_before_is_none_without_an_artikelwort():
    doc = make_doc([
        # word      lemma     pos     dep     head  morph
        ("kaltes",  "kalt",   "ADJ",  "nk",   1,    "Case=Nom|Degree=Pos|Gender=Neut|Number=Sing"),
        ("Wasser",  "Wasser", "NOUN", "ROOT", 1,    "Case=Nom|Gender=Neut|Number=Sing"),
    ])

    assert parse.artikelwort_before(doc[0]).value is None


def test_declined_word_before_the_noun_is_the_last_one():
    assert parse.declined_word_before(KIND).value == WordRef(3)


def test_clause_of_is_the_nearest_verb_above():
    assert parse.clause_of(DEM).value == WordRef(1)
    assert parse.clause_of(GEBE_) is None


def test_funktion_names_the_label_and_skips_labels_without_a_kasus():
    assert parse.funktion(KIND).value == "Dativobjekt"
    assert parse.funktion(BUCH).value == "Akkusativobjekt"
    assert parse.funktion(DEM) is None


def test_given_facts_and_the_observed_form():
    assert (parse.lemma(KLEINEN).value, parse.lemma(KLEINEN).source) == ("klein", Source.GIVEN)
    assert (parse.degree(KLEINEN).value, parse.degree(KLEINEN).source) == ("Positiv", Source.GIVEN)
    assert (parse.observed_form(KLEINEN).value, parse.observed_form(KLEINEN).source) == ("kleinen", Source.OBSERVED_FORM)


def test_the_parsers_reading_uses_german_value_names():
    assert [parse.kasus(KIND).value, parse.numerus(KIND).value, parse.genus(KIND).value] == ["Dativ", "Singular", "Neutrum"]
    assert parse.kasus(KIND).name == "morph.Case(Kind)"
    assert parse.kasus(PUNKT) is None


def test_an_observed_form_matches_whatever_its_capital_comes_from():
    doc = make_doc([
        # word           lemma         pos     dep     head  morph
        ("Die",          "der",        "DET",  "nk",   2,    "Case=Nom|Number=Plur"),
        ("Vereinigten",  "vereinigt",  "ADJ",  "nk",   2,    "Case=Nom|Degree=Pos|Number=Plur"),
        ("Staaten",      "Staat",      "NOUN", "sb",   3,    "Case=Nom|Gender=Masc|Number=Plur"),
        ("grenzen",      "grenzen",    "VERB", "ROOT", 3,    ""),
    ])

    assert parse.matches(doc[0], {"die": "standard"})
    assert parse.matches(doc[1], {"vereinigten": "standard"})
    assert parse.matches(doc[2], {"Staaten": "standard"})
    assert not parse.matches(doc[1], {"vereinigte": "standard"})
    assert not parse.matches(doc[3], {"Grenzen": "standard"})  # a capital is never taken away


def test_as_written_only_adds_a_capital():
    doc = make_doc([
        ("Alte", "alt", "ADJ", "nk", 1, ""),
        ("haus", "haus", "NOUN", "ROOT", 1, ""),
    ])

    assert parse.as_written(doc[0], "alter") == "Alter"
    assert parse.as_written(doc[1], "alter") == "alter"
    assert parse.as_written(doc[1], "Kieler") == "Kieler"


# --- Lemmas that spaCy gives with an ending ----------------------------------------------------


def adjective(text, lemma, noun="Tag"):
    """An attributive adjective before its noun."""
    return make_doc([(text, lemma, "ADJ", "nk", 1, "Degree=Pos"), (noun, noun, "NOUN", "ROOT", 1, "")])[0]


@pytest.mark.parametrize("text, spacy_lemma, stem, lemma", [
    ("ersten", "erster", "erst", "erste"),
    ("erster", "erster", "erst", "erste"),  # the text can be the lemma itself
    ("Zweiten", "zweiter", "zweit", "zweite"),  # a capital in the text only
    ("anderem", "anderer", "ander", "andere"),
    ("besonderes", "besonderer", "besonder", "besondere"),
    ("rigide", "rigider", "rigid", "rigide"),
])  # fmt: skip
def test_a_lemma_with_an_ending_gives_the_stem_and_the_form_in_e(text, spacy_lemma, stem, lemma):
    adj = adjective(text, spacy_lemma)

    assert (parse.stem(adj).value, parse.stem(adj).source) == (stem, Source.GIVEN)
    assert (parse.lemma(adj).value, parse.lemma(adj).source) == (lemma, Source.GIVEN)


@pytest.mark.parametrize("text, lemma", [
    ("sicheres", "sicher"), ("schwerer", "schwer"), ("teuren", "teuer"), ("teueren", "teuer"), ("saure", "sauer"),
    ("bitterer", "bitter"),
    ("andern", "anderer"),  # a shortened ending: not covered
    ("kleinen", "klein"),
    ("Wiener", "Wiener"), ("Kleiner", "Kleiner"),  # with a capital the two look the same
    ("achtziger", "achtziger"), ("1980er", "1980er"),  # decades never inflect
])  # fmt: skip
def test_any_other_lemma_is_kept(text, lemma):
    adj = adjective(text, lemma)

    assert parse.stem(adj) is None
    assert parse.lemma(adj).value == lemma


def test_only_an_adjective_has_its_lemma_corrected():
    dieser = make_doc([("diese", "dieser", "DET", "nk", 1, ""), ("Frau", "Frau", "NOUN", "ROOT", 1, "")])[0]

    assert parse.stem(dieser) is None
    assert parse.lemma(dieser).value == "dieser"


# --- Numbers written in digits -----------------------------------------------------------------


@pytest.mark.parametrize("text", ["19.", "9./10.", "2–5", "1.193.400"])
def test_a_number_in_digits_shows_no_ending_so_it_has_no_role(text):
    number = adjective(text, text)

    assert parse.role(number) is None
    assert parse.phrase_words(number.head) == [number.head]


def test_an_adjective_with_digits_and_letters_keeps_its_role():
    assert parse.role(adjective("30-jährigen", "30-jährig")) == "Adjektiv"
