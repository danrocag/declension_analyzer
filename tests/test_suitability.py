"""Suitability and Candidate forms (steps 3–6), with the der Rules and toy Rules on hand-built parses."""
import pytest
from helpers import make_doc

from declension_analyzer import parse
from declension_analyzer.derivation import Question, Subrule, WordRef, rule
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import analyze, blanks_json, check_blanks
from declension_analyzer.rules import QUESTION_FOR_ROLE, Kasus, Numerus
from declension_analyzer.rules.tables import PLURAL
from declension_analyzer.suitability import cells

LEXICON = default_lexicon()

MIT_DEM_KIND = make_doc([
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
])
# The same phrase, but the parser gave Kind no Numerus: only dem shows it.
MIT_DEM_KIND_OHNE_NUMERUS = make_doc([
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut"),
])
DEM, KIND = 1, 2


def word(doc, i):
    return {w.token.i: w for w in analyze(doc, LEXICON)}[i]


def subrules(d):
    """(Subrule id, params) of every determined Decision of a Derivation, depth first."""
    return [(x.subrule.id, x.params) for x in d.walk() if x.subrule]


# --- The der article: a real Rule ---------------------------------------------------------------


def test_dem_in_mit_dem_kind_can_be_a_blank():
    blank = word(MIT_DEM_KIND, DEM).blank

    assert blank.suitable
    assert blank.reasons == []
    assert blank.correct == {"dem": "standard"}
    assert blank.distractors == ["der", "die", "das", "den", "des"]
    assert blank.cells_without_form == []


def test_the_masked_derivation_takes_the_numerus_from_the_noun():
    masked = word(MIT_DEM_KIND, DEM).blank.masked

    assert masked.chosen == {"dem": "standard"}
    numerus = next(d for d in masked.walk() if d.question == Numerus(KIND))
    assert (numerus.subrule.id, numerus.params["wort"].i) == ("numerus/aus-parse", KIND)
    # Kind is read first and shows the Numerus, so dem's own reading is never needed.
    assert numerus.hidden == []


def test_the_candidate_forms_of_der_come_in_cell_order():
    # Nominativ der die das (die); Akkusativ den …; Dativ dem …; Genitiv des …
    assert word(MIT_DEM_KIND, DEM).blank.candidates == ["der", "die", "das", "den", "dem", "des"]


def test_a_word_whose_masked_derivation_is_undetermined_is_an_abstention():
    analysis = word(MIT_DEM_KIND_OHNE_NUMERUS, DEM)

    assert analysis.regenerated  # with dem visible, the Numerus comes from dem
    blank = analysis.blank
    assert not blank.suitable
    assert blank.reasons == [
        "cannot be derived as a Blank: Numerus(Kind): nothing visible in the phrase shows the Numerus"
    ]
    numerus = next(d for d in blank.masked.walk() if d.question == Numerus(KIND))
    assert [p.name for p in numerus.hidden] == ["morph.Number(dem)"]
    assert blank.correct is None


def test_a_word_without_a_rule_is_an_abstention_with_every_failed_condition():
    blank = word(MIT_DEM_KIND, KIND).blank

    assert blank.reasons == [
        "cannot be derived: Substantivform(Kind): no Rule for Substantivform yet",
        "cannot be derived as a Blank: Substantivform(___): no Rule for Substantivform yet",
        "no Candidate forms",
    ]
    assert {(c.kind, c.reason) for c in blank.cells_without_form} == {
        ("rule", "Substantivform(___): no Rule for Substantivform yet")
    }


def test_a_mismatch_is_an_abstention():
    katze = make_doc([
        # word    lemma    pos     dep     head  morph
        ("Die",   "der",   "DET",  "nk",   1,    "Case=Nom|Gender=Fem|Number=Sing"),
        ("Katze", "Katze", "NOUN", "sb",   2,    "Case=Nom|Gender=Fem|Number=Sing"),
        ("sieht", "sehen", "VERB", "ROOT", 2,    "VerbForm=Fin"),
        ("der",   "der",   "DET",  "nk",   4,    "Case=Nom|Gender=Masc|Number=Sing"),
        ("Hund",  "Hund",  "NOUN", "oa",   2,    "Case=Nom|Gender=Masc|Number=Sing"),
    ])

    assert word(katze, 3).blank.reasons == [
        "mismatch: the Rules give den, not der",
        "as a Blank, the Rules give den, not der",
    ]


def test_the_cells_of_each_role():
    artikelwort, adjektiv, substantiv = (cells(role) for role in (parse.ARTIKELWORT, parse.ADJEKTIV, parse.SUBSTANTIV))

    assert [str(c) for c in artikelwort[:5]] == [
        "Nominativ Singular Maskulinum",
        "Nominativ Singular Femininum",
        "Nominativ Singular Neutrum",
        "Nominativ Plural",
        "Akkusativ Singular Maskulinum",
    ]
    assert len(artikelwort) == 16
    assert [str(c) for c in adjektiv[:3]] == [
        "Nominativ Singular Maskulinum stark",
        "Nominativ Singular Maskulinum schwach",
        "Nominativ Singular Femininum stark",
    ]
    assert len(adjektiv) == 32
    assert [str(c) for c in substantiv[:3]] == ["Nominativ Singular", "Nominativ Plural", "Akkusativ Singular"]
    assert len(substantiv) == 8
    assert cells(parse.PRONOMEN) == cells(parse.EIGENNAME) == []


