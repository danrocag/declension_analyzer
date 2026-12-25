"""The Lexicon: its sources asked in order, the Premises it builds, its closed facts, and the doc's lists."""
import tomllib

import pytest
from helpers import DictSource, make_doc

from declension_analyzer.derivation import Source
from declension_analyzer.lexicon import CLOSED, Lexicon, default_lexicon
from declension_analyzer.lexicon.doc_lists import DATA, DocListsSource, key
from declension_analyzer.lexicon.spacy_source import SpacySource


def phrase(prep, art, noun="Kind", morph="Case=Dat|Gender=Neut|Number=Sing"):
    """prep + art + noun, with the given lemmas."""
    return make_doc([
        # word   lemma   pos     dep     head  morph
        (prep,   prep,   "ADP",  "ROOT", 0,    ""),
        (art,    art,    "DET",  "nk",   2,    morph),
        (noun,   noun,   "NOUN", "nk",   0,    morph),
    ])


MIT_DEM_PRAESIDENTEN = make_doc([
    # word           lemma        pos     dep     head  morph
    ("mit",          "mit",       "ADP",  "ROOT", 0,    ""),
    ("dem",          "der",       "DET",  "nk",   2,    "Case=Dat|Gender=Masc|Number=Sing"),
    ("Präsidenten",  "Präsident", "NOUN", "nk",   0,    "Case=Dat|Gender=Masc|Number=Sing"),
])


def name(premise):
    return premise and (premise.name, premise.value, premise.source, premise.token)


# --- Stacking ----------------------------------------------------------------------------------


def test_the_sources_are_asked_in_order():
    noun = phrase("mit", "der")[2]
    femininum = DictSource({"genus": {"kind": "Femininum"}})

    assert name(Lexicon(femininum, SpacySource()).genus(noun)) == (
        "genus(Kind) [stub]", "Femininum", Source.LEXICON, 2,
    )  # fmt: skip
    assert name(Lexicon(SpacySource(), femininum).genus(noun)) == (
        "genus(Kind) [spaCy]", "Neutrum", Source.LEXICON, 2,
    )  # fmt: skip


def test_an_open_fact_that_no_source_knows_is_none():
    noun = phrase("mit", "der")[2]

    assert default_lexicon().plural(noun) is None
    assert Lexicon().genus(noun) is None


def test_the_closed_facts():
    assert CLOSED == {
        "weak_masculine": "↑329–332",
        "mixed_noun": "↑337–340",
        "invariable_adjective": "↑466–468",
        "fixed_phrase_dativ_e": "↑317",
        "schwankung_after": "↑1526",
        "steigerung_umlaut": "↑498",
        "steigerung_unregelmaessig": "↑501",
    }


def test_a_closed_fact_that_no_source_knows_is_false_with_the_lists_citation():
    mit, dem, praesident = MIT_DEM_PRAESIDENTEN

    lexicon = default_lexicon()
    assert [name(premise) for premise in (
        lexicon.weak_masculine(praesident),
        lexicon.mixed_noun(praesident),
        lexicon.invariable_adjective(dem),
        lexicon.fixed_phrase_dativ_e(mit, praesident),
        lexicon.schwankung_after(dem, "Plural"),
    )] == [
        ("weak_masculine(Präsident) [not in the doc lists, ↑329–332]", False, Source.LEXICON, 2),
        ("mixed_noun(Präsident) [not in the doc lists, ↑337–340]", False, Source.LEXICON, 2),
        ("invariable_adjective(der) [not in the doc lists, ↑466–468]", False, Source.LEXICON, 1),
        ("fixed_phrase_dativ_e(mit Präsident) [not in the doc lists, ↑317]", False, Source.LEXICON, 2),
        ("schwankung_after(der Plural) [not in the doc lists, ↑1526]", False, Source.LEXICON, 1),
    ]  # fmt: skip


def test_a_closed_fact_answered_by_a_source_after_the_doc_lists():
    noun = MIT_DEM_PRAESIDENTEN[2]
    lexicon = Lexicon(DocListsSource(), DictSource({"weak_masculine": {"präsident": True}}), SpacySource())

    assert name(lexicon.weak_masculine(noun)) == ("weak_masculine(Präsident) [stub]", True, Source.LEXICON, 2)


# --- Keys and Premises for facts about more than one thing ------------------------------------


