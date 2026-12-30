"""The core: Questions, Rules, Decisions, Premises and the Context that runs them.

Question  one point where German grammar chooses, about one token; hashable, so answers are remembered
Rule      the one function that answers a type of Question; its Subrules are tried from the top
Decision  the answer: the chosen values with their Verdicts (or Undetermined), the Subrule, the Premises
Premise   a fact, where it comes from (its Source), and which token it rests on
Context   runs Rules, remembers answers, records Decisions and Premises, hides the forms of hidden words
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum, StrEnum
from typing import Any, Callable, Iterator, Mapping


class Source(Enum):
    """Where a Premise comes from."""

    LEXICON = "lexicon"  # Lexicon facts, including the Genus read from spaCy
    PARSE_RELATION = "parse-relation"  # dependency labels, heads, phrase structure
    PARSE_MORPH = "parse-morph"  # the parser's reading of a word's Kasus, Numerus, Genus
    GIVEN = "given"  # the lemma and an adjective's degree: what the Candidate forms reveal
    OBSERVED_FORM = "observed-form"  # the word as written


#: The Sources that rest on a word's form: hidden when the word is hidden.
FORM_SOURCES = frozenset({Source.PARSE_MORPH, Source.OBSERVED_FORM})


@dataclass(frozen=True)
class WordRef:
    """A word of the sentence as a value; the JSON shows it as the word."""

    i: int


@dataclass(frozen=True)
class Premise:
    name: str  # e.g. "lemma(kleinen)"
    value: Any
    source: Source
    token: int  # the index of the token it rests on


@dataclass(frozen=True)
class Question:
    """One Question about the token at index tok. Subclass it once per kind of Question."""

    tok: int


@dataclass(frozen=True)
class Subrule:
    id: str  # also a topic tag, e.g. "kasus/funktion"
    duden: str  # the Duden citation, e.g. "↑199"
    #: The German line, filled with {value} and the Decision's params (see explain.py); empty: no line.
    #: A mapping holds one line per value of the param named by.
    template: str | Mapping[str, str]
    by: str = ""


class UndeterminedKind(StrEnum):
    """Why a Decision is Undetermined."""

    RULE = "rule"  # no Rule, or no Subrule, for it yet
    LEXICON = "lexicon"  # the Lexicon lacks a fact
    EVIDENCE = "evidence"  # nothing visible shows it


@dataclass(frozen=True)
class Undetermined:
    kind: UndeterminedKind
    reason: str


class _GiveUp(Exception):
    """Raised inside a Rule to make its Decision Undetermined."""

    def __init__(self, undetermined: Undetermined):
        self.undetermined = undetermined


@dataclass(eq=False)
class Decision:
    question: Question
    chosen: dict[Any, str] | None = None  # value -> Verdict; {} = no form; None = Undetermined
    subrule: Subrule | None = None
    params: dict[str, Any] = field(default_factory=dict)
    premises: list[Premise] = field(default_factory=list)
    hidden: list[Premise] = field(default_factory=list)  # withheld because their word is hidden; value None
    children: list[Decision] = field(default_factory=list)  # the Decisions it asked for
    undetermined: Undetermined | None = None  # set exactly when chosen is None

    def walk(self) -> Iterator[Decision]:
        """Every Decision of this Derivation once, depth first, each before the Decisions it asked for."""
        seen: set[int] = set()
        stack = [self]
        while stack:
            d = stack.pop()
            if id(d) in seen:
                continue
            seen.add(id(d))
            yield d
            stack.extend(reversed(d.children))

    def root_causes(self) -> list[Decision]:
        """The Undetermined Decisions that gave up for a reason of their own, not because of a child."""
        return [d for d in self.walk() if d.undetermined and not any(c.undetermined for c in d.children)]


class RuleError(Exception):
    """A Rule broke the core's contract: a cycle, a second Rule, or a Rule that did not decide."""


Rule = Callable[[Any, "Context"], None]
RULES: dict[type[Question], Rule] = {}


def rule(question_type: type[Question]):
    """Register the one Rule that answers question_type."""

    def register(fn: Rule) -> Rule:
        if question_type in RULES:
            raise RuleError(f"{question_type.__name__} already has a Rule: {RULES[question_type].__name__}")
        RULES[question_type] = fn
        return fn

    return register


