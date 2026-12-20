"""The prose renderer and topics: the der Rules on hand-built and real parses, and toy Rules."""
import pytest
import spacy
from helpers import make_doc

from declension_analyzer.derivation import Context, Question, Subrule, WordRef, rule
from declension_analyzer.explain import prose, topics
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import analyze

LEXICON = default_lexicon()

MIT_DEM_KIND = make_doc([
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
])
DEM, KIND = 1, 2


def word(doc, i):
    return {w.token.i: w for w in analyze(doc, LEXICON)}[i]


# --- The der article ---------------------------------------------------------------------------


def test_the_explanation_of_dem_in_mit_dem_kind():
    analysis = word(MIT_DEM_KIND, DEM)

    assert prose(analysis.derivation, MIT_DEM_KIND) == [
        "dem = the definite article in the Dativ Neutrum",
        "Dativ: the preposition mit governs it",
        "Singular: the parser's reading of Kind",
        "Neutrum: the Genus of Kind",
    ]


def test_the_learners_explanation_shows_the_blank_as_a_gap():
    blank = word(MIT_DEM_KIND, DEM).blank

    assert prose(blank.masked, MIT_DEM_KIND, blank.hidden)[0] == "___ = the definite article in the Dativ Neutrum"
    assert blank.to_json()["explanation"][0] == "___ = the definite article in the Dativ Neutrum"


def test_an_explanation_is_given_for_an_abstention_as_far_as_the_derivation_got():
    # The parser gave Kind no Numerus: with dem hidden, nothing shows it.
    doc = make_doc([
        # word    lemma   pos     dep     head  morph
        ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
        ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
        ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut"),
    ])
    blank = word(doc, DEM).blank

    assert not blank.suitable
    assert blank.to_json()["explanation"] == [
        "Artikelwortform(___) cannot be decided: needs Numerus(Kind), which is Undetermined",
        "Dativ: the preposition mit governs it",
        "Numerus(Kind) cannot be decided: nothing visible in the phrase shows the Numerus",
    ]
    assert blank.to_json()["topics"] == ["kasus/praeposition"]


def test_the_prose_keeps_duden_citations_out():
    analysis = word(MIT_DEM_KIND, DEM)

    assert analysis.derivation.subrule.duden == "↑384"
    assert not any("↑" in line for line in prose(analysis.derivation, MIT_DEM_KIND))


@pytest.mark.model
def test_dem_in_ich_gebe_dem_kleinen_kind_ein_rotes_buch():
    doc = spacy.load("de_core_news_sm")("Ich gebe dem kleinen Kind ein rotes Buch.")
    dem = word(doc, 2).to_json()

    assert dem["explanation"] == [
        "dem = the definite article in the Dativ Neutrum",  # the definite-article form
        "Dativ: the phrase is the Dativobjekt",  # the Kasus and its source
        "Singular: the parser's reading of Kind",  # the Numerus and the word it comes from
        "Neutrum: the Genus of Kind",  # the Genus of Kind
    ]
    assert dem["blank"]["explanation"] == [
        "___ = the definite article in the Dativ Neutrum",
        "Dativ: the phrase is the Dativobjekt",
        "Singular: the parser's reading of Kind",
        "Neutrum: the Genus of Kind",
    ]


# --- Toy Rules ---------------------------------------------------------------------------------

LEAF = Subrule("toy/leaf", "↑1", "{value}: a leaf about {wort}")
SILENT = Subrule("toy/silent", "↑2", "")
TOP = Subrule("toy/top", "↑3", "{value} = built from the leaf")


class ToyLeaf(Question):
    """A toy Question that decides a Schwankung, naming the noun."""


@rule(ToyLeaf)
def toy_leaf(q, ctx):
    ctx.decide({"eins": "standard", "zwei": "marked"}, LEAF, wort=WordRef(KIND))


class ToySilent(Question):
    """A toy Question whose Subrule has an empty template; it asks ToyLeaf."""


@rule(ToySilent)
def toy_silent(q, ctx):
    ctx.decide(len(ctx.ask_all(ToyLeaf(q.tok))), SILENT)


class ToyTop(Question):
    """A toy Question that asks ToySilent and ToyLeaf, so ToyLeaf is shared."""


@rule(ToyTop)
def toy_top(q, ctx):
    ctx.ask_all(ToySilent(q.tok))
    ctx.ask_all(ToyLeaf(q.tok))
    ctx.decide("drei", TOP)


class ToyGivesUp(Question):
    """A toy Question that asks ToyLeaf, then gives up."""


@rule(ToyGivesUp)
def toy_gives_up(q, ctx):
    ctx.ask_all(ToyLeaf(q.tok))
    ctx.undetermined("lexicon", "the toy Lexicon lacks it")


def test_a_decision_with_an_empty_template_is_left_out_but_its_children_are_not():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ToyTop(DEM))

    assert prose(d, MIT_DEM_KIND) == [
        "drei = built from the leaf",
        "eins / zwei (marked): a leaf about Kind",  # once, although two Decisions asked for it
    ]


def test_a_hidden_word_appears_as_a_gap():
    d = Context(MIT_DEM_KIND, LEXICON, hidden=frozenset({KIND})).derive(ToyLeaf(DEM))

    assert prose(d, MIT_DEM_KIND, frozenset({KIND})) == ["eins / zwei (marked): a leaf about ___"]


def test_an_undetermined_decision_cannot_be_decided_and_says_why():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ToyGivesUp(DEM))

    assert prose(d, MIT_DEM_KIND) == [
        "ToyGivesUp(dem) cannot be decided: the toy Lexicon lacks it",
        "eins / zwei (marked): a leaf about Kind",
    ]


def test_topics_list_every_subrule_id_once():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ToyTop(DEM))

    assert topics(d) == ["toy/top", "toy/silent", "toy/leaf"]
