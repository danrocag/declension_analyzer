"""Judging each declined word of a sentence: its forms, its check, and whether it can be a Blank.

The seven steps of the spec's "Analysing a sentence":

1. the full Derivation: each word with a role is derived in one Context with nothing hidden. It is
   regenerated if its Derivation is determined and its observed form is among the chosen forms, and
   a mismatch if it is determined but its observed form is not among them;
2. the clause rule and the phrase rule: a mismatch counts against every phrase whose Kasus comes from
   its function in the same clause, and against its own phrase if it fits another Cell;
3. the masked Derivation: the word's form Question, derived again with the Blanks hidden;
4. the Candidate forms: the same Question with the Blanks still hidden and each Cell of the word's
   Paradigm forced;
5. the Suitability conditions: every failed one is a reason, and a word with reasons is an Abstention;
6. the correct forms (those of the masked Derivation) and the Distractors (every other Candidate form);
7. the Exercise: in each noun phrase, the largest set of words that is solvable with all of them hidden.

analyze judges every word with a role as a Blank on its own. check_blanks judges the given words as
the Blanks of one exercise. exercise chooses the sentence's Exercise and judges it like check_blanks.
Steps 1 and 2 always run on the whole sentence, every word before step 2.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from itertools import combinations

from spacy.tokens import Token

from declension_analyzer import explain, parse
from declension_analyzer.derivation import Context, Decision, Question, label
from declension_analyzer.lexicon import Lexicon
from declension_analyzer.rules import Kasus
from declension_analyzer.rules.paradigm import forcings, form_question
from declension_analyzer.rules.phrase import KASUS_FUNKTION

#: The kind of a Cell without form because the grammar has none there (chosen == {}), as for ein in the Plural.
GRAMMAR = "grammar"


def _verdicts_as_written(tok: Token, chosen: dict[str, str] | None) -> dict[str, str] | None:
    """The forms with their Verdicts, each with tok's capital; None for Undetermined."""
    return None if chosen is None else {parse.as_written(tok, form): verdict for form, verdict in chosen.items()}


@dataclass(frozen=True)
class CellWithoutForm:
    cell: str  # its label, e.g. "Nominativ Plural"
    kind: str  # grammar, or the kind of the Undetermined: rule, lexicon, evidence
    reason: str


@dataclass(frozen=True)
class Blank:
    """A word judged as a Blank: its masked Derivation, its Candidate forms, and its Suitability."""

    token: Token
    hidden: frozenset[int]  # the words hidden with it: itself, and the other Blanks of the exercise
    masked: Decision  # step 3
    candidates: list[str]  # step 4, in the order of the Cells of the word's Paradigm
    cells_without_form: list[CellWithoutForm]
    reasons: list[str]  # step 5: every failed condition

    @property
    def suitable(self) -> bool:
        return not self.reasons

    @property
    def correct(self) -> dict[str, str] | None:
        """The correct forms with their Verdicts: the masked Derivation's chosen (None if Undetermined)."""
        return self.masked.chosen

    @property
    def distractors(self) -> list[str]:
        """Every Candidate form that is not correct. A marked form is correct, so never a Distractor."""
        return [form for form in self.candidates if form not in (self.correct or {})]

    @property
    def candidates_as_written(self) -> list[str]:
        """The Candidate forms with the observed form's capital, so that it is exactly one of them."""
        return [parse.as_written(self.token, form) for form in self.candidates]

    def to_json(self) -> dict:
        doc = self.token.doc
        return {
            "suitable": self.suitable,
            "reasons": self.reasons,
            "candidates": self.candidates_as_written,
            "correct": _verdicts_as_written(self.token, self.correct),
            "cells_without_form": [asdict(c) for c in self.cells_without_form],
            "explanation": explain.prose(self.masked, doc),
            "topics": explain.topics(self.masked),
        }


