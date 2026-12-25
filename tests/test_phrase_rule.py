"""Step 2, the phrase rule: a mismatch that fits another Cell counts against its phrase. Hand-built parses."""
from helpers import make_doc

from declension_analyzer.analysis import analyze, exercise
from declension_analyzer.lexicon import default_lexicon

LEXICON = default_lexicon()
DAT_FEM = "Case=Dat|Gender=Fem|Number=Sing"
PHRASE_REASON = "a word in its phrase did not regenerate, but fits another Cell: der"

# The parser reads Debatte as a Plural, so the Rules give den for der.
DEBATTE = [
    # word          lemma         pos     dep     head  morph
    ("Mit",         "mit",        "ADP",  "ROOT", 0,    ""),
    ("der",         "der",        "DET",  "nk",   3,    DAT_FEM),
    ("forcierten",  "forciert",   "ADJ",  "nk",   3,    "Case=Dat|Degree=Pos|Gender=Fem|Number=Plur"),
    ("Debatte",     "Debatte",    "NOUN", "nk",   0,    "Case=Dat|Gender=Fem|Number=Plur"),
]


def by_index(rows):
    return {w.token.i: w for w in analyze(make_doc(rows), LEXICON)}


def test_a_mismatch_that_fits_another_cell_counts_against_its_phrase():
    words = by_index(DEBATTE)

    der, forcierten = words[1], words[2]
    assert der.mismatch
    assert der.neighbour_reasons == []  # its own reason is the mismatch
    # forcierten is regenerated, but explained as a Plural: the phrase rule is its only reason.
    assert forcierten.regenerated
    assert forcierten.blank.reasons == [PHRASE_REASON]


def test_the_exercise_leaves_the_misread_phrase_alone():
    assert exercise(make_doc(DEBATTE), LEXICON) == []


def test_a_mismatch_that_fits_no_cell_leaves_its_phrase_alone():
    """Kölner is not in the Lexicon, so the Rules give Kölneren: its stem is wrong, not the reading of the phrase."""
    words = by_index([
        # word     lemma     pos     dep     head  morph
        ("In",     "in",     "ADP",  "ROOT", 0,    ""),
        ("der",    "der",    "DET",  "nk",   3,    DAT_FEM),
        ("Kölner", "Kölner", "ADJ",  "nk",   3,    "Case=Dat|Degree=Pos|Gender=Fem|Number=Sing"),
        ("Bucht",  "Bucht",  "NOUN", "nk",   0,    DAT_FEM),
    ])

    assert words[2].mismatch
    assert words[1].neighbour_reasons == []
    assert words[1].blank.suitable


def test_another_phrase_is_unaffected():
    words = by_index(DEBATTE + [
        # word     lemma     pos      dep      head  morph
        ("und",    "und",    "CCONJ", "cd",    0,    ""),
        ("mit",    "mit",    "ADP",   "cj",    4,    ""),
        ("der",    "der",    "DET",   "nk",    7,    DAT_FEM),
        ("Katze",  "Katze",  "NOUN",  "nk",    5,    DAT_FEM),
    ])

    assert words[6].neighbour_reasons == []
    assert words[6].blank.suitable
