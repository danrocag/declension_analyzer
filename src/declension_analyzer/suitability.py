"""Suitability: whether a declined word may become a Blank, and which Candidate forms it offers.

Steps 3–6 of the spec's "Analysing a sentence", for one or more words that become Blanks together:

3. the masked Derivation: the word's form Question, derived again with all of the words hidden;
4. the Candidate forms: the same Question with the word still hidden and each cell forced;
5. the Suitability conditions: every failed one is a reason, and a word with reasons is an Abstention;
6. the correct forms (those of the masked Derivation) and the Distractors (every other Candidate form).

Steps 1 and 2 (the full Derivation and the clause rule) are in pipeline.py. Their outcome comes in
with each word, and their failed conditions count among its reasons.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import TYPE_CHECKING

from declension_analyzer import explain, parse
from declension_analyzer.derivation import Context, Decision, Question, label
from declension_analyzer.rules import Adjektivflexion, Genus, Kasus, Numerus
from declension_analyzer.rules.tables import FLEXIONEN, GENERA, KASUS, NUMERI, PLURAL, SINGULAR

if TYPE_CHECKING:
    from spacy.tokens import Token

    from declension_analyzer.lexicon import Lexicon
    from declension_analyzer.pipeline import WordAnalysis

#: The kind of a cell without form because the grammar has none there (chosen == {}), as for ein in the Plural.
GRAMMAR = "grammar"


@dataclass(frozen=True)
class Cell:
    """One cell a word's phrase can be forced into."""

    kasus: str
    numerus: str
    genus: str | None = None  # Artikelwörter and adjectives only: a noun keeps its own Genus
    flexion: str | None = None  # adjectives only: stark or schwach

    def __str__(self) -> str:
        return " ".join(v for v in (self.kasus, self.numerus, self.genus, self.flexion) if v)

    def forced(self, noun: int, word: int) -> dict[Question, str]:
        """The answers that put the phrase headed by noun, and the word, into this cell."""
        forced: dict[Question, str] = {Kasus(noun): self.kasus, Numerus(noun): self.numerus}
        if self.genus:
            forced[Genus(noun)] = self.genus
        if self.flexion:
            forced[Adjektivflexion(word)] = self.flexion
        return forced


def cells(role: str) -> list[Cell]:
    """The cells of a word's Candidate forms, in the fixed order the forms are collected in.

    Artikelwörter and adjectives: each Kasus in Maskulinum, Femininum, Neutrum and Plural (16 cells);
    adjectives each of them stark and schwach. Nouns: each Kasus in both Numeri (8 cells). Proper
    names and pronouns: none in this slice.
    """
    if role == parse.SUBSTANTIV:
        return [Cell(kasus, numerus) for kasus in KASUS for numerus in NUMERI]
    if role not in (parse.ARTIKELWORT, parse.ADJEKTIV):
        return []
    flexionen = FLEXIONEN if role == parse.ADJEKTIV else (None,)
    spalten = [(SINGULAR, genus) for genus in GENERA] + [(PLURAL, None)]
    return [
        Cell(kasus, numerus, genus, flexion)
        for kasus in KASUS
        for numerus, genus in spalten
        for flexion in flexionen
    ]


@dataclass(frozen=True)
class CellWithoutForm:
    cell: str
    kind: str  # grammar, or the kind of the Undetermined: rule, lexicon, evidence
    reason: str


@dataclass
class Blank:
    """A word judged as a Blank: its masked Derivation, its Candidate forms, and its Suitability."""

    token: Token
    hidden: frozenset[int]  # the words hidden with it: itself, and the other Blanks of the exercise
    masked: Decision  # step 3
    candidates: list[str]  # step 4, in the order of cells()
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

    def to_json(self) -> dict:
        doc = self.token.doc
        return {
            "suitable": self.suitable,
            "reasons": self.reasons,
            "candidates": self.candidates,
            "correct": explain.chosen_to_json(self.correct, doc),
            "cells_without_form": [asdict(c) for c in self.cells_without_form],
            "explanation": explain.prose(self.masked, doc, self.hidden),
            "topics": explain.topics(self.masked),
        }