FORCED = Subrule("forced", "", "")  # only in the Derivations of Candidate forms, which are never told


def label(q: Question, doc, hidden: frozenset[int] = frozenset()) -> str:
    """The Question as it reads: Numerus(Kind), or Numerus(___) if Kind is hidden."""
    return f"{type(q).__name__}({'___' if q.tok in hidden else doc[q.tok].text})"


def _as_chosen(chosen) -> dict[Any, str]:
    """One value, or a dict value -> Verdict, as a dict value -> Verdict."""
    return chosen if isinstance(chosen, dict) else {chosen: "standard"}


class Context:
    """One per sentence and per set of hidden words."""

    def __init__(self, doc, lexicon, hidden: frozenset[int] = frozenset(), forced: dict | None = None):
        self.doc = doc
        self.lexicon = lexicon
        self.hidden = frozenset(hidden)  # token indices whose form is withheld
        self.forced = dict(forced or {})  # Question -> answer, set without running its Rule
        self._answers: dict[Question, Decision] = {
            q: Decision(q, chosen=_as_chosen(answer), subrule=FORCED) for q, answer in self.forced.items()
        }
        self._stack: list[Decision] = []

    def derive(self, q: Question) -> Decision:
        """The Decision for q, running its Rule the first time q is asked."""
        if q in self._answers:
            d = self._answers[q]
            if any(d is open_decision for open_decision in self._stack):
                raise RuleError(f"cycle: {self._label(q)} asks itself")
            return d
        d = self._answers[q] = Decision(q)
        self._stack.append(d)
        try:
            if type(q) not in RULES:
                self.undetermined(UndeterminedKind.RULE, f"no Rule for {type(q).__name__} yet")
            RULES[type(q)](q, self)
            if d.subrule is None:
                raise RuleError(f"the Rule for {self._label(q)} returned without deciding")
        except _GiveUp as give_up:
            d.chosen, d.subrule, d.params = None, None, {}
            d.undetermined = give_up.undetermined
        finally:
            self._stack.pop()
        return d

    def _label(self, q: Question) -> str:
        return label(q, self.doc, self.hidden)

    def ask_all(self, q: Question) -> list:
        """All chosen answers to q (several under a Schwankung); attaches q's Decision as a child."""
        return list(self.ask_verdicts(q))

    def ask_verdicts(self, q: Question) -> dict:
        """Like ask_all, but each answer with its Verdict."""
        d = self.derive(q)
        parent = self._stack[-1]
        if all(c is not d for c in parent.children):
            parent.children.append(d)
        if d.undetermined:
            raise _GiveUp(Undetermined(d.undetermined.kind, f"needs {self._label(q)}, which is Undetermined"))
        assert d.chosen is not None  # a determined Decision has chosen values
        return dict(d.chosen)

    def ask(self, q: Question) -> Any:
        """The single answer to q."""
        values = self.ask_all(q)
        if len(values) != 1:
            raise RuleError(f"{self._label(q)} has {len(values)} answers; ask_all gives them all")
        return values[0]

    def fact(self, premise: Premise | None) -> Any:
        """Record a Premise and return its value.

        None, recording nothing, when there is no such fact. None, listing the Premise as hidden,
        when it rests on the form of a hidden word.
        """
        if premise is None:
            return None
        current = self._stack[-1]
        if premise.token in self.hidden and premise.source in FORM_SOURCES:
            withheld = replace(premise, value=None)
            if withheld not in current.hidden:
                current.hidden.append(withheld)
            return None
        if premise not in current.premises:
            current.premises.append(premise)
        return premise.value

    def decide(self, chosen, subrule: Subrule, **params) -> None:
        """Complete the Decision being derived. chosen: one value, or a dict value -> Verdict."""
        d = self._stack[-1]
        d.chosen, d.subrule, d.params = _as_chosen(chosen), subrule, params

    def undetermined(self, kind: UndeterminedKind | str, reason: str):
        """Make the Decision being derived Undetermined; the Rule stops here."""
        raise _GiveUp(Undetermined(UndeterminedKind(kind), reason))
