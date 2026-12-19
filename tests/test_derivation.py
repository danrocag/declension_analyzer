"""The core, with toy Questions and Rules, so no German grammar is involved."""
from dataclasses import replace

import pytest
from helpers import make_doc

from declension_analyzer.derivation import Context, Premise, Question, RuleError, Source, Subrule, rule

# A three-word toy sentence; the toy Rules only need token indices.
DOC = make_doc([
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
])
TOY = Subrule("toy/decides", "↑0", "{value}")
RUNS: list[Question] = []


class Counted(Question):
    """A toy Question whose Rule records each run."""


@rule(Counted)
def counted(q, ctx):
    RUNS.append(q)
    ctx.decide("eins", TOY)


def test_derive_runs_the_rule_once_and_remembers_the_answer():
    ctx = Context(DOC, lexicon=None)

    first = ctx.derive(Counted(1))
    second = ctx.derive(Counted(1))

    assert first is second
    assert first.chosen == {"eins": "standard"}
    assert first.subrule is TOY
    assert RUNS.count(Counted(1)) == 1


class AsksTwice(Question):
    """A toy Question whose Rule asks Counted twice."""


@rule(AsksTwice)
def asks_twice(q, ctx):
    a = ctx.ask(Counted(q.tok))
    b = ctx.ask(Counted(q.tok))
    ctx.decide(f"{a} und {b}", TOY)


def test_ask_returns_the_answer_and_attaches_the_child_once():
    ctx = Context(DOC, lexicon=None)

    d = ctx.derive(AsksTwice(2))

    assert d.chosen == {"eins und eins": "standard"}
    assert d.children == [ctx.derive(Counted(2))]


class LacksAFact(Question):
    """A toy Question whose Rule gives up: the Lexicon lacks a fact."""


@rule(LacksAFact)
def lacks_a_fact(q, ctx):
    ctx.undetermined("lexicon", "the Lexicon has no Genus for Kind")


class NeedsLacking(Question):
    """A toy Question whose Rule needs LacksAFact."""


@rule(NeedsLacking)
def needs_lacking(q, ctx):
    ctx.ask(LacksAFact(q.tok))
    ctx.decide("never reached", TOY)


class WithoutRule(Question):
    """A toy Question that has no Rule."""


def test_a_rule_can_leave_its_question_undetermined_with_a_kind():
    d = Context(DOC, lexicon=None).derive(LacksAFact(2))

    assert d.chosen is None
    assert d.undetermined.kind == "lexicon"
    assert d.undetermined.reason == "the Lexicon has no Genus for Kind"


def test_a_question_without_a_rule_is_undetermined_of_kind_rule():
    d = Context(DOC, lexicon=None).derive(WithoutRule(2))

    assert d.chosen is None
    assert d.undetermined.kind == "rule"
    assert d.subrule is None


def test_undetermined_spreads_upwards_with_its_kind():
    ctx = Context(DOC, lexicon=None)

    d = ctx.derive(NeedsLacking(2))

    assert d.chosen is None
    assert d.undetermined.kind == "lexicon"
    assert d.undetermined.reason == "needs LacksAFact(Kind), which is Undetermined"
    assert d.children == [ctx.derive(LacksAFact(2))]


def test_a_determined_decision_has_no_undetermined_record():
    assert Context(DOC, lexicon=None).derive(Counted(0)).undetermined is None


def premise_about(tok, source):
    return Premise(f"toy.{source.name}({DOC[tok].text})", f"value of {DOC[tok].text}", source, tok)


class ReadsFacts(Question):
    """A toy Question whose Rule reads one fact of each Source about token tok, and one absent fact."""


@rule(ReadsFacts)
def reads_facts(q, ctx):
    values = [ctx.fact(premise_about(q.tok, source)) for source in Source]
    absent = ctx.fact(None)
    ctx.decide(tuple(values + [absent]), TOY)


