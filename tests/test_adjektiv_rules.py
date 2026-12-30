"""The Adjektivflexion, Adjektivstamm and Adjektivform Rules, on hand-built parses, and on real parses."""
import pytest
from helpers import cells, forced_cell, make_doc

from declension_analyzer.analysis import analyze, check_blanks
from declension_analyzer.derivation import Context, WordRef
from declension_analyzer.explain import prose
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import load_model
from declension_analyzer.rules import Adjektivflexion, Adjektivform, Adjektivstamm

LEXICON = default_lexicon()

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
])  # fmt: skip
DEM, KLEINEN, EIN, ROTES = 2, 3, 5, 6
TRINKT = make_doc([
    # word      lemma     pos      dep      head  morph
    ("Er",      "er",     "PRON",  "sb",    1,    "Case=Nom|Gender=Masc|Number=Sing|Person=3|PronType=Prs"),
    ("trinkt",  "trinken", "VERB", "ROOT",  1,    "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"),
    ("kaltes",  "kalt",   "ADJ",   "nk",    3,    "Case=Acc|Degree=Pos|Gender=Neut|Number=Sing"),
    ("Wasser",  "Wasser", "NOUN",  "oa",    1,    "Case=Acc|Gender=Neut|Number=Sing"),
    (".",       "--",     "PUNCT", "punct", 1,    ""),
])  # fmt: skip
KALTES = 2
WEGEN = make_doc([
    # word      lemma      pos      dep      head  morph
    ("Wegen",   "wegen",   "ADP",   "mo",    4,    ""),
    ("des",     "der",     "DET",   "nk",    3,    "Case=Gen|Gender=Masc|Number=Sing"),
    ("starken", "stark",   "ADJ",   "nk",    3,    "Case=Gen|Degree=Pos|Gender=Masc|Number=Sing"),
    ("Windes",  "Wind",    "NOUN",  "nk",    0,    "Case=Gen|Gender=Masc|Number=Sing"),
    ("blieben", "bleiben", "VERB",  "ROOT",  4,    "Mood=Ind|Number=Plur|Person=3|Tense=Past|VerbForm=Fin"),
    ("manche",  "mancher", "DET",   "nk",    7,    "Case=Nom|Gender=Neut|Number=Plur"),
    ("kluge",   "klug",    "ADJ",   "nk",    7,    "Case=Nom|Degree=Pos|Number=Plur"),
    ("Leute",   "Leute",   "NOUN",  "sb",    4,    "Case=Nom|Number=Plur"),
    ("zu",      "zu",      "ADP",   "mo",    4,    ""),
    ("Hause",   "Haus",    "NOUN",  "nk",    8,    "Case=Dat|Gender=Neut|Number=Sing"),
    (".",       "--",      "PUNCT", "punct", 4,    ""),
])  # fmt: skip
MANCHE, KLUGE, LEUTE = 5, 6, 7
MANCHER_PFAD = make_doc([
    # word        lemma      pos      dep      head  morph
    ("mancher",   "mancher", "DET",   "nk",    2,    "Case=Nom|Gender=Masc|Number=Sing"),
    ("heimliche", "heimlich", "ADJ",  "nk",    2,    "Case=Nom|Degree=Pos|Gender=Masc|Number=Sing"),
    ("Pfad",      "Pfad",    "NOUN",  "sb",    3,    "Case=Nom|Gender=Masc|Number=Sing"),
    ("endet",     "enden",   "VERB",  "ROOT",  3,    "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"),
])  # fmt: skip


