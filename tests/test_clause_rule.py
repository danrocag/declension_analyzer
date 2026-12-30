"""Step 2, the clause rule: a mismatch counts against its clause. Hand-built with the real parser's labels."""
from helpers import make_doc

from declension_analyzer.analysis import analyze
from declension_analyzer.lexicon import default_lexicon

LEXICON = default_lexicon()
NOM_FEM = "Case=Nom|Gender=Fem|Number=Sing"
NOM_MASC = "Case=Nom|Gender=Masc|Number=Sing"
DAT_MASC = "Case=Dat|Gender=Masc|Number=Sing"
FIN = "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"
CLAUSE_REASON = "a word in its clause did not regenerate: der"

# The parser makes Hund the Akkusativobjekt, but reads Case=Nom on der and Hund.
KATZE = [
    # word    lemma    pos      dep      head  morph
    ("Die",   "der",   "DET",   "nk",    1,    NOM_FEM),
    ("Katze", "Katze", "NOUN",  "sb",    2,    NOM_FEM),
    ("sieht", "sehen", "VERB",  "ROOT",  2,    FIN),
    ("der",   "der",   "DET",   "nk",    4,    NOM_MASC),
    ("Hund",  "Hund",  "NOUN",  "oa",    2,    NOM_MASC),
]


def by_index(rows):
    return {w.token.i: w for w in analyze(make_doc(rows), LEXICON)}


def test_der_in_die_katze_sieht_der_hund_is_a_mismatch():
    der = by_index(KATZE + [(".", "--", "PUNCT", "punct", 2, "")])[3]

    assert der.mismatch
    assert der.neighbour_reasons == []  # its own reason is the mismatch
    assert der.blank.reasons[0] == "mismatch: the Rules give den, not der"


def test_the_other_words_of_the_clause_are_abstentions_naming_the_mismatch():
    words = by_index(KATZE + [(".", "--", "PUNCT", "punct", 2, "")])

    die, katze, hund = words[0], words[1], words[4]
    for word in (die, katze, hund):
        assert word.neighbour_reasons == [CLAUSE_REASON]
        assert CLAUSE_REASON in word.blank.reasons
        assert not word.blank.suitable
    # Die is regenerated and could be a Blank on its own: the clause rule is its only reason.
    assert die.regenerated
    assert die.blank.reasons == [CLAUSE_REASON]


def test_a_phrase_whose_kasus_comes_from_a_preposition_is_unaffected():
    words = by_index(KATZE + [
        # word    lemma   pos      dep      head  morph
        ("mit",   "mit",  "ADP",   "mo",    2,    ""),
        ("dem",   "der",  "DET",   "nk",    7,    DAT_MASC),
        ("Ball",  "Ball", "NOUN",  "nk",    5,    DAT_MASC),
        (".",     "--",   "PUNCT", "punct", 2,    ""),
    ])

    dem, ball = words[6], words[7]
    assert dem.neighbour_reasons == ball.neighbour_reasons == []
    assert dem.blank.suitable
    assert words[0].neighbour_reasons == [CLAUSE_REASON]


def test_a_phrase_in_another_clause_is_unaffected():
    words = by_index(KATZE + [
        # word    lemma    pos      dep      head  morph
        (",",     "--",    "PUNCT", "punct", 2,    ""),
        ("und",   "und",   "CCONJ", "cd",    2,    ""),
        ("der",   "der",   "DET",   "nk",    8,    NOM_MASC),
        ("Mann",  "Mann",  "NOUN",  "sb",    9,    NOM_MASC),
        ("sieht", "sehen", "VERB",  "cj",    6,    FIN),
        ("die",   "der",   "DET",   "nk",    11,   "Case=Acc|Gender=Fem|Number=Sing"),
        ("Katze", "Katze", "NOUN",  "oa",    9,    "Case=Acc|Gender=Fem|Number=Sing"),
        (".",     "--",    "PUNCT", "punct", 2,    ""),
    ])

    for i in (7, 8, 10, 11):  # der Mann, die Katze under the second sieht
        assert words[i].neighbour_reasons == []
    assert words[7].blank.suitable and words[10].blank.suitable
    assert words[0].neighbour_reasons == [CLAUSE_REASON]


def test_a_sentence_without_a_mismatch_is_unchanged():
    words = by_index([
        # word    lemma    pos      dep      head  morph
        ("Die",   "der",   "DET",   "nk",    1,    NOM_FEM),
        ("Katze", "Katze", "NOUN",  "sb",    2,    NOM_FEM),
        ("sieht", "sehen", "VERB",  "ROOT",  2,    FIN),
        ("den",   "der",   "DET",   "nk",    4,    "Case=Acc|Gender=Masc|Number=Sing"),
        ("Hund",  "Hund",  "NOUN",  "oa",    2,    "Case=Acc|Gender=Masc|Number=Sing"),
        (".",     "--",    "PUNCT", "punct", 2,    ""),
    ])

    assert not any(w.mismatch for w in words.values())
    assert all(w.neighbour_reasons == [] for w in words.values())
    assert words[0].blank.suitable and words[3].blank.suitable