@dataclass(frozen=True)
class _FullDerivation:
    """Step 1 for one word: its form Question, derived with nothing hidden."""

    token: Token
    role: str
    question: Question  # the word's form Question
    derivation: Decision  # the full Derivation

    @property
    def regenerated(self) -> bool:
        return self.derivation.chosen is not None and parse.matches(self.token, self.derivation.chosen)

    @property
    def mismatch(self) -> bool:
        """Determined, but the observed form is not among the regenerated forms."""
        return self.derivation.chosen is not None and not self.regenerated


@dataclass(frozen=True)
class WordAnalysis(_FullDerivation):
    """One declined word, judged: steps 1 and 2 for the sentence, steps 3–6 as a Blank."""

    neighbour_reasons: list[str]  # step 2: mismatches in its clause or its phrase
    blank: Blank  # steps 3–6

    def to_json(self, in_exercise: bool | None = None) -> dict:
        """The --debug shape; in_exercise, if given, says whether the sentence's Exercise chose the word."""
        doc = self.token.doc
        exercise_flag = {} if in_exercise is None else {"in_exercise": in_exercise}
        return {
            "token": self.token.i,
            "observed": self.token.text,
            "role": self.role,
            "lemma": parse.lemma(self.token).value,
            **exercise_flag,
            "forms": _verdicts_as_written(self.token, self.derivation.chosen),
            "regenerated": self.regenerated,
            "explanation": explain.prose(self.derivation, doc),
            "derivation": explain.to_json(self.derivation, doc),
            "blank": self.blank.to_json(),
        }

    def to_exercise_json(self) -> dict:
        """The word as a Blank of an exercise: only what the exercise needs, from the masked Derivation."""
        doc = self.token.doc
        return {
            "observed": self.token.text,
            "lemma": parse.lemma(self.token).value,
            "role": self.role,
            "correct": _verdicts_as_written(self.token, self.blank.correct),
            "candidates": self.blank.candidates_as_written,
            "explanation": explain.prose(self.blank.masked, doc),
            "topics": explain.topics(self.blank.masked),
        }


def analyze(doc, lexicon: Lexicon) -> list[WordAnalysis]:
    """Every word with a role, each judged as a Blank on its own."""
    words, neighbour_reasons = _full_derivations(doc, lexicon)
    return [analysis for word in words for analysis in _judge([word], neighbour_reasons, lexicon)]


def check_blanks(doc, token_ids, lexicon: Lexicon) -> list[WordAnalysis]:
    """The given words as the Blanks of one exercise: each must pass with all of them hidden."""
    words, neighbour_reasons = _full_derivations(doc, lexicon)
    by_token = {word.token.i: word for word in words}
    not_declined = [i for i in token_ids if i not in by_token]
    if not_declined:
        named = ", ".join(f"{i} ({doc[i].text})" if 0 <= i < len(doc) else str(i) for i in not_declined)
        raise ValueError(f"not a declined word: {named}")
    return _judge([by_token[i] for i in sorted(set(token_ids))], neighbour_reasons, lexicon)


def exercise(doc, lexicon: Lexicon) -> list[WordAnalysis]:
    """Step 7: the sentence's Exercise, judged with all of its Blanks hidden.

    The words that can be a Blank on their own are grouped by noun phrase. Each phrase contributes its
    largest solvable subset; on a tie, one without the noun, then the one whose words come first.
    Phrases are searched independently (ADR 0002).
    """
    words, neighbour_reasons = _full_derivations(doc, lexicon)

    def solvable(subset) -> bool:
        return all(w.blank.suitable for w in _judge(list(subset), neighbour_reasons, lexicon))

    phrases: dict[object, list[_FullDerivation]] = {}
    for word in words:
        if solvable([word]):
            head = parse.head_noun(word.token)
            phrases.setdefault(head.value.i if head else ("alone", word.token.i), []).append(word)
    chosen = [word for phrase in phrases.values() for word in _largest_solvable(phrase, solvable)]
    return _judge(sorted(chosen, key=lambda w: w.token.i), neighbour_reasons, lexicon)