# The strong declension, from docs/german-declension.md (↑489).
STARK = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   kalter      kalte      kaltes   kalte
Akkusativ   kalten      kalte      kaltes   kalte
Dativ       kaltem      kalter     kaltem   kalten
Genitiv     kalten      kalter     kalten   kalter
"""
# The weak declension (↑490).
SCHWACH = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   kalte       kalte      kalte    kalten
Akkusativ   kalten      kalte      kalte    kalten
Dativ       kalten      kalten     kalten   kalten
Genitiv     kalten      kalten     kalten   kalten
"""
# After kein: strong in the three Cells where kein has no ending, weak everywhere else (↑491, ↑1521).
NACH_KEIN = """
            Maskulinum  Femininum  Neutrum  Plural
Nominativ   kalter      kalte      kaltes   kalten
Akkusativ   kalten      kalte      kaltes   kalten
Dativ       kalten      kalten     kalten   kalten
Genitiv     kalten      kalten     kalten   kalten
"""


def mit(art, adj="kalten", lemma="kalt", noun="Wasser"):
    """mit + an Artikelwort (or none) + an adjective + a noun. Tests force the Cell, so the morph is a placeholder."""
    rows = [("mit", "mit", "ADP", "ROOT", 0, "")]
    if art:
        rows.append((art, art, "DET", "nk", 3, "Case=Dat|Gender=Neut|Number=Sing"))
    rows += [
        (adj, lemma, "ADJ", "nk", len(rows) + 1, "Case=Dat|Degree=Pos|Gender=Neut|Number=Sing"),
        (noun, noun, "NOUN", "nk", 0, "Case=Dat|Gender=Neut|Number=Sing"),
    ]
    return make_doc(rows)


def subjekt(art, adj, noun, morph, degree="Pos"):
    """art + adj + noun as the Subjekt of a verb. Each word is (text, lemma); morph is the phrase's."""
    return make_doc([
        # word    lemma   pos     dep     head  morph
        (*art,    "DET",  "nk",   2,      morph),
        (*adj,    "ADJ",  "nk",   2,      f"{morph}|Degree={degree}" if degree else morph),
        (*noun,   "NOUN", "sb",   3,      morph),
        ("steht", "stehen", "VERB", "ROOT", 3, "Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin"),
    ])  # fmt: skip


ADJ = 1  # the adjective of subjekt
SG_MASK, SG_FEM, SG_NEUTR = (f"Case=Nom|Gender={g}|Number=Sing" for g in ("Masc", "Fem", "Neut"))
HOHE = subjekt(("Das", "der"), ("hohe", "hoch"), ("Haus", "Haus"), SG_NEUTR)
DUNKLER = subjekt(("Ein", "ein"), ("dunkler", "dunkel"), ("Wald", "Wald"), SG_MASK)
TEURES = subjekt(("Ein", "ein"), ("teures", "teuer"), ("Kleid", "Kleid"), SG_NEUTR)
MUEDEN = subjekt(("Die", "der"), ("müden", "müde"), ("Kinder", "Kind"), "Case=Nom|Gender=Neut|Number=Plur")
LILA = subjekt(("Ein", "ein"), ("lila", "lila"), ("Kleid", "Kleid"), SG_NEUTR)
ERSTE = subjekt(("Der", "der"), ("erste", "erster"), ("Zug", "Zug"), SG_MASK)
KIELER = subjekt(("Die", "der"), ("Kieler", "Kieler"), ("Innenstadt", "Innenstadt"), SG_FEM)
ACHTZIGER = subjekt(("Die", "der"), ("achtziger", "achtziger"), ("Jahre", "Jahr"), "Case=Nom|Gender=Neut|Number=Plur")


def derive(doc, q, **kwargs):
    return Context(doc, LEXICON, **kwargs).derive(q)


# --- Adjektivflexion ---------------------------------------------------------------------------


# ↑1518
def test_adjektivflexion_artikelwort_mit_endung():
    d = derive(GEBE, Adjektivflexion(KLEINEN))

    assert d.chosen == {"schwach": "standard"}
    assert d.subrule.id == "adjektivflexion/artikelwort-mit-endung"
    assert d.params == {"art": WordRef(DEM)}


# ↑1521
def test_adjektivflexion_artikelwort_ohne_endung():
    d = derive(GEBE, Adjektivflexion(ROTES))

    assert d.chosen == {"stark": "standard"}
    assert d.subrule.id == "adjektivflexion/artikelwort-ohne-endung"
    assert d.params == {"art": WordRef(EIN), "kasus": "Akkusativ", "spalte": "Neutrum"}  # for the prose


