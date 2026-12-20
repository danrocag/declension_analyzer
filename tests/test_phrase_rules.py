"""The Kasus, Numerus and Genus Rules, on hand-built parses."""
import pytest
from helpers import make_doc

from declension_analyzer.derivation import Context, WordRef
from declension_analyzer.explain import prose
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.rules import Genus, Kasus, Numerus

LEXICON = default_lexicon()


def derive(rows, q, hidden=()):
    return Context(make_doc(rows), LEXICON, hidden=frozenset(hidden)).derive(q)


MIT_DEM_KIND = [
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
]


# ↑895ff
def test_kasus_praeposition_mit_dem_kind():
    d = derive(MIT_DEM_KIND, Kasus(2))

    assert d.chosen == {"Dativ": "standard"}
    assert d.subrule.id == "kasus/praeposition"
    assert d.subrule.duden == "↑895ff"
    assert d.params == {"praeposition": "mit"}
    assert [(p.name, p.source.value) for p in d.premises] == [
        ("governing_preposition(Kind)", "parse-relation"),
        ("preposition_case(mit) [doc lists, ↑895ff]", "lexicon"),
        ("lemma(mit)", "given"),
    ]


# ↑895ff
def test_kasus_praeposition_names_the_preposition_by_its_lemma():
    rows = [("Mit", "mit", "ADP", "ROOT", 0, "")] + MIT_DEM_KIND[1:]  # at the start of a sentence

    assert derive(rows, Kasus(2)).params == {"praeposition": "mit"}


IN_DER_STADT = [
    # word     lemma    pos     dep     head  morph
    ("in",     "in",    "ADP",  "ROOT", 0,    ""),
    ("der",    "der",   "DET",  "nk",   2,    "Case=Dat|Gender=Fem|Number=Sing"),
    ("Stadt",  "Stadt", "NOUN", "nk",   0,    "Case=Dat|Gender=Fem|Number=Sing"),
]


# ↑895ff
def test_kasus_wechselpraeposition_aus_parse_in_der_stadt():
    d = derive(IN_DER_STADT, Kasus(2))

    assert d.chosen == {"Dativ": "standard"}
    assert d.subrule.id == "kasus/wechselpraeposition-aus-parse"
    assert d.params["wort"].i == 2  # read from Stadt, the first phrase word
    assert ("morph.Case(Stadt)", "parse-morph") in [(p.name, p.source.value) for p in d.premises]


def gebe_dem_kind(dep, case):
    """Ich gebe dem Kind ..., with Kind's label and the parser's Case on both words set by the test."""
    morph = f"Case={case}|Gender=Neut|Number=Sing"
    return [
        # word    lemma    pos     dep     head  morph
        ("Ich",   "ich",   "PRON", "sb",   1,    "Case=Nom|Number=Sing|Person=1|PronType=Prs"),
        ("gebe",  "geben", "VERB", "ROOT", 1,    "Mood=Ind|Number=Sing|Person=1|Tense=Pres|VerbForm=Fin"),
        ("dem",   "der",   "DET",  "nk",   3,    morph),
        ("Kind",  "Kind",  "NOUN", dep,    1,    morph),
    ]


# ↑199
@pytest.mark.parametrize("dep, funktion, expected", [
    ("sb", "Subjekt", "Nominativ"),
    ("oa", "Akkusativobjekt", "Akkusativ"),
    ("da", "Dativobjekt", "Dativ"),
    ("ag", "Genitivattribut", "Genitiv"),
])  # fmt: skip
def test_kasus_funktion(dep, funktion, expected):
    # The parser's Case contradicts the label, to show that the label decides.
    d = derive(gebe_dem_kind(dep, case="Gen" if expected != "Genitiv" else "Nom"), Kasus(3))

    assert d.chosen == {expected: "standard"}
    assert d.subrule.id == "kasus/funktion"
    assert d.params == {"funktion": funktion, "nomen": WordRef(3)}  # the noun, for the prose
    assert [p.source.value for p in d.premises] == ["parse-relation"]


ARBEITET_DEN_GANZEN_TAG = [
    # word       lemma       pos     dep     head  morph
    ("Er",       "er",       "PRON", "sb",   1,    "Case=Nom|Gender=Masc|Number=Sing|Person=3|PronType=Prs"),
    ("arbeitet", "arbeiten", "VERB", "ROOT", 1,    "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"),
    ("den",      "der",      "DET",  "nk",   4,    "Case=Acc|Gender=Masc|Number=Sing"),
    ("ganzen",   "ganz",     "ADJ",  "nk",   4,    "Case=Acc|Degree=Pos|Gender=Masc|Number=Sing"),
    ("Tag",      "Tag",      "NOUN", "mo",   1,    "Case=Acc|Gender=Masc|Number=Sing"),
]


def test_kasus_aus_parse_for_a_function_that_fixes_no_kasus():
    d = derive(ARBEITET_DEN_GANZEN_TAG, Kasus(4))  # mo: an adverbial, which ↑199 does not cover

    assert d.chosen == {"Akkusativ": "standard"}
    assert d.subrule.id == "kasus/aus-parse"
    assert d.params["wort"].i == 4


def test_kasus_aus_parse_reads_the_first_visible_phrase_word():
    d = derive(ARBEITET_DEN_GANZEN_TAG, Kasus(4), hidden={4})

    assert d.subrule.id == "kasus/aus-parse"
    assert d.params["wort"].i == 2  # den, since Tag is hidden
    assert [p.name for p in d.hidden] == ["morph.Case(Tag)"]


