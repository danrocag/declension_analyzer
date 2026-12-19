"""The Lexicon: its sources, and the doc's lists."""
import tomllib

import pytest
from helpers import make_doc

from declension_analyzer.derivation import Premise, Source
from declension_analyzer.lexicon import Lexicon, StackedLexicon
from declension_analyzer.lexicon.doc_lists import DATA, DocListsLexicon
from declension_analyzer.lexicon.spacy_lexicon import SpacyLexicon


def phrase(prep, art, noun="Kind", morph="Case=Dat|Gender=Neut|Number=Sing"):
    """prep + art + noun, with the given lemmas."""
    return make_doc([
        # word   lemma   pos     dep     head  morph
        (prep,   prep,   "ADP",  "ROOT", 0,    ""),
        (art,    art,    "DET",  "nk",   2,    morph),
        (noun,   noun,   "NOUN", "nk",   0,    morph),
    ])


class Stub(Lexicon):
    """A source that knows one Genus."""

    def genus(self, noun):
        return Premise("genus(Kind) [stub]", "Femininum", Source.LEXICON, noun.i)


def test_stacked_lexicon_asks_its_sources_in_order():
    noun = phrase("mit", "der")[2]

    assert StackedLexicon(Stub(), SpacyLexicon()).genus(noun).value == "Femininum"
    assert StackedLexicon(SpacyLexicon(), Stub()).genus(noun).value == "Neutrum"


def test_stacked_lexicon_gives_none_when_no_source_knows():
    noun = phrase("mit", "der")[2]

    assert StackedLexicon(DocListsLexicon(), SpacyLexicon()).plural(noun) is None


def test_spacy_lexicon_reads_the_genus_on_the_noun_as_a_lexicon_fact():
    premise = SpacyLexicon().genus(phrase("mit", "der")[2])

    assert (premise.name, premise.value, premise.source, premise.token) == (
        "genus(Kind) [spaCy]", "Neutrum", Source.LEXICON, 2,
    )


@pytest.mark.parametrize("lemma, typ", [
    ("der", "der"),
    *[(lemma, "dieser") for lemma in ["dieser", "jener", "jeder", "welcher", "mancher", "solcher"]],
    *[(lemma, "ein") for lemma in ["ein", "kein", "mein", "dein", "sein", "ihr"]],
])  # fmt: skip
def test_doc_lists_artikelwort_type(lemma, typ):
    premise = DocListsLexicon().artikelwort_type(phrase("mit", lemma)[1])

    assert premise.value == typ
    assert premise.name.startswith(f"artikelwort_type({lemma}) [doc lists, ↑")


@pytest.mark.parametrize("lemma", ["unser", "euer", "alle"])
def test_doc_lists_artikelwort_type_out_of_scope(lemma):
    assert DocListsLexicon().artikelwort_type(phrase("mit", lemma)[1]) is None


@pytest.mark.parametrize("lemma, kasus", [
    ("mit", "Dativ"), ("gegenüber", "Dativ"), ("für", "Akkusativ"), ("um", "Akkusativ"),
    ("wegen", "Genitiv"), ("außerhalb", "Genitiv"), ("in", "wechsel"), ("zwischen", "wechsel"),
])  # fmt: skip
def test_doc_lists_preposition_case(lemma, kasus):
    assert DocListsLexicon().preposition_case(phrase(lemma, "der")[0]).value == kasus


def test_doc_lists_preposition_case_at_the_start_of_a_sentence():
    assert DocListsLexicon().preposition_case(phrase("Wegen", "der")[0]).value == "Genitiv"


def test_doc_lists_know_nothing_of_an_unlisted_preposition():
    assert DocListsLexicon().preposition_case(phrase("laut", "der")[0]) is None


def test_every_entry_of_the_doc_lists_carries_its_duden_citation():
    with DATA.open("rb") as f:
        tables = tomllib.load(f)

    entries = [(table, lemma, entry) for table, rows in tables.items() for lemma, entry in rows.items()]
    assert len(entries) == 13 + 29
    assert [(table, lemma) for table, lemma, entry in entries if not entry["duden"].startswith("↑")] == []