# ↑1518
def test_adjektivflexion_ohne_artikelwort():
    d = derive(TRINKT, Adjektivflexion(KALTES))

    assert d.chosen == {"stark": "standard"}
    assert d.subrule.id == "adjektivflexion/ohne-artikelwort"
    assert d.params == {}


# ↑1526
def test_adjektivflexion_schwankung():
    d = derive(WEGEN, Adjektivflexion(KLUGE))

    assert d.chosen == {"stark": "standard", "schwach": "standard"}
    assert d.subrule.id == "adjektivflexion/schwankung"
    assert d.params == {"art": WordRef(MANCHE), "numerus": "Plural"}
    assert "schwankung_after(mancher Plural) [doc lists, ↑1526]" in [p.name for p in d.premises]


def test_after_mancher_in_the_singular_the_adjective_is_only_schwach():
    # ↑1526: manche, Singular: weak (mancher heimliche Pfad).
    d = derive(MANCHER_PFAD, Adjektivflexion(1))

    assert d.chosen == {"schwach": "standard"}
    assert "schwankung_after(mancher Singular) [not in the doc lists, ↑1526]" in [p.name for p in d.premises]


# --- Adjektivstamm -----------------------------------------------------------------------------


# ↑493
def test_adjektivstamm_unveraendert():
    d = derive(GEBE, Adjektivstamm(KLEINEN))

    assert d.chosen == {"klein": "standard"}
    assert d.subrule.id == "adjektivstamm/unveraendert"
    assert d.params == {"lemma": "klein", "lemma_form": "ohne Endung"}


def test_an_adjective_without_a_degree_is_undetermined():
    doc = subjekt(("Der", "der"), ("kleine", "klein"), ("Hund", "Hund"), SG_MASK, degree=None)

    d = derive(doc, Adjektivstamm(ADJ))

    assert (d.undetermined.kind, d.undetermined.reason) == ("evidence", "the parse gives klein no reliable degree")


# ↑495
def test_adjektivstamm_hoch():
    d = derive(HOHE, Adjektivstamm(ADJ))

    assert d.chosen == {"hoh": "standard"}
    assert d.subrule.id == "adjektivstamm/hoch"
    assert d.params == {"lemma": "hoch"}
    assert derive(HOHE, Adjektivform(ADJ)).chosen == {"hohe": "standard"}


# ↑494
def test_adjektivstamm_el_tilgung():
    d = derive(DUNKLER, Adjektivstamm(ADJ))

    assert d.chosen == {"dunkl": "standard"}
    assert d.subrule.id == "adjektivstamm/el-tilgung"
    assert d.params == {"lemma": "dunkel"}
    assert derive(DUNKLER, Adjektivform(ADJ)).chosen == {"dunkler": "standard"}


def test_a_vowel_before_el_is_not_the_unstressed_el():
    doc = subjekt(("Der", "der"), ("scheele", "scheel"), ("Blick", "Blick"), SG_MASK)

    assert derive(doc, Adjektivform(ADJ)).chosen == {"scheele": "standard"}


# ↑494
def test_adjektivstamm_er_nach_diphthong():
    d = derive(TEURES, Adjektivstamm(ADJ))

    assert list(d.chosen.items()) == [("teur", "standard"), ("teuer", "standard")]  # the shortened stem first
    assert d.subrule.id == "adjektivstamm/er-nach-diphthong"
    assert d.params == {"lemma": "teuer"}
    assert list(derive(TEURES, Adjektivform(ADJ)).chosen.items()) == [("teures", "standard"), ("teueres", "standard")]


# ↑487
def test_adjektivstamm_stamm_e():
    d = derive(MUEDEN, Adjektivstamm(ADJ))

    assert d.chosen == {"müd": "standard"}
    assert d.subrule.id == "adjektivstamm/stamm-e"
    assert d.params == {"lemma": "müde"}
    assert derive(MUEDEN, Adjektivform(ADJ)).chosen == {"müden": "standard"}


