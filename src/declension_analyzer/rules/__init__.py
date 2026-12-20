"""The Questions of this slice.

Each Question's Rule lives in a submodule: phrase.py (Kasus, Numerus, Genus), artikelwort.py,
adjektiv.py, substantiv.py. A Question without a Rule yet is Undetermined (rule). paradigm.py gives
each kind of declined word its form Question and its Cells, and reads a word's Cell for its Rule.

Rules follow one convention (ADR 0001). A Rule asks for sub-answers with ctx.ask and reads facts with
ctx.fact, through the query module `parse` or the Lexicon. It never reads a token's morph, dep, lemma
or head itself, and it never calls another Rule.

Subrule templates are German feedback for a B1–B2 learner, one or two sentences with no Duden
citation; the spec's "Explanations" lists them all. A template gives a grammatical reason
("Nach {praeposition:zitat} steht der {value}."), or, for a form Question, the form, starting
"Also:". It never names the parser or the Lexicon, and it explains a Duden term rather than naming it.
Words being talked about stand in „…“, through the format specs of explain.py. A Decision with no
reason to give (a fact read from the parse) has an empty template: it has no line, but the Decisions
it asked for do.
"""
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


# Importing the submodules registers their Rules.
from declension_analyzer.rules import adjektiv, artikelwort, phrase  # noqa: E402, F401
