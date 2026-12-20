"""The Questions of this slice, and the form Question for each role.

Each Question's Rule lives in a submodule: phrase.py (Kasus, Numerus, Genus), artikelwort.py,
adjektiv.py, substantiv.py. A Question without a Rule yet is Undetermined (rule).

Rules follow one convention (ADR 0001). A Rule asks for sub-answers with ctx.ask and reads facts with
ctx.fact, through the query module `parse` or the Lexicon. It never reads a token's morph, dep, lemma
or head itself, and it never calls another Rule.

Subrule templates are one short clause in English with the doc's German terms, and no Duden citation.
A form Question's template reads "{value} = how the form is built"
("{value} = the definite article in the {kasus} {spalte}"). Any other Question's reads
"{value}: why" ("{value}: the phrase is the {funktion}"). A template may be empty: its Decision is
then left out of the prose, but the Decisions it asked for are not.
"""
from declension_analyzer import parse
from declension_analyzer.derivation import Question

# --- About a phrase, asked of its head noun ----------------------------------------------------


class Kasus(Question):
    """Kasus of the phrase headed by the noun tok."""


class Numerus(Question):
    """Numerus of the phrase headed by the noun tok."""


class Genus(Question):
    """Genus of the phrase headed by the noun tok."""


# --- About one word ----------------------------------------------------------------------------


class HatEndung(Question):
    """Does the Artikelwort tok carry an ending in its cell?"""


class Artikelwortform(Question):
    """The forms of the Artikelwort tok."""


class Adjektivflexion(Question):
    """Is the adjective tok stark or schwach?"""


class Adjektivstamm(Question):
    """The stem the adjective tok takes its ending on."""


class Adjektivform(Question):
    """The forms of the adjective tok."""


class Flexionsklasse(Question):
    """The Flexionsklasse (I–V) of the noun tok."""


class GenitivEndung(Question):
    """Does the noun tok take Genitiv -es or -s?"""


class Substantivform(Question):
    """The forms of the noun tok."""


class Eigennamenform(Question):
    """The forms of the proper name tok."""


class Pronomenform(Question):
    """The forms of the pronoun tok."""


QUESTION_FOR_ROLE = {
    parse.ARTIKELWORT: Artikelwortform,
    parse.ADJEKTIV: Adjektivform,
    parse.SUBSTANTIV: Substantivform,
    parse.EIGENNAME: Eigennamenform,
    parse.PRONOMEN: Pronomenform,
}


def is_form_question(q: Question) -> bool:
    """Whether q asks for a word's forms. The forms of a Blank are what the learner has to find."""
    return type(q) in QUESTION_FOR_ROLE.values()

# Importing the submodules registers their Rules.
from declension_analyzer.rules import artikelwort, phrase  # noqa: E402, F401
