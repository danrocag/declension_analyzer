"""Step 7: choosing each sentence's Exercise, per noun phrase (ADR 0002), on hand-built parses."""
from itertools import combinations

from helpers import make_doc

from declension_analyzer import explain, parse
from declension_analyzer.analysis import analyze, check_blanks, exercise
from declension_analyzer.lexicon import default_lexicon

LEXICON = default_lexicon()

DAT_SING = "Case=Dat|Gender=Neut|Number=Sing"
KLEINEN = "Case=Dat|Degree=Pos|Gender=Neut|Number=Sing"


def phrase(*rows):
    """mit + one phrase whose words are given as (word, lemma, pos, morph); the noun is the NOUN row."""
    noun = 1 + next(i for i, row in enumerate(rows) if row[2] == "NOUN")
    return make_doc([("mit", "mit", "ADP", "ROOT", 0, "")] + [
        (word, lemma, pos, "nk", 0 if pos == "NOUN" else noun, morph) for word, lemma, pos, morph in rows
    ])  # fmt: skip


def blanks(words):
    return [w.token.text for w in words]


def test_a_tie_goes_to_the_words_that_come_first():
    # Kind does not show its Numerus, so dem and kleinen cannot both be hidden: each shows it for the other.
    doc = phrase(
        ("dem", "der", "DET", DAT_SING),
        ("kleinen", "klein", "ADJ", KLEINEN),
        ("Kind", "Kind", "NOUN", "Case=Dat|Gender=Neut"),
    )
    assert not all(w.blank.suitable for w in check_blanks(doc, [1, 2], LEXICON))

    assert blanks(exercise(doc, LEXICON)) == ["dem"]


def test_a_tie_keeps_the_noun_visible(toy_noun_rule):
    # A hand-built phrase with the adjective after the noun, so that the noun comes before the other pair.
    # Hiding all three leaves nothing that shows the Numerus; every pair is solvable.
    doc = phrase(
        ("dem", "der", "DET", DAT_SING),
        ("Kind", "Kind", "NOUN", DAT_SING),
        ("kleinen", "klein", "ADJ", KLEINEN),
    )
    assert not all(w.blank.suitable for w in check_blanks(doc, [1, 2, 3], LEXICON))
    assert all(w.blank.suitable for w in check_blanks(doc, [1, 2], LEXICON))

    assert blanks(exercise(doc, LEXICON)) == ["dem", "kleinen"]


GEBE = make_doc([
    # word      lemma    pos      dep      head  morph
    ("Ich",     "ich",   "PRON",  "sb",    1,    "Case=Nom|Number=Sing|Person=1|PronType=Prs"),
    ("gebe",    "geben", "VERB",  "ROOT",  1,    "Mood=Ind|Number=Sing|Person=1|Tense=Pres|VerbForm=Fin"),
    ("dem",     "der",   "DET",   "nk",    4,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("kleinen", "klein", "ADJ",   "nk",    4,    "Case=Dat|Degree=Pos|Gender=Neut|Number=Sing"),
    ("Kind",    "Kind",  "NOUN",  "da",    1,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("ein",     "ein",   "DET",   "nk",    7,    "Case=Acc|Gender=Neut|Number=Sing"),
    ("rotes",   "rot",   "ADJ",   "nk",    7,    "Case=Acc|Degree=Pos|Gender=Neut|Number=Sing"),
    ("Buch",    "Buch",  "NOUN",  "oa",    1,    "Case=Acc|Gender=Neut|Number=Sing"),
    ("mit",     "mit",   "ADP",   "mo",    1,    ""),
    ("dem",     "der",   "DET",   "nk",    11,   "Case=Dat|Gender=Masc|Number=Sing"),
    ("alten",   "alt",   "ADJ",   "nk",    11,   "Case=Dat|Degree=Pos|Gender=Masc|Number=Sing"),
    ("Freund",  "Freund", "NOUN", "nk",    8,    "Case=Dat|Gender=Masc|Number=Sing"),
    (".",       "--",    "PUNCT", "punct", 1,    ""),
])


def test_the_exercise_is_the_union_of_the_phrases_judged_together():
    words = exercise(GEBE, LEXICON)

    # Today's Rules have no noun Blanks: every suitable Artikelwort and adjective of a phrase is chosen.
    assert [w.token.i for w in words] == [2, 3, 5, 6, 9, 10]
    hidden = frozenset({2, 3, 5, 6, 9, 10})
    assert all(w.blank.hidden == hidden and w.blank.suitable for w in words)


def test_phrases_are_independent(toy_noun_rule):
    """Hiding every other phrase leaves each phrase's masked Derivations unchanged (ADR 0002)."""
    doc = GEBE
    declined = [w.token for w in analyze(doc, LEXICON)]
    phrases = {}
    for tok in declined:
        if head := parse.head_noun(tok):
            phrases.setdefault(head.value.i, []).append(tok.i)
    assert len(phrases) == 3

    def masked(hidden, words):
        judged = {w.token.i: w.blank for w in check_blanks(doc, hidden, LEXICON)}
        return [(explain.to_json(judged[i].masked, doc), judged[i].candidates) for i in words]

    for noun, words in phrases.items():
        others = [i for other, ids in phrases.items() if other != noun for i in ids]
        for size in range(1, len(words) + 1):
            for subset in combinations(words, size):
                assert masked(list(subset), subset) == masked(list(subset) + others, subset), (noun, subset)