def _largest_solvable(phrase: list[_FullDerivation], solvable) -> tuple[_FullDerivation, ...]:
    """The phrase's largest solvable subset: on a tie, one without the noun, then the earliest words.

    Every subset of a size is tried, in order of preference, so a solvable subset is not assumed to
    have only solvable subsets. Each word of the phrase is solvable alone, so some subset is.
    """

    def is_noun(word) -> bool:
        head = parse.head_noun(word.token)
        return head is not None and head.value.i == word.token.i

    def has_noun(subset) -> bool:
        return any(is_noun(w) for w in subset)

    for size in range(len(phrase), 0, -1):
        # combinations of words in sentence order come in sentence order; sorted() is stable.
        for subset in sorted(combinations(phrase, size), key=has_noun):
            if solvable(subset):
                return subset
    return ()


# --- Steps 1 and 2: the whole sentence ----------------------------------------------------------


def _full_derivations(doc, lexicon: Lexicon) -> tuple[list[_FullDerivation], dict[int, list[str]]]:
    """Steps 1 and 2 for every token with a role: its full Derivation, and step 2's reasons by token.

    Step 1 runs in one Context, so shared answers (a phrase's Kasus) are reused, and step 2 reads them.
    """
    ctx = Context(doc, lexicon)
    words = []
    for tok in doc:
        if role := parse.role(tok):
            q = form_question(tok)
            words.append(_FullDerivation(tok, role, q, ctx.derive(q)))
    return words, _neighbour_reasons(words, ctx)


def _neighbour_reasons(words: list[_FullDerivation], ctx: Context) -> dict[int, list[str]]:
    """Step 2: what each mismatch counts against, as reasons by token.

    The clause rule: a mismatch suggests the parser misread the clause, so every word whose phrase's
    Kasus comes from its function in the clause (kasus/funktion) becomes an Abstention. The phrase's
    Kasus is asked of the step-1 Context, whether or not the word's own Derivation got as far as
    asking it. Phrases whose Kasus comes from a preposition, and phrases in another clause, are
    unaffected.

    The phrase rule: a mismatch that fits another Cell suggests the parser misread the phrase's Kasus,
    Numerus or Genus, so every other word of the phrase becomes an Abstention, wherever its Kasus comes
    from. One that fits no Cell (Kölner: Kölneren) only shows that the Rules lack the word's stem.
    """
    reasons: dict[int, list[str]] = {word.token.i: [] for word in words}
    for mismatch in (w for w in words if w.mismatch):
        clause, phrase = _clause(mismatch.token), _phrase(mismatch.token)
        misread_phrase = _fits_another_cell(mismatch, ctx.lexicon)
        for word in words:
            noun = _phrase(word.token)
            if word is mismatch or noun is None:
                continue
            if _clause(ctx.doc[noun]) == clause and ctx.derive(Kasus(noun)).subrule is KASUS_FUNKTION:
                reasons[word.token.i].append(f"a word in its clause did not regenerate: {mismatch.token.text}")
            elif noun == phrase and misread_phrase:
                reasons[word.token.i].append(
                    f"a word in its phrase did not regenerate, but fits another Cell: {mismatch.token.text}"
                )
    return reasons


def _fits_another_cell(mismatch: _FullDerivation, lexicon: Lexicon) -> bool:
    """Whether the mismatch's observed form is one of its Candidate forms: right for a Cell, but not for this one."""
    candidates, _ = _candidate_forms(mismatch, lexicon, frozenset({mismatch.token.i}))
    return parse.matches(mismatch.token, candidates)


def _phrase(tok) -> int | None:
    """The noun heading tok's phrase, or None for a word in no phrase."""
    head = parse.head_noun(tok)
    return head.value.i if head else None


def _clause(tok):
    """The verb heading tok's clause, or None outside any clause."""
    premise = parse.clause_of(tok)
    return premise and premise.value


