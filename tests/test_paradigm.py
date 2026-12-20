"""Cells and Paradigms: the Cells of each kind of declined word, and that reading a Cell and forcing it agree."""
import pytest
from helpers import make_doc

from declension_analyzer import parse
from declension_analyzer.derivation import RULES, Context, Question, Subrule, rule
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.rules import Adjektivflexion, Genus, Kasus, Numerus
from declension_analyzer.rules.paradigm import PARADIGMS, Cell, cell_of, form_question, forcings

LEXICON = default_lexicon()

MIT_DEM_KIND = make_doc([
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
])
DIE_KINDER_SPIELEN = make_doc([
    # word       lemma      pos     dep     head  morph
    ("Die",      "der",     "DET",  "nk",   1,    "Case=Nom|Gender=Neut|Number=Plur"),
    ("Kinder",   "Kind",    "NOUN", "sb",   2,    "Case=Nom|Gender=Neut|Number=Plur"),
    ("spielen",  "spielen", "VERB", "ROOT", 2,    "Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin"),
])
DEM, KIND = 1, 2


def mit(word, lemma):
    """mit + an Artikelwort + Kind."""
    return make_doc([
        # word    lemma   pos     dep     head  morph
        ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
        (word,    lemma,  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
        ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
    ])


def mit_klein(word=None, lemma=None):
    """mit + an Artikelwort, if given + an adjective + Kind: the doc and the adjective's index."""
    dat = "Case=Dat|Gender=Neut|Number=Sing"
    rows = [("mit", "mit", "ADP", "ROOT", 0, "")]
    if word:
        rows.append((word, lemma, "DET", "nk", 3, dat))
    rows += [
        ("kleinen", "klein", "ADJ", "nk", len(rows) + 1, f"{dat}|Degree=Pos"),
        ("Kind", "Kind", "NOUN", "nk", 0, dat),
    ]
    return make_doc(rows), len(rows) - 2


def labels(kind):
    return [label for label, forced in PARADIGMS[kind].forcings(noun=KIND, word=DEM)]


# --- The Cells and labels of each Paradigm -----------------------------------------------------


def test_the_cells_of_each_paradigm():
    artikelwort, adjektiv, substantiv = (labels(kind) for kind in (parse.ARTIKELWORT, parse.ADJEKTIV, parse.SUBSTANTIV))

    assert artikelwort[:5] == [
        "Nominativ Singular Maskulinum",
        "Nominativ Singular Femininum",
        "Nominativ Singular Neutrum",
        "Nominativ Plural",
        "Akkusativ Singular Maskulinum",
    ]
    assert len(artikelwort) == 16
    assert adjektiv[:3] == [
        "Nominativ Singular Maskulinum stark",
        "Nominativ Singular Maskulinum schwach",
        "Nominativ Singular Femininum stark",
    ]
    assert len(adjektiv) == 32
    assert substantiv[:3] == ["Nominativ Singular", "Nominativ Plural", "Akkusativ Singular"]
    assert len(substantiv) == 8
    assert labels(parse.PRONOMEN) == labels(parse.EIGENNAME) == []


def test_the_form_question_of_each_paradigm():
    assert {kind: paradigm.question.__name__ for kind, paradigm in PARADIGMS.items()} == {
        parse.ARTIKELWORT: "Artikelwortform",
        parse.ADJEKTIV: "Adjektivform",
        parse.SUBSTANTIV: "Substantivform",
        parse.EIGENNAME: "Eigennamenform",
        parse.PRONOMEN: "Pronomenform",
    }


def test_an_adjective_is_forced_into_its_cell_and_to_stark_or_schwach():
    forced = dict(PARADIGMS[parse.ADJEKTIV].forcings(noun=4, word=3))

    assert forced["Dativ Singular Neutrum schwach"] == {
        Kasus(4): "Dativ", Numerus(4): "Singular", Genus(4): "Neutrum", Adjektivflexion(3): "schwach",
    }  # fmt: skip
    assert forced["Genitiv Plural stark"] == {Kasus(4): "Genitiv", Numerus(4): "Plural", Adjektivflexion(3): "stark"}


def test_a_noun_keeps_its_own_genus():
    forced = dict(PARADIGMS[parse.SUBSTANTIV].forcings(noun=KIND, word=KIND))

    assert forced["Dativ Singular"] == {Kasus(KIND): "Dativ", Numerus(KIND): "Singular"}


def test_forcing_finds_the_noun_the_cell_sits_on():
    dem, kind = forcings(MIT_DEM_KIND[DEM])[0], forcings(MIT_DEM_KIND[KIND])[0]  # the Artikelwort, the noun itself

    assert dem == ("Nominativ Singular Maskulinum",
                   {Kasus(KIND): "Nominativ", Numerus(KIND): "Singular", Genus(KIND): "Maskulinum"})  # fmt: skip
    assert kind == ("Nominativ Singular", {Kasus(KIND): "Nominativ", Numerus(KIND): "Singular"})


def test_a_cell_gives_the_column_of_a_form_table():
    assert Cell("Dativ", "Singular", "Neutrum").spalte == "Neutrum"
    assert Cell("Dativ", "Plural").spalte == "Plural"
    assert str(Cell("Dativ", "Plural")) == "Dativ Plural"


# --- Reading a Cell ----------------------------------------------------------------------------

READ = Subrule("test/read-cell", "", "")


class ReadsCell(Question):
    """A toy Question whose answer is the Cell of the phrase headed by tok."""


@rule(ReadsCell)
def reads_cell(q, ctx):
    ctx.decide(cell_of(ctx, q.tok), READ)


def test_a_cell_read_in_the_singular_has_its_genus():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ReadsCell(KIND))

    assert list(d.chosen) == [Cell("Dativ", "Singular", "Neutrum")]
    assert [c.question for c in d.children] == [Kasus(KIND), Numerus(KIND), Genus(KIND)]


