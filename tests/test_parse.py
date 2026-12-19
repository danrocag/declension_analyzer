"""The query module's queries and helpers that later Rules rely on, on a hand-built parse."""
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


def test_an_observed_form_at_the_start_of_a_sentence_matches_in_lower_case():
    doc = make_doc([
        # word     lemma    pos     dep     head  morph
        ("Die",    "der",   "DET",  "nk",   1,    "Case=Nom|Gender=Fem|Number=Sing"),
        ("Katze",  "Katze", "NOUN", "sb",   2,    "Case=Nom|Gender=Fem|Number=Sing"),
        ("sieht",  "sehen", "VERB", "ROOT", 2,    ""),
        ("Die",    "der",   "DET",  "nk",   4,    "Case=Acc|Gender=Fem|Number=Sing"),
        ("Maus",   "Maus",  "NOUN", "oa",   2,    "Case=Acc|Gender=Fem|Number=Sing"),
    ])

    assert parse.matches(doc[0], {"die": "standard"})
    assert not parse.matches(doc[3], {"die": "standard"})  # not at the start
    assert parse.matches(doc[1], {"Katze": "standard"})


def test_a_word_after_an_opening_quote_or_bracket_starts_the_sentence():
    doc = make_doc([
        # word     lemma    pos      dep      head  morph
        ("„",      "„",     "PUNCT", "punct", 3,    ""),
        ("Der",    "der",   "DET",   "nk",    2,    "Case=Nom|Gender=Masc|Number=Sing"),
        ("Hund",   "Hund",  "NOUN",  "sb",    3,    "Case=Nom|Gender=Masc|Number=Sing"),
        ("schläft", "schlafen", "VERB", "ROOT", 3,  ""),
    ])

    assert parse.matches(doc[1], {"der": "standard"})


def test_a_quoted_sentence_after_a_colon_starts_with_a_capital():
    doc = make_doc([
        # word      lemma      pos      dep      head  morph
        ("Er",      "er",      "PRON",  "sb",    1,    ""),
        ("sagte",   "sagen",   "VERB",  "ROOT",  1,    ""),
        (":",       ":",       "PUNCT", "punct", 1,    ""),
        ("„",       "„",       "PUNCT", "punct", 6,    ""),
        ("Der",     "der",     "DET",   "nk",    5,    "Case=Nom|Gender=Masc|Number=Sing"),
        ("Hund",    "Hund",    "NOUN",  "sb",    6,    "Case=Nom|Gender=Masc|Number=Sing"),
        ("schläft", "schlafen", "VERB", "oc",    1,    ""),
    ])

    assert parse.matches(doc[4], {"der": "standard"})