# --- Steps 3–6: the Blanks of one exercise ------------------------------------------------------


def _judge(
    words: list[_FullDerivation], neighbour_reasons: dict[int, list[str]], lexicon: Lexicon
) -> list[WordAnalysis]:
    """Steps 3–6 for words that become Blanks together: each is derived with all of them hidden."""
    if not words:
        return []
    doc = words[0].token.doc
    hidden = frozenset(w.token.i for w in words)
    ctx = Context(doc, lexicon, hidden)  # one Context: a fact shared by two Blanks is hidden for both
    judged = []
    for word in words:
        tok = word.token
        masked = ctx.derive(word.question)
        candidates, without_form = _candidate_forms(word, lexicon, hidden)
        reasons = (
            _full_reasons(word)
            + neighbour_reasons[tok.i]
            + _masked_reasons(tok, masked, hidden)
            + _candidate_reasons(tok, candidates)
        )
        blank = Blank(tok, hidden, masked, candidates, without_form, reasons)
        judged.append(WordAnalysis(tok, word.role, word.question, word.derivation, neighbour_reasons[tok.i], blank))
    return judged


def _candidate_forms(word: _FullDerivation, lexicon: Lexicon, hidden: frozenset[int]):
    """Step 4: the distinct forms over the Cells of the word's Paradigm, in their order, and the Cells without a form.

    Each Cell is derived in a fresh Context with the hidden words still hidden and the Cell forced.
    """
    tok = word.token
    forms: list[str] = []
    without_form = []
    for cell_label, forced in forcings(tok):
        d = Context(tok.doc, lexicon, hidden, forced=forced).derive(word.question)
        if d.chosen:
            forms += [form for form in d.chosen if form not in forms]
        elif d.chosen == {}:
            reason = f"the grammar has no form here ({d.subrule.id})"
            without_form.append(CellWithoutForm(cell_label, GRAMMAR, reason))
        else:
            reason = _root_causes(d, tok.doc, hidden)
            without_form.append(CellWithoutForm(cell_label, d.undetermined.kind.value, reason))
    return forms, without_form


# --- The Suitability conditions (step 5), each failed one a reason -------------------------------


def _full_reasons(word: _FullDerivation) -> list[str]:
    """Step 1: the word must be regenerated."""
    d = word.derivation
    if d.undetermined:
        return [f"cannot be derived: {_root_causes(d, word.token.doc)}"]
    if word.mismatch:
        return [f"mismatch: the Rules give {_forms(d.chosen)}, not {word.token.text}"]
    return []


def _masked_reasons(tok: Token, masked: Decision, hidden: frozenset[int]) -> list[str]:
    """Step 3: the masked Derivation must be determined and contain the observed form."""
    if masked.undetermined:
        return [f"cannot be derived as a Blank: {_root_causes(masked, tok.doc, hidden)}"]
    if not parse.matches(tok, masked.chosen):
        return [f"as a Blank, the Rules give {_forms(masked.chosen)}, not {tok.text}"]
    return []


def _candidate_reasons(tok: Token, candidates: list[str]) -> list[str]:
    """Step 4: the Candidate forms must contain the observed form and at least one other form."""
    if not candidates:
        return ["no Candidate forms"]
    if not parse.matches(tok, candidates):
        return [f"the Candidate forms ({', '.join(candidates)}) lack {tok.text}"]
    if all(parse.matches(tok, {form}) for form in candidates):
        return [f"only one Candidate form: {', '.join(candidates)}"]
    return []


def _root_causes(d: Decision, doc, hidden: frozenset[int] = frozenset()) -> str:
    """Why d is Undetermined, as the Decisions that gave up for a reason of their own."""
    return "; ".join(f"{label(c.question, doc, hidden)}: {c.undetermined.reason}" for c in d.root_causes())


def _forms(chosen: dict) -> str:
    return ", ".join(chosen) if chosen else "no form"