def test_fact_records_each_premise_and_returns_its_value():
    d = Context(DOC, lexicon=None).derive(ReadsFacts(1))

    assert d.premises == [premise_about(1, source) for source in Source]
    assert d.hidden == []
    (values,) = d.chosen
    assert values == tuple(f"value of dem" for _ in Source) + (None,)


def test_the_form_premises_of_a_hidden_word_are_listed_as_hidden_without_value():
    ctx = Context(DOC, lexicon=None, hidden=frozenset({1}))

    d = ctx.derive(ReadsFacts(1))

    form_sources = {Source.PARSE_MORPH, Source.OBSERVED_FORM}
    assert d.premises == [premise_about(1, s) for s in Source if s not in form_sources]
    assert d.hidden == [replace(premise_about(1, s), value=None) for s in Source if s in form_sources]
    (values,) = d.chosen
    assert values == tuple(None if s in form_sources else "value of dem" for s in Source) + (None,)


def test_hiding_one_word_leaves_the_premises_of_another_visible():
    d = Context(DOC, lexicon=None, hidden=frozenset({1})).derive(ReadsFacts(2))

    assert d.premises == [premise_about(2, source) for source in Source]
    assert d.hidden == []


def test_a_forced_answer_is_set_without_running_its_rule():
    runs_before = len(RUNS)
    ctx = Context(DOC, lexicon=None, forced={Counted(0): "zwei"})

    d = ctx.derive(AsksTwice(0))

    assert d.chosen == {"zwei und zwei": "standard"}
    assert ctx.derive(Counted(0)).chosen == {"zwei": "standard"}
    assert ctx.derive(Counted(0)).subrule.id == "forced"
    assert len(RUNS) == runs_before


class Ping(Question):
    """A toy Question whose Rule asks Pong."""


class Pong(Question):
    """A toy Question whose Rule asks Ping."""


@rule(Ping)
def ping(q, ctx):
    ctx.decide(ctx.ask(Pong(q.tok)), TOY)


@rule(Pong)
def pong(q, ctx):
    ctx.decide(ctx.ask(Ping(q.tok)), TOY)


def test_a_question_that_asks_itself_is_an_error():
    with pytest.raises(RuleError, match="cycle"):
        Context(DOC, lexicon=None).derive(Ping(0))


def test_a_second_rule_for_the_same_question_is_an_error():
    with pytest.raises(RuleError, match="Counted"):

        @rule(Counted)
        def another(q, ctx):
            ctx.decide("zwei", TOY)


class Forgetful(Question):
    """A toy Question whose Rule returns without deciding."""


@rule(Forgetful)
def forgetful(q, ctx):
    ctx.fact(premise_about(q.tok, Source.GIVEN))


def test_a_rule_that_returns_without_deciding_is_an_error():
    with pytest.raises(RuleError, match="without deciding"):
        Context(DOC, lexicon=None).derive(Forgetful(0))


class WithoutForm(Question):
    """A toy Question whose Rule finds that the grammar has no form."""


@rule(WithoutForm)
def without_form(q, ctx):
    ctx.decide({}, TOY)


def test_no_form_is_determined_and_distinct_from_undetermined():
    d = Context(DOC, lexicon=None).derive(WithoutForm(1))

    assert d.chosen == {}
    assert d.undetermined is None


def test_reasons_show_a_hidden_word_as_a_blank():
    d = Context(DOC, lexicon=None, hidden=frozenset({2})).derive(NeedsLacking(2))

    assert d.undetermined.reason == "needs LacksAFact(___), which is Undetermined"


class AsksWithoutForm(Question):
    """A toy Question whose Rule asks for the single answer of a Question without one."""


@rule(AsksWithoutForm)
def asks_without_form(q, ctx):
    ctx.decide(ctx.ask(WithoutForm(q.tok)), TOY)


def test_ask_for_a_single_answer_when_there_is_none_is_an_error():
    with pytest.raises(RuleError, match="has 0 answers"):
        Context(DOC, lexicon=None).derive(AsksWithoutForm(1))
