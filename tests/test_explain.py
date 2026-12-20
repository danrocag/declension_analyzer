"""The prose renderer and topics: the der Rules on hand-built and real parses, and toy Rules."""
import pytest
import spacy
from helpers import make_doc

from declension_analyzer.analysis import analyze
from declension_analyzer.derivation import Context, Question, Subrule, WordRef, rule
from declension_analyzer.explain import prose, topics
from declension_analyzer.lexicon import default_lexicon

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

DEM_IN_MIT_DEM_KIND = [
    "Nach „mit“ steht der Dativ.",
    "„Kind“ ist neutral („das Kind“).",
    "Also: „dem“ = bestimmter Artikel, Dativ Singular neutral.",
]


def test_the_explanation_of_dem_in_mit_dem_kind():
    # The reasons first, the form last; the Numerus, read from the parse, has no line of its own.
    analysis = word(MIT_DEM_KIND, DEM)

    assert prose(analysis.derivation, MIT_DEM_KIND) == DEM_IN_MIT_DEM_KIND


def test_the_learners_explanation_names_the_correct_form():
    # It is feedback, shown after the learner has answered: no gap.
    blank = word(MIT_DEM_KIND, DEM).blank

    assert prose(blank.masked, MIT_DEM_KIND) == DEM_IN_MIT_DEM_KIND
    assert blank.to_json()["explanation"] == DEM_IN_MIT_DEM_KIND


def test_an_undetermined_derivation_has_no_explanation():
    # The parser gave Kind no Numerus: with dem hidden, nothing shows it.
    doc = make_doc([
        # word    lemma   pos     dep     head  morph
        ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
        ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
        ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut"),
    ])
    blank = word(doc, DEM).blank

    assert not blank.suitable
    assert blank.to_json()["explanation"] == []
    assert blank.to_json()["topics"] == ["kasus/praeposition"]


def test_the_prose_keeps_duden_citations_out():
    analysis = word(MIT_DEM_KIND, DEM)

    assert analysis.derivation.subrule.duden == "↑384"
    assert not any("↑" in line for line in prose(analysis.derivation, MIT_DEM_KIND))


@pytest.mark.model
def test_dem_in_ich_gebe_dem_kleinen_kind_ein_rotes_buch():
    doc = spacy.load("de_core_news_sm")("Ich gebe dem kleinen Kind ein rotes Buch.")
    dem = word(doc, 2).to_json()

    explanation = [
        "„Kind“ ist das Dativobjekt („wem?“). Das Dativobjekt steht im Dativ.",  # the Kasus and its reason
        "„Kind“ ist neutral („das Kind“).",  # the Genus of Kind
        "Also: „dem“ = bestimmter Artikel, Dativ Singular neutral.",  # the form, with its Cell
    ]
    assert dem["explanation"] == explanation
    assert dem["blank"]["explanation"] == explanation


# --- Toy Rules ---------------------------------------------------------------------------------

LEAF = Subrule("toy/leaf", "↑1", "{value:zitat} über {wort:zitat}")
SILENT = Subrule("toy/silent", "↑2", "")
TOP = Subrule("toy/top", "↑3", "Also: {value:zitat}")
BY_WORD = Subrule("toy/by-word", "↑4", {"Kind": "„{wort}“ ist ein Kind.", "dem": "„{wort}“ ist ein Artikel."}, by="wort")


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


class ToyByWord(Question):
    """A toy Question whose template is picked by the word it names."""


@rule(ToyByWord)
def toy_by_word(q, ctx):
    ctx.decide(True, BY_WORD, wort=WordRef(q.tok))


MARKED_LEAF = "„eins“ oder „zwei“ (auch möglich, aber weniger üblich) über „Kind“"


def test_the_decisions_come_after_those_they_asked_for_each_once_empty_templates_left_out():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ToyTop(DEM))

    assert prose(d, MIT_DEM_KIND) == [MARKED_LEAF, "Also: „drei“"]


def test_a_hidden_word_is_named_since_the_prose_is_feedback():
    d = Context(MIT_DEM_KIND, LEXICON, hidden=frozenset({KIND})).derive(ToyLeaf(DEM))

    assert prose(d, MIT_DEM_KIND) == [MARKED_LEAF]


def test_an_undetermined_derivation_gives_no_lines():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ToyGivesUp(DEM))

    assert prose(d, MIT_DEM_KIND) == []


def test_a_template_can_be_picked_by_a_param():
    ctx = Context(MIT_DEM_KIND, LEXICON)

    assert prose(ctx.derive(ToyByWord(KIND)), MIT_DEM_KIND) == ["„Kind“ ist ein Kind."]
    assert prose(ctx.derive(ToyByWord(DEM)), MIT_DEM_KIND) == ["„dem“ ist ein Artikel."]


def test_topics_list_every_subrule_id_once():
    d = Context(MIT_DEM_KIND, LEXICON).derive(ToyTop(DEM))

    assert topics(d) == ["toy/top", "toy/silent", "toy/leaf"]
