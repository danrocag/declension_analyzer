"""The Artikelwortform and HatEndung Rules, on hand-built parses, and on real parses."""
import pytest
from helpers import make_doc

from declension_analyzer.analysis import analyze
from declension_analyzer.derivation import Context
from declension_analyzer.explain import prose
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import load_model
from declension_analyzer.rules import Artikelwortform, Genus, HatEndung, Kasus, Numerus

LEXICON = default_lexicon()
ART, NOUN = 1, 2

# The definite article, from docs/german-declension.md (↑384).
DER = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   der         die        das      die
Akkusativ   den         die        das      die
Dativ       dem         der        dem      den
Genitiv     des         der        des      der
"""
# The adjectival pattern, prototype dieser (↑355, ↑379).
DIESER = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   dieser      diese      dieses   diese
Akkusativ   diesen      diese      dieses   diese
Dativ       diesem      dieser     diesem   diesen
Genitiv     dieses      dieser     dieses   dieser
"""
# The variant with ending-less forms, kein (↑355, ↑369).
KEIN = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   kein        keine      kein     keine
Akkusativ   keinen      keine      kein     keine
Dativ       keinem      keiner     keinem   keinen
Genitiv     keines      keiner     keines   keiner
"""
# The indefinite article: the Artikelwort pattern with ending-less forms, no Plural (↑448).
EIN = """
            Maskulinum  Femininum  Neutrum