@pytest.mark.parametrize("adj, lemma", [("neue", "neu"), ("blaue", "blau"), ("freie", "frei")])
def test_a_stem_ending_in_a_diphthong_without_er_is_unchanged(adj, lemma):
    doc = subjekt(("Das", "der"), (adj, lemma), ("Haus", "Haus"), SG_NEUTR)

    assert derive(doc, Adjektivform(ADJ)).chosen == {adj: "standard"}


# ↑493
def test_a_lemma_with_an_ending_loses_it_before_the_ending_of_the_cell():
    d = derive(ERSTE, Adjektivstamm(ADJ))

    assert d.chosen == {"erst": "standard"}
    assert d.subrule.id == "adjektivstamm/unveraendert"
    assert d.params == {"lemma": "erste", "lemma_form": "mit Endung"}
    assert derive(ERSTE, Adjektivform(ADJ)).chosen == {"erste": "standard"}


def test_the_candidate_forms_of_a_lemma_with_an_ending():
    blank = check_blanks(ERSTE, [ADJ], LEXICON)[0].blank

    assert blank.candidates == ["erster", "erste", "erstes", "ersten", "erstem"]


@pytest.mark.parametrize("adj, lemma, form", [
    ("US-amerikanische", "US-amerikanisch", "US-amerikanische"),
    ("Gelb-Rote", "Gelb-Rot", "Gelb-Rote"),
    ("Rote", "Rot", "rote"),  # a capital at the start alone is the sentence's or the name's, not the stem's
])  # fmt: skip
def test_capitals_inside_the_lemma_are_kept(adj, lemma, form):
    doc = subjekt(("Die", "der"), (adj, lemma), ("Karte", "Karte"), SG_FEM)

    word = {w.token.i: w for w in analyze(doc, LEXICON)}[ADJ]

    assert word.derivation.chosen == {form: "standard"}
    assert word.regenerated


# --- Komparativ and Superlativ -----------------------------------------------------------------


def gesteigert(adj, lemma, degree):
    """die + the adjective + Zahl, in the Nominativ Singular, where the schwach ending is -e."""
    return subjekt(("Die", "der"), (adj, lemma), ("Zahl", "Zahl"), SG_FEM, degree=degree)


# ↑494, ↑498, ↑499
@pytest.mark.parametrize("lemma, stems", [
    ("klein", {"kleiner": "standard"}),
    ("groß", {"größer": "standard"}),
    ("jung", {"jünger": "standard"}),
    ("bunt", {"bunter": "standard"}),  # no Umlaut
    ("dunkel", {"dunkler": "standard"}),
    ("teuer", {"teurer": "standard", "teuerer": "standard"}),
    ("rot", {"röter": "standard", "roter": "marked"}),
    ("gesund", {"gesünder": "standard", "gesunder": "standard"}),
])
def test_adjektivstamm_komparativ(lemma, stems):
    d = derive(gesteigert("x", lemma, "Cmp"), Adjektivstamm(ADJ))

    assert (d.subrule.id, d.chosen) == ("adjektivstamm/komparativ", stems)