def test_the_key_of_a_two_token_fact_and_its_premise_rests_on_the_last_token():
    zu, hause = make_doc([
        # word     lemma   pos     dep     head  morph
        ("zu",     "zu",   "ADP",  "ROOT", 0,    ""),
        ("Hause",  "Haus", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
    ])
    lexicon = Lexicon(DictSource({"fixed_phrase_dativ_e": {"zu haus": True}}))

    assert key(zu, hause) == "zu haus"
    assert name(lexicon.fixed_phrase_dativ_e(zu, hause)) == (
        "fixed_phrase_dativ_e(zu Haus) [stub]", True, Source.LEXICON, 1,
    )  # fmt: skip


def test_the_key_of_a_token_and_a_value_and_its_premise_rests_on_the_token():
    manche = make_doc([
        # word     lemma      pos     dep     head  morph
        ("manche", "mancher", "DET",  "nk",   2,    "Case=Nom|Number=Plur"),
        ("kluge",  "klug",    "ADJ",  "nk",   2,    "Case=Nom|Degree=Pos|Number=Plur"),
        ("Leute",  "Leute",   "NOUN", "ROOT", 2,    "Case=Nom|Number=Plur"),
    ])[0]
    lexicon = Lexicon(DictSource({"schwankung_after": {"mancher Plural": True}}))

    assert key(manche, "Plural") == "mancher Plural"
    assert name(lexicon.schwankung_after(manche, "Plural")) == (
        "schwankung_after(mancher Plural) [stub]", True, Source.LEXICON, 0,
    )  # fmt: skip


def test_the_doc_lists_answer_a_new_fact_from_its_table_alone():
    noun = MIT_DEM_PRAESIDENTEN[2]
    source = DocListsSource({"weak_masculine": {"präsident": {"value": True, "duden": "↑329"}}})

    assert source.answer("weak_masculine", noun) == (True, "doc lists, ↑329")
    assert source.answer("mixed_noun", noun) is None  # no such table


# --- The spaCy source --------------------------------------------------------------------------


def test_the_spacy_source_reads_the_genus_on_the_noun_as_a_lexicon_fact():
    premise = Lexicon(SpacySource()).genus(phrase("mit", "der")[2])

    assert name(premise) == ("genus(Kind) [spaCy]", "Neutrum", Source.LEXICON, 2)


def test_the_spacy_source_answers_the_genus_only():
    mit, der, kind = phrase("mit", "der")

    assert SpacySource().answer("plural", kind) is None
    assert SpacySource().answer("preposition_case", mit) is None


# --- The doc lists -----------------------------------------------------------------------------

DOC_LISTS = Lexicon(DocListsSource())


@pytest.mark.parametrize("lemma, typ", [
    ("der", "der"),
    *[(lemma, "dieser") for lemma in ["dieser", "jener", "jeder", "welcher", "mancher", "solcher"]],
    *[(lemma, "ein") for lemma in ["ein", "kein", "mein", "dein", "sein", "ihr"]],
])  # fmt: skip
def test_doc_lists_artikelwort_type(lemma, typ):
    premise = DOC_LISTS.artikelwort_type(phrase("mit", lemma)[1])

    assert premise.value == typ
    assert premise.name.startswith(f"artikelwort_type({lemma}) [doc lists, ↑")


@pytest.mark.parametrize("lemma", ["unser", "euer", "alle"])
def test_doc_lists_artikelwort_type_out_of_scope(lemma):
    assert DOC_LISTS.artikelwort_type(phrase("mit", lemma)[1]) is None


@pytest.mark.parametrize("lemma, kasus", [
    ("mit", "Dativ"), ("gegenüber", "Dativ"), ("für", "Akkusativ"), ("um", "Akkusativ"),
    ("wegen", "Genitiv"), ("außerhalb", "Genitiv"), ("in", "wechsel"), ("zwischen", "wechsel"),
])  # fmt: skip
def test_doc_lists_preposition_case(lemma, kasus):
    premise = DOC_LISTS.preposition_case(phrase(lemma, "der")[0])

    assert (premise.name, premise.value) == (f"preposition_case({lemma}) [doc lists, ↑895ff]", kasus)


def test_doc_lists_preposition_case_at_the_start_of_a_sentence():
    assert DOC_LISTS.preposition_case(phrase("Wegen", "der")[0]).value == "Genitiv"


def test_doc_lists_know_nothing_of_an_unlisted_preposition():
    assert DOC_LISTS.preposition_case(phrase("laut", "der")[0]) is None


def test_every_entry_of_the_doc_lists_carries_its_duden_citation():
    with DATA.open("rb") as f:
        tables = tomllib.load(f)

    entries = [(table, lemma, entry) for table, rows in tables.items() for lemma, entry in rows.items()]
    assert len(entries) == 13 + 29 + 1 + 33 + 28 + 10  # the last two: Umlaut, irregular Steigerung
    assert [(table, lemma) for table, lemma, entry in entries if not entry["duden"].startswith("↑")] == []