Nominativ   ein         eine       ein
Akkusativ   einen       eine       ein
Dativ       einem       einer      einem
Genitiv     eines       einer      eines
"""
#: The Cells in which the ein type has no ending (↑355, ↑448).
ENDUNGSLOS = {("Nominativ", "Maskulinum"), ("Nominativ", "Neutrum"), ("Akkusativ", "Neutrum")}
KASUS = ("Nominativ", "Akkusativ", "Dativ", "Genitiv")
SPALTEN = ("Maskulinum", "Femininum", "Neutrum", "Plural")
ALL_CELLS = [(kasus, spalte) for kasus in KASUS for spalte in SPALTEN]


def cells(table, stem=None, new_stem=None):
    """(Kasus, Spalte, form) for each cell of a table written as in the doc; stem → new_stem in each form."""
    header, *rows = table.strip().splitlines()
    spalten = header.split()
    for row in rows:
        kasus, *forms = row.split()
        for spalte, form in zip(spalten, forms):
            yield kasus, spalte, form.replace(stem, new_stem, 1) if stem else form


def mit(lemma, word=None):
    """mit + an Artikelwort with this lemma + Kind. The test forces the Cell and hides the Artikelwort."""
    morph = "Case=Dat|Gender=Neut|Number=Sing"
    return make_doc([
        # word           lemma   pos     dep     head  morph
        ("mit",          "mit",  "ADP",  "ROOT", 0,    ""),
        (word or lemma,  lemma,  "DET",  "nk",   2,    morph),
        ("Kind",         "Kind", "NOUN", "nk",   0,    morph),
    ])  # fmt: skip


def forced_cell(kasus, spalte):
    """Force the phrase of Kind into one cell: (Kasus, Genus) in the Singular, or (Kasus, Plural)."""
    if spalte == "Plural":
        return {Kasus(NOUN): kasus, Numerus(NOUN): "Plural"}
    return {Kasus(NOUN): kasus, Numerus(NOUN): "Singular", Genus(NOUN): spalte}


def derive(lemma, q, kasus, spalte):
    return Context(mit(lemma), LEXICON, hidden=frozenset({ART}), forced=forced_cell(kasus, spalte)).derive(q)


# --- Artikelwortform ---------------------------------------------------------------------------


# ↑384
@pytest.mark.parametrize("kasus, spalte, form", list(cells(DER)))
def test_artikelwortform_der(kasus, spalte, form):
    d = derive("der", Artikelwortform(ART), kasus, spalte)

    assert d.chosen == {form: "standard"}
    assert d.subrule.id == "artikelwortform/der"
    assert d.params == {"kasus": kasus, "spalte": spalte}


# ↑355
@pytest.mark.parametrize("lemma, kasus, spalte, form", [
    *[("dieser", *cell) for cell in cells(DIESER)],
    *[("mancher", *cell) for cell in cells(DIESER, "dies", "manch")],
    *[("jener", *cell) for cell in cells(DIESER, "dies", "jen")],
])  # fmt: skip
def test_artikelwortform_dieser_typ(lemma, kasus, spalte, form):
    d = derive(lemma, Artikelwortform(ART), kasus, spalte)

    assert d.chosen == {form: "standard"}
    assert d.subrule.id == "artikelwortform/dieser-typ"
    assert d.params == {"stamm": lemma[:-2], "endung": "-" + form[len(lemma) - 2:], "kasus": kasus, "spalte": spalte}


# ↑441
@pytest.mark.parametrize("kasus", KASUS)
def test_artikelwortform_ein_ohne_plural(kasus):
    d = derive("ein", Artikelwortform(ART), kasus, "Plural")

    assert d.chosen == {}
    assert d.subrule.id == "artikelwortform/ein-ohne-plural"


# ↑355, ↑447
@pytest.mark.parametrize("lemma, kasus, spalte, form", [
    *[("ein", *cell) for cell in cells(EIN)],
    *[("kein", *cell) for cell in cells(KEIN)],
    *[("mein", *cell) for cell in cells(KEIN, "kein", "mein")],
    *[("ihr", *cell) for cell in cells(KEIN, "kein", "ihr")],
])  # fmt: skip
def test_artikelwortform_ein_typ(lemma, kasus, spalte, form):
    d = derive(lemma, Artikelwortform(ART), kasus, spalte)

    assert d.chosen == {form: "standard"}
    assert d.subrule.id == "artikelwortform/ein-typ"
    endung = form[len(lemma):]
    assert d.params == {"lemma": lemma, "endung": f"-{endung}" if endung else "no ending", "kasus": kasus,
                        "spalte": spalte}  # fmt: skip


def test_the_ein_type_forms_are_built_on_the_lemma_in_lower_case():
    # At the start of a sentence the lemma may keep the capital; the forms never do.
    d = derive("Kein", Artikelwortform(ART), "Akkusativ", "Maskulinum")

    assert d.chosen == {"keinen": "standard"}


@pytest.mark.parametrize("lemma", ["unser", "euer"])
def test_artikelwortform_out_of_scope_is_undetermined(lemma):
    d = Context(mit(lemma), LEXICON).derive(Artikelwortform(ART))

    assert d.chosen is None
    assert d.undetermined.kind == "rule"
    assert d.undetermined.reason == f"no Subrule for the Artikelwort {lemma} yet"


# --- HatEndung ---------------------------------------------------------------------------------


# ↑355
@pytest.mark.parametrize("lemma", ["der", "dieser", "mancher"])
@pytest.mark.parametrize("kasus, spalte", ALL_CELLS)
def test_hat_endung_d_und_dieser_typ(lemma, kasus, spalte):
    d = derive(lemma, HatEndung(ART), kasus, spalte)

    assert d.chosen == {True: "standard"}
    assert d.subrule.id == "hat-endung/d-und-dieser-typ"


# ↑355, ↑448
@pytest.mark.parametrize("lemma", ["ein", "kein", "mein"])
@pytest.mark.parametrize("kasus, spalte", sorted(ENDUNGSLOS))
def test_hat_endung_ein_typ_endungslos(lemma, kasus, spalte):
    d = derive(lemma, HatEndung(ART), kasus, spalte)

    assert d.chosen == {False: "standard"}
    assert d.subrule.id == "hat-endung/ein-typ-endungslos"
    assert d.params == {"lemma": lemma, "kasus": kasus, "spalte": spalte}


# ↑355, ↑448
@pytest.mark.parametrize("lemma", ["ein", "kein", "mein"])
@pytest.mark.parametrize("kasus, spalte", [cell for cell in ALL_CELLS if cell not in ENDUNGSLOS])
def test_hat_endung_ein_typ(lemma, kasus, spalte):
    d = derive(lemma, HatEndung(ART), kasus, spalte)

    assert d.chosen == {True: "standard"}
    assert d.subrule.id == "hat-endung/ein-typ"


@pytest.mark.parametrize("lemma", ["unser", "euer"])
def test_hat_endung_out_of_scope_is_undetermined(lemma):
    d = Context(mit(lemma), LEXICON).derive(HatEndung(ART))

    assert d.chosen is None
    assert d.undetermined.kind == "rule"


# --- Explanations ------------------------------------------------------------------------------


@pytest.mark.parametrize("lemma, word, q, kasus, spalte, line", [
    ("mancher", "manche", Artikelwortform, "Nominativ", "Plural",
     "manche = manch + -e for the Nominativ Plural (dieser type)"),
    ("ein", "ein", Artikelwortform, "Akkusativ", "Neutrum",
     "ein = ein + no ending for the Akkusativ Neutrum (ein type)"),
    ("mein", "meines", Artikelwortform, "Genitiv", "Maskulinum",
     "meines = mein + -es for the Genitiv Maskulinum (ein type)"),
    ("ein", "ein", Artikelwortform, "Dativ", "Plural", "no form: the indefinite article ein has no Plural"),
    ("der", "dem", HatEndung, "Dativ", "Neutrum", "yes: der always has an ending"),
    ("ein", "ein", HatEndung, "Akkusativ", "Neutrum", "no: ein has no ending in the Akkusativ Neutrum"),
    ("kein", "keinem", HatEndung, "Dativ", "Neutrum", "yes: kein has an ending in the Dativ Neutrum"),
])  # fmt: skip
def test_the_explanation_of_each_subrule(lemma, word, q, kasus, spalte, line):
    doc = mit(lemma, word)

    d = Context(doc, LEXICON, forced=forced_cell(kasus, spalte)).derive(q(ART))

    assert prose(d, doc)[0] == line


# --- Real parses -------------------------------------------------------------------------------


@pytest.mark.model
@pytest.mark.parametrize("sentence, i, form", [
    ("Ich gebe dem kleinen Kind ein rotes Buch.", 5, "ein"),
    ("Er wohnt mit dem Bruder meines alten Freundes in der Stadt.", 5, "meines"),
    ("Wegen des starken Windes blieben manche kluge Leute zu Hause.", 5, "manche"),
])  # fmt: skip
def test_the_artikelwort_is_regenerated_in_a_real_parse(sentence, i, form):
    word = {w.token.i: w for w in analyze(load_model()(sentence), LEXICON)}[i]

    assert word.token.text == form
    assert word.regenerated
    assert word.derivation.chosen == {form: "standard"}