# ↑498, ↑500
@pytest.mark.parametrize("lemma, stems", [
    ("klein", {"kleinst": "standard"}),
    ("alt", {"ältest": "standard"}),
    ("schwarz", {"schwärzest": "standard"}),
    ("warm", {"wärmst": "standard"}),
    ("dunkel", {"dunkelst": "standard"}),
    ("teuer", {"teuerst": "standard"}),
    # -est after -t, -s, -sch … with a full vowel in the last syllable
    ("bunt", {"buntest": "standard"}),
    ("berühmt", {"berühmtest": "standard"}),
    ("frisch", {"frischest": "standard"}),
    ("lieblos", {"lieblosest": "standard"}),
    ("nett", {"nettest": "standard"}),
    ("kompliziert", {"kompliziertest": "standard"}),
    ("preiswert", {"preiswertest": "standard"}),
    # -st with a reduced last syllable, and after -isch
    ("bedeutend", {"bedeutendst": "standard"}),
    ("verbreitet", {"verbreitetst": "standard"}),
    ("erbittert", {"erbittertst": "standard"}),
    ("fantastisch", {"fantastischst": "standard"}),
    # both after a full vowel
    ("neu", {"neuest": "standard", "neust": "marked"}),
    ("früh", {"frühest": "standard", "frühst": "marked"}),
    ("rot", {"rötest": "standard", "rotest": "marked"}),
    ("nass", {"nässest": "standard", "nassest": "standard"}),
])
def test_adjektivstamm_superlativ(lemma, stems):
    d = derive(gesteigert("x", lemma, "Sup"), Adjektivstamm(ADJ))

    assert (d.subrule.id, d.chosen) == ("adjektivstamm/superlativ", stems)


# ↑495, ↑501
@pytest.mark.parametrize("lemma, degree, stem", [
    ("gut", "Cmp", "besser"), ("gut", "Sup", "best"),
    ("hoch", "Cmp", "höher"), ("hoch", "Sup", "höchst"),
    ("nahe", "Cmp", "näher"), ("nah", "Sup", "nächst"),
    ("groß", "Sup", "größt"), ("viel", "Sup", "meist"),
])  # fmt: skip
def test_adjektivstamm_unregelmaessige_steigerung(lemma, degree, stem):
    d = derive(gesteigert("x", lemma, degree), Adjektivstamm(ADJ))

    assert (d.subrule.id, d.chosen) == ("adjektivstamm/unregelmaessige-steigerung", {stem: "standard"})


# ↑496
def test_a_comparative_takes_the_same_endings():
    doc = subjekt(("Ein", "ein"), ("größerer", "groß"), ("Hund", "Hund"), SG_MASK, degree="Cmp")

    word = check_blanks(doc, [ADJ], LEXICON)[0]

    assert word.derivation.chosen == {"größerer": "standard"}
    assert word.blank.suitable
    assert word.blank.candidates == ["größerer", "größere", "größeres", "größeren", "größerem"]
    assert "Das ist der Komparativ von „groß“, mit Umlaut: „größer“." in word.to_json()["blank"]["explanation"]


def test_a_less_common_stem_gives_a_marked_form():
    d = derive(gesteigert("neueste", "neu", "Sup"), Adjektivform(ADJ))

    assert d.chosen == {"neueste": "standard", "neuste": "marked"}


@pytest.mark.parametrize("adj, lemma, positiv", [("größere", "größ", "groß"), ("älteste", "älte", "alt")])
def test_a_stem_with_umlaut_as_the_lemma_is_repaired(adj, lemma, positiv):
    word = analyze(gesteigert(adj, lemma, "Cmp" if adj == "größere" else "Sup"), LEXICON)[ADJ]

    assert word.regenerated
    assert word.to_json()["lemma"] == positiv


def test_a_lemma_in_e_is_not_trusted_as_the_positiv():
    # spaCy: bekannteste, bekannte. "Superlativ von bekannte" would be wrong, though the form is right.
    d = derive(gesteigert("bekannteste", "bekannte", "Sup"), Adjektivstamm(ADJ))

    assert d.undetermined.kind == "evidence"


@pytest.mark.parametrize("adj, lemma, degree", [
    ("natürlichste", "natürlichst", "Sup"), ("größere", "größer", "Cmp"), ("meistbesuchte", "meistbesucht", "Sup"),
])  # fmt: skip
def test_a_degree_that_the_text_contradicts_is_not_used(adj, lemma, degree):
    d = derive(gesteigert(adj, lemma, degree), Adjektivstamm(ADJ))

    assert d.undetermined.kind == "evidence"