# --- Toy Rules ---------------------------------------------------------------------------------

TOY = Subrule("toy/form", "", "{value}")
TOY_NO_FORM = Subrule("toy/no-form", "", "")


class ToyInvariable(Question):
    """A toy Artikelwort that is dem in every cell."""


@rule(ToyInvariable)
def toy_invariable(q, ctx):
    ctx.decide("dem", TOY)


class ToyWithGaps(Question):
    """A toy Artikelwort: dem, no form in the Plural, Undetermined (lexicon) in the Genitiv."""


@rule(ToyWithGaps)
def toy_with_gaps(q, ctx):
    noun = ctx.fact(parse.head_noun(ctx.doc[q.tok])).i
    if ctx.ask(Numerus(noun)) == PLURAL:
        return ctx.decide({}, TOY_NO_FORM)
    if ctx.ask(Kasus(noun)) == "Genitiv":
        ctx.undetermined("lexicon", "the toy Lexicon has no Genitiv")
    ctx.decide("dem", TOY)


class ToyNoun(Question):
    """A toy noun: the lemma in the Singular, lemma + er in the Plural."""


@rule(ToyNoun)
def toy_noun(q, ctx):
    lemma = ctx.fact(parse.lemma(ctx.doc[q.tok]))
    ctx.decide(lemma + "er" if ctx.ask(Numerus(q.tok)) == PLURAL else lemma, TOY)


def test_a_word_with_no_other_candidate_form_is_an_abstention(monkeypatch):
    monkeypatch.setitem(QUESTION_FOR_ROLE, parse.ARTIKELWORT, ToyInvariable)

    blank = word(MIT_DEM_KIND, DEM).blank

    assert blank.candidates == ["dem"]
    assert blank.reasons == ["only one Candidate form: dem"]


def test_cells_without_form_are_recorded_with_their_kind(monkeypatch):
    monkeypatch.setitem(QUESTION_FOR_ROLE, parse.ARTIKELWORT, ToyWithGaps)

    blank = word(MIT_DEM_KIND, DEM).blank

    assert blank.candidates == ["dem"]
    without_form = [(c.cell, c.kind) for c in blank.cells_without_form]
    assert [cell for cell, kind in without_form if kind == "grammar"] == [
        "Nominativ Plural", "Akkusativ Plural", "Dativ Plural", "Genitiv Plural",
    ]  # fmt: skip
    assert [cell for cell, kind in without_form if kind == "lexicon"] == [
        "Genitiv Singular Maskulinum", "Genitiv Singular Femininum", "Genitiv Singular Neutrum",
    ]  # fmt: skip
    grammar, lexicon = blank.cells_without_form[0], blank.cells_without_form[-2]
    assert grammar.reason == "the grammar has no form here (toy/no-form)"
    assert lexicon.reason == "ToyWithGaps(___): the toy Lexicon has no Genitiv"


# --- Several Blanks in one exercise ------------------------------------------------------------


@pytest.fixture
def toy_noun_rule(monkeypatch):
    monkeypatch.setitem(QUESTION_FOR_ROLE, parse.SUBSTANTIV, ToyNoun)


def test_a_hidden_noun_takes_its_numerus_from_the_artikelwort(toy_noun_rule):
    (kind,) = check_blanks(MIT_DEM_KIND, [KIND], LEXICON)

    assert kind.blank.suitable
    assert kind.blank.candidates == ["Kind", "Kinder"]
    assert ("numerus/aus-parse", {"wort": WordRef(DEM)}) in subrules(kind.blank.masked)


def test_check_blanks_hides_all_the_given_words_at_once(toy_noun_rule):
    alone = {i: check_blanks(MIT_DEM_KIND, [i], LEXICON)[0].blank.suitable for i in (DEM, KIND)}
    together = check_blanks(MIT_DEM_KIND, [KIND, DEM], LEXICON)

    assert alone == {DEM: True, KIND: True}
    assert [w.token.i for w in together] == [DEM, KIND]
    for analysis in together:
        assert analysis.blank.hidden == {DEM, KIND}
        assert analysis.blank.reasons == [
            "cannot be derived as a Blank: Numerus(___): nothing visible in the phrase shows the Numerus"
        ]


def test_blanks_json_is_suitable_only_if_every_blank_is(toy_noun_rule):
    assert blanks_json(MIT_DEM_KIND, [DEM], LEXICON)["suitable"] is True
    result = blanks_json(MIT_DEM_KIND, [DEM, KIND], LEXICON)

    assert result["blanks"] == [DEM, KIND]
    assert result["suitable"] is False
    assert [w["observed"] for w in result["words"]] == ["dem", "Kind"]


def test_check_blanks_refuses_a_word_that_is_not_declined():
    with pytest.raises(ValueError, match=r"not a declined word: 0 \(mit\), 7"):
        check_blanks(MIT_DEM_KIND, [0, DEM, 7], LEXICON)
