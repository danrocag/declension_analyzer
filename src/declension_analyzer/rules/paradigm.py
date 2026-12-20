"""Cells and Paradigms: where a word's Cell is read, and where it is forced.

Cell       one combination of Kasus, Numerus and Genus; stark and schwach are not part of it
cell_of    reads the Cell of a phrase through the Context, for a Rule that looks up a form
Paradigm   per kind of declined word: its form Question, and the Cells it is forced into
forcings   per Cell of a word's Paradigm: its label, and the answers that force the word into it

A Rule reads its word's Cell only through cell_of, which asks exactly the Questions forcing sets.
Forcing the Cells of the word's Paradigm gives its Candidate forms (step 4).
"""
from dataclasses import dataclass

from declension_analyzer import parse
from declension_analyzer.derivation import Question
from declension_analyzer.rules import (
    Adjektivflexion,
    Adjektivform,
    Artikelwortform,
    Eigennamenform,
    Genus,
    Kasus,
    Numerus,
    Pronomenform,
    Substantivform,
)
from declension_analyzer.rules.tables import FLEXIONEN, KASUS, NUMERI, PLURAL, SINGULAR, SPALTEN


@dataclass(frozen=True)
class Cell:
    """A Kasus, a Numerus and a Genus. The Genus is None in the Plural, and in a noun's Cells to force."""

    kasus: str
    numerus: str
    genus: str | None = None

    @property
    def spalte(self) -> str | None:
        """The column of a form table: the Genus in the Singular, or "Plural"."""
        return PLURAL if self.numerus == PLURAL else self.genus

    def __str__(self) -> str:
        return " ".join(v for v in (self.kasus, self.numerus, self.genus) if v)


def cell_of(ctx, noun: int) -> Cell:
    """The Cell of the phrase headed by noun, asked through the Context. Its Genus is set in the Singular."""
    kasus = ctx.ask(Kasus(noun))
    if ctx.ask(Numerus(noun)) == PLURAL:
        return Cell(kasus, PLURAL)
    return Cell(kasus, SINGULAR, ctx.ask(Genus(noun)))


@dataclass(frozen=True)
class Paradigm:
    """The form Question of one kind of declined word, and the Cells its Candidate forms are collected from."""

    question: type[Question]
    cells: tuple[Cell, ...] = ()
    flexionen: tuple[str, ...] = ()  # adjectives: every Cell is forced to each of these in turn

    def forcings(self, noun: int, word: int) -> list[tuple[str, dict[Question, str]]]:
        """(label, forced answers) per Cell: Kasus outermost, then the Spalte, then stark before schwach.

        noun heads the phrase whose Cell is forced; word is the declined word itself.
        """
        result = []
        for cell in self.cells:
            forced: dict[Question, str] = {Kasus(noun): cell.kasus, Numerus(noun): cell.numerus}
            if cell.genus:
                forced[Genus(noun)] = cell.genus
            if not self.flexionen:
                result.append((str(cell), forced))
            for flexion in self.flexionen:
                result.append((f"{cell} {flexion}", forced | {Adjektivflexion(word): flexion}))
        return result


#: Each Kasus in Maskulinum, Femininum, Neutrum and Plural (16): an Artikelwort's or adjective's Cells.
SPALTEN_CELLS = tuple(
    Cell(kasus, PLURAL) if spalte == PLURAL else Cell(kasus, SINGULAR, spalte) for kasus in KASUS for spalte in SPALTEN
)
#: Each Kasus in both Numeri (8): a noun's Cells to force. The noun keeps its own Genus.
NUMERUS_CELLS = tuple(Cell(kasus, numerus) for kasus in KASUS for numerus in NUMERI)

#: One Paradigm per kind of declined word (parse.role).
PARADIGMS: dict[str, Paradigm] = {
    parse.ARTIKELWORT: Paradigm(Artikelwortform, SPALTEN_CELLS),
    parse.ADJEKTIV: Paradigm(Adjektivform, SPALTEN_CELLS, FLEXIONEN),
    parse.SUBSTANTIV: Paradigm(Substantivform, NUMERUS_CELLS),
    parse.EIGENNAME: Paradigm(Eigennamenform),  # no Cells in this slice
    parse.PRONOMEN: Paradigm(Pronomenform),  # no Cells in this slice
}


def form_question(word) -> Question:
    """The form Question of a word with a role."""
    return PARADIGMS[parse.role(word)].question(word.i)


def is_form_question(q: Question) -> bool:
    """Whether q asks for a word's forms. The forms of a Blank are what the learner has to find."""
    return any(type(q) is paradigm.question for paradigm in PARADIGMS.values())


def forcings(word) -> list[tuple[str, dict[Question, str]]]:
    """(label, forced answers) for each Cell of the word's Paradigm, in the order of its Candidate forms.

    The Cell sits on the word's head noun, or on the word itself if it heads its phrase.
    """
    head = parse.head_noun(word)
    noun = head.value.i if head else word.i
    return PARADIGMS[parse.role(word)].forcings(noun, word.i)