def test_kasus_undetermined_when_every_phrase_word_is_hidden():
    d = derive(IN_DER_STADT, Kasus(2), hidden={1, 2})

    assert d.chosen is None
    assert d.undetermined.kind == "evidence"
    assert [p.name for p in d.hidden] == ["morph.Case(Stadt)", "morph.Case(der)"]


def test_numerus_aus_parse_reads_the_noun_first():
    d = derive(ARBEITET_DEN_GANZEN_TAG, Numerus(4))

    assert d.chosen == {"Singular": "standard"}
    assert d.subrule.id == "numerus/aus-parse"
    assert d.params["wort"].i == 4
    assert [p.name for p in d.premises] == ["morph.Number(Tag)"]


def test_numerus_aus_parse_falls_back_to_the_next_word_when_the_noun_is_hidden():
    d = derive(ARBEITET_DEN_GANZEN_TAG, Numerus(4), hidden={4})

    assert d.chosen == {"Singular": "standard"}
    assert d.params["wort"].i == 2
    assert [p.name for p in d.hidden] == ["morph.Number(Tag)"]


def test_numerus_undetermined_when_nothing_visible_shows_it():
    d = derive(ARBEITET_DEN_GANZEN_TAG, Numerus(4), hidden={2, 3, 4})

    assert d.chosen is None
    assert d.undetermined.kind == "evidence"


DIE_KINDER_SPIELEN = [
    # word       lemma      pos     dep     head  morph
    ("Die",      "der",     "DET",  "nk",   1,    "Case=Nom|Gender=Neut|Number=Plur"),
    ("Kinder",   "Kind",    "NOUN", "sb",   2,    "Case=Nom|Gender=Neut|Number=Plur"),
    ("spielen",  "spielen", "VERB", "ROOT", 2,    "Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin"),
]


# ↑233
def test_genus_kein_genus_im_plural():
    d = derive(DIE_KINDER_SPIELEN, Genus(1))

    assert d.chosen == {"kein Genus": "standard"}
    assert d.subrule.id == "genus/kein-genus-im-plural"
    assert d.premises == []
    assert [c.question for c in d.children] == [Numerus(1)]


# ↑200
def test_genus_lexikon():
    d = derive(MIT_DEM_KIND, Genus(2))

    assert d.chosen == {"Neutrum": "standard"}
    assert d.subrule.id == "genus/lexikon"
    assert ("genus(Kind) [spaCy]", "lexicon") in [(p.name, p.source.value) for p in d.premises]


# ↑200
def test_genus_lexikon_is_not_hidden_with_the_noun():
    d = derive(MIT_DEM_KIND, Genus(2), hidden={2})

    assert d.chosen == {"Neutrum": "standard"}
    assert d.subrule.id == "genus/lexikon"


def test_genus_undetermined_when_the_lexicon_lacks_it():
    rows = [(word, lemma, pos, dep, head, morph.replace("Gender=Neut|", ""))
            for word, lemma, pos, dep, head, morph in MIT_DEM_KIND]  # fmt: skip

    d = derive(rows, Genus(2))

    assert d.chosen is None
    assert d.undetermined.kind == "lexicon"
    assert d.undetermined.reason == "the Lexicon has no Genus for Kind"


# --- Explanations ------------------------------------------------------------------------------


@pytest.mark.parametrize("rows, q, lines", [
    (MIT_DEM_KIND, Kasus(2), ["Nach „mit“ steht der Dativ."]),
    (IN_DER_STADT, Kasus(2), ["Nach „in“ steht der Dativ bei einem Ort („wo?“) und der Akkusativ bei einer "
                              "Richtung („wohin?“). Hier: Dativ."]),
    (gebe_dem_kind("sb", "Nom"), Kasus(3), ["„Kind“ ist das Subjekt („wer?“). Das Subjekt steht im Nominativ."]),
    (gebe_dem_kind("oa", "Acc"), Kasus(3),
     ["„Kind“ ist das Akkusativobjekt („wen oder was?“). Das Akkusativobjekt steht im Akkusativ."]),
    (gebe_dem_kind("da", "Dat"), Kasus(3), ["„Kind“ ist das Dativobjekt („wem?“). Das Dativobjekt steht im Dativ."]),
    (gebe_dem_kind("og", "Gen"), Kasus(3),
     ["„Kind“ ist das Genitivobjekt („wessen?“). Das Genitivobjekt steht im Genitiv."]),
    (gebe_dem_kind("ag", "Gen"), Kasus(3), ["„Kind“ ergänzt ein anderes Nomen („wessen?“). Dann steht der Genitiv."]),
    (gebe_dem_kind("pd", "Nom"), Kasus(3),
     ["„Kind“ steht nach „sein“, „werden“ oder „bleiben“. Dann steht der Nominativ."]),
    # A fact read from the parse gives no reason, so it has no line: the form's line names the Cell.
    (ARBEITET_DEN_GANZEN_TAG, Kasus(4), []),
    (ARBEITET_DEN_GANZEN_TAG, Numerus(4), []),
    (MIT_DEM_KIND, Genus(2), ["„Kind“ ist neutral („das Kind“)."]),
    (DIE_KINDER_SPIELEN, Genus(1), ["Im Plural gibt es keinen Unterschied zwischen maskulin, feminin und neutral."]),
])  # fmt: skip
def test_the_explanation_of_each_subrule(rows, q, lines):
    doc = make_doc(rows)

    assert prose(Context(doc, LEXICON).derive(q), doc) == lines