def judge(words: list[WordAnalysis], lexicon: Lexicon) -> list[Blank]:
    """Steps 3–6 for words that become Blanks together: each is derived with all of them hidden."""
    if not words:
        return []
    doc = words[0].token.doc
    hidden = frozenset(w.token.i for w in words)
    ctx = Context(doc, lexicon, hidden)  # one Context: a fact shared by two Blanks is hidden for both
    blanks = []
    for word in words:
        masked = ctx.derive(word.question)
        candidates, without_form = candidate_forms(word, lexicon, hidden)
        reasons = full_reasons(word) + word.clause_reasons + masked_reasons(word.token, masked, hidden)
        reasons += candidate_reasons(word.token, candidates)
        blanks.append(Blank(word.token, hidden, masked, candidates, without_form, reasons))
    return blanks


def candidate_forms(word: WordAnalysis, lexicon: Lexicon, hidden: frozenset[int]):
    """Step 4: the distinct forms over all cells, in cell order, and the cells without a form.

    Each cell is derived in a fresh Context with the hidden words still hidden and the cell forced.
    """
    tok = word.token
    head = parse.head_noun(tok)
    noun = head.value.i if head else tok.i
    forms: list[str] = []
    without_form = []
    for cell in cells(word.role):
        d = Context(tok.doc, lexicon, hidden, forced=cell.forced(noun, tok.i)).derive(word.question)
        if d.chosen:
            forms += [form for form in d.chosen if form not in forms]
        elif d.chosen == {}:
            reason = f"the grammar has no form here ({d.subrule.id})"
            without_form.append(CellWithoutForm(str(cell), GRAMMAR, reason))
        else:
            reason = root_causes(d, tok.doc, hidden)
            without_form.append(CellWithoutForm(str(cell), d.undetermined.kind.value, reason))
    return forms, without_form


# --- The Suitability conditions (step 5) --------------------------------------------------------


def full_reasons(word: WordAnalysis) -> list[str]:
    """Step 1: the word must be regenerated."""
    d = word.derivation
    if d.undetermined:
        return [f"cannot be derived: {root_causes(d, word.token.doc)}"]
    if not parse.matches(word.token, d.chosen):
        return [f"mismatch: the Rules give {_forms(d.chosen)}, not {word.token.text}"]
    return []


def masked_reasons(tok: Token, masked: Decision, hidden: frozenset[int]) -> list[str]:
    """Step 3: the masked Derivation must be determined and contain the observed form."""
    if masked.undetermined:
        return [f"cannot be derived as a Blank: {root_causes(masked, tok.doc, hidden)}"]
    if not parse.matches(tok, masked.chosen):
        return [f"as a Blank, the Rules give {_forms(masked.chosen)}, not {tok.text}"]
    return []


def candidate_reasons(tok: Token, candidates: list[str]) -> list[str]:
    """Step 4: the Candidate forms must contain the observed form and at least one other form."""
    if not candidates:
        return ["no Candidate forms"]
    if not parse.matches(tok, candidates):
        return [f"the Candidate forms ({', '.join(candidates)}) lack {tok.text}"]
    if all(parse.matches(tok, {form}) for form in candidates):
        return [f"only one Candidate form: {', '.join(candidates)}"]
    return []


def root_causes(d: Decision, doc, hidden: frozenset[int] = frozenset()) -> str:
    """Why d is Undetermined, as the Decisions that gave up for a reason of their own."""
    return "; ".join(f"{label(c.question, doc, hidden)}: {c.undetermined.reason}" for c in d.root_causes())


def _forms(chosen: dict) -> str:
    return ", ".join(chosen) if chosen else "no form"