def test_the_line_of_an_irregular_degree():
    besser, best = (analyze(gesteigert(adj, "gut", degree), LEXICON)[ADJ].to_json()["explanation"]
                    for adj, degree in (("bessere", "Cmp"), ("beste", "Sup")))  # fmt: skip

    assert "Das ist der Komparativ von „gut“. Er ist unregelmäßig: „besser“." in besser
    assert "Das ist der Superlativ von „gut“. Er ist unregelmäßig: „best-“." in best


def test_a_superlative_whose_lemma_has_an_ending_keeps_its_stem():
    d = derive(gesteigert("wärmste", "wärmster", "Sup"), Adjektivform(ADJ))

    assert d.chosen == {"wärmste": "standard"}


# --- Adjektivform ------------------------------------------------------------------------------


# ↑489, ↑490
def test_adjektivform_endung():
    d = derive(GEBE, Adjektivform(KLEINEN))

    assert d.chosen == {"kleinen": "standard"}
    assert d.subrule.id == "adjektivform/endung"
    assert d.params == {"stamm": ("klein",), "flexion": ("schwach",), "endung": ("en",), "kasus": "Dativ",
                        "spalte": "Neutrum"}  # fmt: skip


def test_the_form_after_ein_without_an_ending_is_strong():
    d = derive(GEBE, Adjektivform(ROTES))

    assert d.chosen == {"rotes": "standard"}
    assert d.params == {"stamm": ("rot",), "flexion": ("stark",), "endung": ("es",), "kasus": "Akkusativ",
                        "spalte": "Neutrum"}  # fmt: skip


# ↑1526
def test_under_a_schwankung_both_forms_are_standard():
    d = derive(WEGEN, Adjektivform(KLUGE))

    assert list(d.chosen.items()) == [("kluge", "standard"), ("klugen", "standard")]
    assert d.params == {"stamm": ("klug",), "flexion": ("stark", "schwach"), "endung": ("e", "en"),
                        "kasus": "Nominativ", "spalte": "Plural"}  # fmt: skip


def test_a_schwankung_in_a_cell_where_stark_and_schwach_agree_gives_one_form():
    # ↑1526: the rank table leaves out the Dativ Plural, where both endings are -en.
    forced = forced_cell(LEUTE, "Dativ", "Plural")

    d = derive(WEGEN, Adjektivform(KLUGE), hidden=frozenset({KLUGE}), forced=forced)

    assert d.chosen == {"klugen": "standard"}


# ↑489, ↑490
@pytest.mark.parametrize("flexion, kasus, spalte, form", [
    *[("stark", *cell) for cell in cells(STARK)],
    *[("schwach", *cell) for cell in cells(SCHWACH)],
])  # fmt: skip
def test_adjektivform_endung_in_every_cell(flexion, kasus, spalte, form):
    doc, adj, noun = mit(None), 1, 2
    forced = forced_cell(noun, kasus, spalte) | {Adjektivflexion(adj): flexion}

    d = derive(doc, Adjektivform(adj), hidden=frozenset({adj}), forced=forced)

    assert d.chosen == {form: "standard"}
    assert d.params == {"stamm": ("kalt",), "flexion": (flexion,), "endung": (form[4:],), "kasus": kasus,
                        "spalte": spalte}  # fmt: skip


# ↑491, ↑1521
@pytest.mark.parametrize("kasus, spalte, form", list(cells(NACH_KEIN)))
def test_after_kein_the_adjective_is_strong_only_where_kein_has_no_ending(kasus, spalte, form):
    doc, adj, noun = mit("kein"), 2, 3

    d = derive(doc, Adjektivform(adj), hidden=frozenset({adj}), forced=forced_cell(noun, kasus, spalte))

    assert d.chosen == {form: "standard"}


