"""A sentence as JSON: the exercise array, and (--debug) every word with a role and its full Derivation."""
from helpers import make_doc

from declension_analyzer.analysis import check_blanks, exercise
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import sentence_debug_json, sentence_json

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
    (".",       "--",    "PUNCT", "punct", 1,    ""),
])
# The parser's mistake from the spec: it makes Hund the Akkusativobjekt.
KATZE = make_doc([
    # word    lemma    pos      dep      head  morph
    ("Die",   "der",   "DET",   "nk",    1,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("Katze", "Katze", "NOUN",  "sb",    2,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("sieht", "sehen", "VERB",  "ROOT",  2,    "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"),
    ("der",   "der",   "DET",   "nk",    4,    "Case=Nom|Gender=Masc|Number=Sing"),
    ("Hund",  "Hund",  "NOUN",  "oa",    2,    "Case=Nom|Gender=Masc|Number=Sing"),
    (".",     "--",    "PUNCT", "punct", 2,    ""),
])


def words(doc):
    return {w["observed"]: w for w in sentence_debug_json(doc, default_lexicon())["words"]}


def test_every_word_says_whether_the_exercise_chose_it():
    sentence = sentence_debug_json(GEBE, default_lexicon())

    assert [(w["observed"], w["in_exercise"]) for w in sentence["words"]] == [
        ("Ich", False), ("dem", True), ("kleinen", True), ("Kind", False),
        ("ein", True), ("rotes", True), ("Buch", False),
    ]  # fmt: skip
    assert list(sentence["words"][1])[:5] == ["token", "observed", "role", "lemma", "in_exercise"]


def test_every_word_with_a_role_is_analysed():
    sentence = sentence_debug_json(GEBE, default_lexicon())

    assert sentence["text"] == "Ich gebe dem kleinen Kind ein rotes Buch ."
    assert [(w["token"], w["observed"], w["role"], w["lemma"]) for w in sentence["words"]] == [
        (0, "Ich", "Pronomen", "ich"),
        (2, "dem", "Artikelwort", "der"),
        (3, "kleinen", "Adjektiv", "klein"),
        (4, "Kind", "Substantiv", "Kind"),
        (5, "ein", "Artikelwort", "ein"),
        (6, "rotes", "Adjektiv", "rot"),
        (7, "Buch", "Substantiv", "Buch"),
    ]


def test_the_definite_article_is_regenerated():
    dem = words(GEBE)["dem"]

    assert dem["forms"] == {"dem": "standard"}
    assert dem["regenerated"] is True


def test_the_derivation_as_json():
    derivation = words(GEBE)["dem"]["derivation"]

    assert {k: v for k, v in derivation.items() if k != "children"} == {
        "question": "Artikelwortform(dem)",
        "chosen": {"dem": "standard"},
        "undetermined": None,
        "subrule": "artikelwortform/der",
        "duden": "↑384",
        "params": {"kasus": "Dativ", "spalte": "Neutrum"},
        "premises": [
            {"fact": "artikelwort_type(der) [doc lists, ↑384]", "value": "der", "source": "lexicon", "token": 2},
            {"fact": "head_noun(dem)", "value": "Kind", "source": "parse-relation", "token": 2},
        ],
        "hidden": [],
    }
    kasus, numerus, genus = derivation["children"]
    assert kasus == {
        "question": "Kasus(Kind)",
        "chosen": {"Dativ": "standard"},
        "undetermined": None,
        "subrule": "kasus/funktion",
        "duden": "↑199",
        "params": {"funktion": "Dativobjekt", "nomen": "Kind"},
        "premises": [{"fact": "funktion(Kind)", "value": "Dativobjekt", "source": "parse-relation", "token": 4}],
        "hidden": [],
        "children": [],
    }
    assert (numerus["subrule"], numerus["params"]) == ("numerus/aus-parse", {"wort": "Kind"})
    assert genus["subrule"] == "genus/lexikon"
    # A Decision shared by several Decisions appears in full under each.
    assert genus["children"] == [numerus]


def test_words_whose_question_has_no_rule_yet_are_undetermined():
    others = {observed: w for observed, w in words(GEBE).items() if observed not in ("dem", "kleinen", "ein", "rotes")}
    assert list(others) == ["Ich", "Kind", "Buch"]

    assert {observed: w["forms"] for observed, w in others.items()} == dict.fromkeys(others)
    assert {w["regenerated"] for w in others.values()} == {False}
    assert {w["derivation"]["undetermined"]["kind"] for w in others.values()} == {"rule"}
    assert others["Ich"]["derivation"]["undetermined"]["reason"] == "no Rule for Pronomenform yet"


def test_a_form_that_is_not_regenerated():
    der = words(KATZE)["der"]

    assert der["forms"] == {"den": "standard"}
    assert der["regenerated"] is False


def test_a_capital_at_the_start_of_the_sentence_still_regenerates():
    die = words(KATZE)["Die"]

    assert die["forms"] == {"Die": "standard"}
    assert die["regenerated"] is True
    assert die["derivation"]["chosen"] == {"die": "standard"}, "the Derivation shows what the Rules give"


# A capital from a name and from the polite Ihr, neither at the start of the sentence.
CAPITALS = make_doc([
    # word          lemma        pos      dep      head  morph
    ("Die",         "der",       "DET",   "nk",    1,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("Katze",       "Katze",     "NOUN",  "sb",    2,    "Case=Nom|Gender=Fem|Number=Sing"),
    ("sieht",       "sehen",     "VERB",  "ROOT",  2,    "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"),
    ("mit",         "mit",       "ADP",   "mo",    2,    ""),
    ("Ihrem",       "ihr",       "DET",   "nk",    6,    "Case=Dat|Gender=Neut|Number=Sing|Poss=Yes"),
    ("Kleinen",     "klein",     "ADJ",   "nk",    6,    "Case=Dat|Degree=Pos|Gender=Neut|Number=Sing"),
    ("Kind",        "Kind",      "NOUN",  "nk",    3,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("das",         "der",       "DET",   "nk",    8,    "Case=Acc|Gender=Neut|Number=Sing"),
    ("Buch",        "Buch",      "NOUN",  "oa",    2,    "Case=Acc|Gender=Neut|Number=Sing"),
    (".",           "--",        "PUNCT", "punct", 2,    ""),
])


def test_the_observed_form_is_exactly_one_of_the_candidates_and_correct_forms():
    blanks = [piece for piece in sentence_json(CAPITALS, default_lexicon()) if isinstance(piece, dict)]

    assert [b["observed"] for b in blanks] == ["Die", "Ihrem", "Kleinen", "das"]
    for b in blanks:
        assert b["observed"] in b["candidates"]
        assert b["observed"] in b["correct"]
        assert set(b["correct"]) <= set(b["candidates"])
    kleinen = blanks[2]
    assert kleinen["candidates"] == ["Kleiner", "Kleine", "Kleines", "Kleinen", "Kleinem"]
    assert kleinen["lemma"] == "klein"
    assert kleinen["explanation"][-1].startswith("Also: „kleinen“ = „klein“ + „-en“")

    debug = words(CAPITALS)["Kleinen"]
    assert debug["forms"] == debug["blank"]["correct"] == {"Kleinen": "standard"}
    assert debug["blank"]["candidates"] == kleinen["candidates"]


def test_every_word_has_a_blank_section():
    dem = words(GEBE)["dem"]

    assert dem["blank"] == {
        "suitable": True,
        "reasons": [],
        "candidates": ["der", "die", "das", "den", "dem", "des"],
        "correct": {"dem": "standard"},
        "cells_without_form": [],
        "explanation": [
            "„Kind“ ist das Dativobjekt („wem?“). Das Dativobjekt steht im Dativ.",
            "„Kind“ ist neutral („das Kind“).",
            "Also: „dem“ = bestimmter Artikel, Dativ Singular neutral.",
        ],
        "topics": ["artikelwortform/der", "kasus/funktion", "numerus/aus-parse", "genus/lexikon"],
    }
    ein = words(GEBE)["ein"]["blank"]
    assert ein["suitable"] is True
    assert ein["cells_without_form"] == [
        {"cell": f"{kasus} Plural", "kind": "grammar",
         "reason": "the grammar has no form here (artikelwortform/ein-ohne-plural)"}
        for kasus in ("Nominativ", "Akkusativ", "Dativ", "Genitiv")
    ]  # fmt: skip


# --- The default output: the sentence as an array of text and Blanks --------------------------


def test_the_sentence_reads_as_text_and_blanks():
    sentence = sentence_json(GEBE, default_lexicon())

    assert [piece if isinstance(piece, str) else piece["observed"] for piece in sentence] == [
        "Ich gebe ", "dem", " ", "kleinen", " Kind ", "ein", " ", "rotes", " Buch .",
    ]  # fmt: skip


def test_a_blank_holds_only_what_an_exercise_needs():
    dem = sentence_json(GEBE, default_lexicon())[1]

    assert dem == {
        "observed": "dem",
        "lemma": "der",
        "role": "Artikelwort",
        "correct": {"dem": "standard"},
        "candidates": ["der", "die", "das", "den", "dem", "des"],
        "explanation": [
            "„Kind“ ist das Dativobjekt („wem?“). Das Dativobjekt steht im Dativ.",
            "„Kind“ ist neutral („das Kind“).",
            "Also: „dem“ = bestimmter Artikel, Dativ Singular neutral.",
        ],
        "topics": ["artikelwortform/der", "kasus/funktion", "numerus/aus-parse", "genus/lexikon"],
    }


def test_the_blanks_are_those_of_the_whole_exercise():
    sentence = sentence_json(GEBE, default_lexicon())

    chosen = [word.token.i for word in exercise(GEBE, default_lexicon())]
    assert [piece for piece in sentence if isinstance(piece, dict)] == [
        word.to_exercise_json() for word in check_blanks(GEBE, chosen, default_lexicon())
    ]


def test_a_word_that_is_no_blank_is_part_of_the_text():
    # The clause rule makes every word of KATZE an Abstention.
    assert sentence_json(KATZE, default_lexicon()) == ["Die Katze sieht der Hund ."]
