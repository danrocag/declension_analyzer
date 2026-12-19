"""The Artikelwortform Rule, on hand-built parses."""
import pytest
from helpers import make_doc

from declension_analyzer.derivation import Context
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.rules import Artikelwortform, Genus, Kasus, Numerus

LEXICON = default_lexicon()

MIT_DEM_KIND = make_doc([
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
])

# The definite article, from docs/german-declension.md (↑384).
DER = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   der         die        das      die
Akkusativ   den         die        das      die
Dativ       dem         der        dem      den
Genitiv     des         der        des      der
"""


def cells(table):
    """(Kasus, Spalte, form) for each cell of a table written as in the doc."""
    header, *rows = table.strip().splitlines()
    spalten = header.split()
    for row in rows:
        kasus, *forms = row.split()
        yield from ((kasus, spalte, form) for spalte, form in zip(spalten, forms))


def forced_cell(noun, kasus, spalte):
    """Force the phrase of noun into one cell: (Kasus, Genus) in the Singular, or (Kasus, Plural)."""
    if spalte == "Plural":
        return {Kasus(noun): kasus, Numerus(noun): "Plural"}
    return {Kasus(noun): kasus, Numerus(noun): "Singular", Genus(noun): spalte}


# ↑384
@pytest.mark.parametrize("kasus, spalte, form", list(cells(DER)))
def test_artikelwortform_der(kasus, spalte, form):
    ctx = Context(MIT_DEM_KIND, LEXICON, hidden=frozenset({1}), forced=forced_cell(2, kasus, spalte))

    d = ctx.derive(Artikelwortform(1))

    assert d.chosen == {form: "standard"}
    assert d.subrule.id == "artikelwortform/der"
    assert d.params == {"kasus": kasus, "spalte": spalte}


@pytest.mark.parametrize("word, lemma", [("ein", "ein"), ("dieses", "dieser"), ("unser", "unser")])
def test_artikelwortform_other_than_der_is_undetermined_until_it_has_a_subrule(word, lemma):
    doc = make_doc([
        # word    lemma   pos     dep     head  morph
        ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
        (word,    lemma,  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
        ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
    ])

    d = Context(doc, LEXICON).derive(Artikelwortform(1))

    assert d.chosen is None
    assert d.undetermined.kind == "rule"
    assert d.undetermined.reason == f"no Subrule for the Artikelwort {lemma} yet"