# ↑466–468
@pytest.mark.parametrize("doc, form, duden", [
    (LILA, "lila", "↑466"),  # a colour adjective
    (KIELER, "Kieler", "↑467"),  # a place-name derivative keeps its capital
    (ACHTZIGER, "achtziger", "↑468"),  # a decade
])  # fmt: skip
def test_adjektivform_unveraenderlich(doc, form, duden):
    d = derive(doc, Adjektivform(ADJ))

    assert d.chosen == {form: "standard"}
    assert d.subrule.id == "adjektivform/unveraenderlich"
    assert d.params == {"lemma": form}
    assert f"invariable_adjective({form}) [doc lists, {duden}]" in [p.name for p in d.premises]
    assert d.children == []  # its Cell plays no part


# --- Explanations ------------------------------------------------------------------------------

@pytest.mark.parametrize("doc, q, line", [
    (GEBE, Adjektivform(KLEINEN), "Also: „kleinen“ = „klein“ + „-en“ (schwache Endung, Dativ Singular neutral)."),
    (LILA, Adjektivform(ADJ), "„lila“ wird nie dekliniert. Also: „lila“."),
    (GEBE, Adjektivflexion(KLEINEN),
     "„dem“ hat schon eine Endung, die den Fall zeigt. Darum bekommt das Adjektiv nur die schwache Endung."),
    (GEBE, Adjektivflexion(ROTES),
     "„ein“ hat im Akkusativ Singular neutral keine Endung. Darum zeigt das Adjektiv den Fall selbst: starke Endung."),
    (TRINKT, Adjektivflexion(KALTES),
     "Vor dem Adjektiv steht kein Artikelwort. Darum zeigt das Adjektiv den Fall selbst: starke Endung."),
    (WEGEN, Adjektivflexion(KLUGE), "Nach „manche“ im Plural sind die starke und die schwache Endung richtig."),
    (HOHE, Adjektivstamm(ADJ), "„hoch“ wird vor einer Endung zu „hoh-“."),
    (DUNKLER, Adjektivstamm(ADJ), "„dunkel“ verliert vor einer Endung das „e“: „dunkl-“."),
    (TEURES, Adjektivstamm(ADJ), "„teuer“ kann vor einer Endung das „e“ verlieren: „teur-“ oder „teuer-“."),
    (ERSTE, Adjektivstamm(ADJ), "Der Stamm von „erste“ ist „erst-“."),
    (MUEDEN, Adjektivstamm(ADJ), "Das „e“ am Ende von „müde“ verschmilzt mit der Endung: „müd-“."),
])  # fmt: skip
def test_the_explanation_of_each_subrule(doc, q, line):
    # Each Decision's line comes after those of the Decisions it asked for: its own is the last.
    assert prose(derive(doc, q), doc)[-1] == line


def test_two_correct_forms_are_both_named():
    assert prose(derive(WEGEN, Adjektivform(KLUGE)), WEGEN)[-2:] == [
        "Also: „kluge“ oder „klugen“ = „klug“ + „-e“ oder „-en“ (starke oder schwache Endung, Nominativ Plural).",
        "Beide Formen sind richtig: „kluge“ und „klugen“.",
    ]


def test_an_unchanged_stem_is_left_out_of_the_prose():
    assert prose(derive(GEBE, Adjektivstamm(KLEINEN)), GEBE) == []


def test_the_explanation_gives_the_reasons_for_the_cell_and_for_stark_or_schwach_then_the_form():
    assert prose(derive(GEBE, Adjektivform(KLEINEN)), GEBE) == [
        "„Kind“ ist das Dativobjekt („wem?“). Das Dativobjekt steht im Dativ.",
        "„Kind“ ist neutral („das Kind“).",
        "„dem“ hat schon eine Endung, die den Fall zeigt. Darum bekommt das Adjektiv nur die schwache Endung.",
        "Also: „kleinen“ = „klein“ + „-en“ (schwache Endung, Dativ Singular neutral).",
    ]


# --- Real parses -------------------------------------------------------------------------------

GEBE_SATZ = "Ich gebe dem kleinen Kind ein rotes Buch."
WOHNT_SATZ = "Er wohnt mit dem Bruder meines alten Freundes in der Stadt."
WEGEN_SATZ = "Wegen des starken Windes blieben manche kluge Leute zu Hause."