def test_a_cell_read_in_the_plural_has_no_genus():
    d = Context(DIE_KINDER_SPIELEN, LEXICON).derive(ReadsCell(1))

    assert list(d.chosen) == [Cell("Nominativ", "Plural")]
    assert [c.question for c in d.children] == [Kasus(1), Numerus(1)]


# --- Reading and forcing agree -----------------------------------------------------------------

#: For each Paradigm whose form Question has a Rule: words whose form depends on every forced
#: dimension, each judged hidden, as a Blank. Not words whose form ignores the Cell (lila).
#: Issues 03–05 add their kinds of word here.
CHECKED = {
    parse.ARTIKELWORT: [
        ("der in mit dem Kind", MIT_DEM_KIND, DEM),
        ("dieser in mit diesem Kind", mit("diesem", "dieser"), DEM),
        ("ein in mit einem Kind", mit("einem", "ein"), DEM),  # no form in the Plural: skipped there
    ],
    parse.ADJEKTIV: [
        ("klein in mit dem kleinen Kind", *mit_klein("dem", "der")),
        ("klein in mit einem kleinen Kind", *mit_klein("einem", "ein")),  # einem reads the Cell for HatEndung
        ("klein in mit kleinem Kind", *mit_klein()),
    ],
}


def test_every_paradigm_with_a_rule_has_words_in_the_check():
    assert {kind for kind, paradigm in PARADIGMS.items() if paradigm.question in RULES} == set(CHECKED)


@pytest.mark.parametrize("doc, i", [
    pytest.param(doc, i, id=name) for words in CHECKED.values() for name, doc, i in words
])  # fmt: skip
def test_every_forced_question_is_read_where_the_cell_has_a_form(doc, i):
    word = doc[i]
    unread, with_form = {}, 0
    for label, forced in forcings(word):
        d = Context(doc, LEXICON, hidden=frozenset({i}), forced=forced).derive(form_question(word))
        if not d.chosen:  # no form in this Cell (ein in the Plural), or Undetermined
            continue
        with_form += 1
        asked = {x.question for x in d.walk()}
        unread[label] = [type(q).__name__ for q in forced if q not in asked]

    assert with_form > 0
    assert {label: questions for label, questions in unread.items() if questions} == {}