def analysed(sentence):
    return {w.token.i: w for w in analyze(load_model()(sentence), LEXICON)}


@pytest.mark.model
@pytest.mark.parametrize("sentence, i, forms, flexion", [
    (GEBE_SATZ, 3, {"kleinen": "standard"}, "adjektivflexion/artikelwort-mit-endung"),
    (GEBE_SATZ, 6, {"rotes": "standard"}, "adjektivflexion/artikelwort-ohne-endung"),
    (WOHNT_SATZ, 6, {"alten": "standard"}, "adjektivflexion/artikelwort-mit-endung"),
    (WEGEN_SATZ, 2, {"starken": "standard"}, "adjektivflexion/artikelwort-mit-endung"),
    (WEGEN_SATZ, 6, {"kluge": "standard", "klugen": "standard"}, "adjektivflexion/schwankung"),
])  # fmt: skip
def test_the_adjective_is_regenerated_and_can_be_a_blank_in_a_real_parse(sentence, i, forms, flexion):
    word = analysed(sentence)[i]

    assert word.regenerated
    assert word.derivation.chosen == forms
    assert flexion in [d.subrule.id for d in word.derivation.walk() if d.subrule]
    assert word.blank.suitable, word.blank.reasons
    assert word.blank.correct == forms


@pytest.mark.model
@pytest.mark.parametrize("sentence, i, forms, lemma", [
    ("Der erste Zug fährt nach Berlin.", 1, {"erste": "standard"}, "erste"),
    ("Er hilft dem anderen Kind.", 3, {"anderen": "standard"}, "andere"),
    ("Das ist ein besonderer Tag.", 3, {"besonderer": "standard"}, "besondere"),
])  # fmt: skip
def test_an_adjective_whose_lemma_has_an_ending_can_be_a_blank_in_a_real_parse(sentence, i, forms, lemma):
    word = analysed(sentence)[i]

    assert word.derivation.chosen == forms
    assert word.blank.suitable, word.blank.reasons
    assert word.to_exercise_json()["lemma"] == lemma


@pytest.mark.model
def test_an_ordinal_in_digits_is_no_declined_word_in_a_real_parse():
    words = analysed("Das Haus stammt aus dem 19. Jahrhundert.")

    assert 5 not in words
    assert words[4].blank.suitable, words[4].blank.reasons


@pytest.mark.model
def test_the_candidate_forms_of_kleinen():
    blank = analysed(GEBE_SATZ)[3].blank

    assert blank.candidates == ["kleiner", "kleine", "kleines", "kleinen", "kleinem"]
    assert blank.distractors == ["kleiner", "kleine", "kleines", "kleinem"]
    assert blank.cells_without_form == []


@pytest.mark.model
def test_dem_and_kleinen_as_the_blanks_of_one_exercise():
    # The Numerus comes from Kind, the Kasus from the Dativobjekt.
    dem, kleinen = check_blanks(load_model()(GEBE_SATZ), [2, 3], LEXICON)

    assert (dem.blank.suitable, kleinen.blank.suitable) == (True, True)
    explanation = kleinen.blank.to_json()["explanation"]
    assert explanation == [
        "„Kind“ ist das Dativobjekt („wem?“). Das Dativobjekt steht im Dativ.",
        "„Kind“ ist neutral („das Kind“).",
        "„dem“ hat schon eine Endung, die den Fall zeigt. Darum bekommt das Adjektiv nur die schwache Endung.",
        "Also: „kleinen“ = „klein“ + „-en“ (schwache Endung, Dativ Singular neutral).",
    ]


@pytest.mark.model
def test_with_kind_hidden_too_nothing_shows_the_numerus():
    words = check_blanks(load_model()(GEBE_SATZ), [2, 3, 4], LEXICON)

    assert [w.blank.suitable for w in words] == [False, False, False]
    for word in words[:2]:
        assert word.blank.reasons == [
            "cannot be derived as a Blank: Numerus(___): nothing visible in the phrase shows the Numerus"
        ]
