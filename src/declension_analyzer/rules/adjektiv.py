"""The Rules for attributive adjectives: stark or schwach, the stem, and the forms.

An adjective is schwach exactly when an Artikelwort with an ending precedes it; otherwise it carries
the ending itself (it is the Hauptmerkmalträger) and is stark (↑1518, ↑1521).
"""
from declension_analyzer import parse
from declension_analyzer.derivation import Subrule, UndeterminedKind, rule
from declension_analyzer.rules import Adjektivflexion, Adjektivform, Adjektivstamm, HatEndung, Numerus
from declension_analyzer.rules.paradigm import cell_of
from declension_analyzer.rules.tables import ADJEKTIV_ENDUNGEN, FLEXIONEN, SCHWACH, STARK

#: The degree whose stems this slice builds (Komparativ and Superlativ are out of scope).
POSITIV = "Positiv"
VOKALE = frozenset("aeiouäöüy")
#: The diphthongs after which the stem -er is mostly shortened (teuer, sauer, ungeheuer; ↑494).
DIPHTHONGE = ("au", "äu", "eu", "ai", "ei")

# The lines explain the Hauptmerkmalträger without naming it: the ending that shows the Fall comes once.
ADJEKTIVFLEXION_SCHWANKUNG = Subrule("adjektivflexion/schwankung", "↑1526",
                                     "Nach {art:zitat} im {numerus} sind die starke und die schwache Endung "
                                     "richtig.")  # fmt: skip
ADJEKTIVFLEXION_OHNE_ARTIKELWORT = Subrule("adjektivflexion/ohne-artikelwort", "↑1518",
                                           "Vor dem Adjektiv steht kein Artikelwort. Darum zeigt das Adjektiv den "
                                           "Fall selbst: starke Endung.")  # fmt: skip
ADJEKTIVFLEXION_MIT_ENDUNG = Subrule("adjektivflexion/artikelwort-mit-endung", "↑1518",
                                     "{art:zitat} hat schon eine Endung, die den Fall zeigt. Darum bekommt das "
                                     "Adjektiv nur die schwache Endung.")  # fmt: skip
ADJEKTIVFLEXION_OHNE_ENDUNG = Subrule("adjektivflexion/artikelwort-ohne-endung", "↑1521",
                                      "{art:zitat} hat im {kasus} {spalte:spalte} keine Endung. Darum zeigt das "
                                      "Adjektiv den Fall selbst: starke Endung.")  # fmt: skip


@rule(Adjektivflexion)
def adjektivflexion(q, ctx):
    adj = ctx.doc[q.tok]
    art = ctx.fact(parse.artikelwort_before(adj))
    if art is None:
        return ctx.decide(STARK, ADJEKTIVFLEXION_OHNE_ARTIKELWORT)
    noun = ctx.fact(parse.head_noun(adj)).i
    numerus = ctx.ask(Numerus(noun))
    if ctx.fact(ctx.lexicon.schwankung_after(ctx.doc[art.i], numerus)):
        return ctx.decide(dict.fromkeys(FLEXIONEN, "standard"), ADJEKTIVFLEXION_SCHWANKUNG,
                          art=art, numerus=numerus)  # fmt: skip
    if ctx.ask(HatEndung(art.i)):
        return ctx.decide(SCHWACH, ADJEKTIVFLEXION_MIT_ENDUNG, art=art)
    cell = cell_of(ctx, noun)  # already asked by HatEndung; the prose names the Cell without an ending
    ctx.decide(STARK, ADJEKTIVFLEXION_OHNE_ENDUNG, art=art, kasus=cell.kasus, spalte=cell.spalte)


ADJEKTIVSTAMM_HOCH = Subrule("adjektivstamm/hoch", "↑495", "{lemma:zitat} wird vor einer Endung zu {value:stamm}.")
ADJEKTIVSTAMM_EL = Subrule("adjektivstamm/el-tilgung", "↑494",
                           "{lemma:zitat} verliert vor einer Endung das „e“: {value:stamm}.")  # fmt: skip
ADJEKTIVSTAMM_ER_NACH_DIPHTHONG = Subrule("adjektivstamm/er-nach-diphthong", "↑494",
                                          "{lemma:zitat} kann vor einer Endung das „e“ verlieren: "
                                          "{value:stamm}.")  # fmt: skip
ADJEKTIVSTAMM_STAMM_E = Subrule("adjektivstamm/stamm-e", "↑487",
                                "Das „e“ am Ende von {lemma:zitat} verschmilzt mit der Endung: {value:stamm}.")  # fmt: skip
OHNE_ENDUNG, MIT_ENDUNG = "ohne Endung", "mit Endung"
#: No line for a lemma without an ending: the form's own line already shows the stem.
ADJEKTIVSTAMM_UNVERAENDERT = Subrule("adjektivstamm/unveraendert", "↑493", {
    OHNE_ENDUNG: "",
    MIT_ENDUNG: "Der Stamm von {lemma:zitat} ist {value:stamm}.",
}, by="lemma_form")  # fmt: skip


@rule(Adjektivstamm)
def adjektivstamm(q, ctx):
    adj = ctx.doc[q.tok]
    degree = ctx.fact(parse.degree(adj))
    lemma = _ohne_satzanfang(ctx.fact(parse.lemma(adj)))
    if degree is None:
        ctx.undetermined(UndeterminedKind.EVIDENCE, f"the parser gives {lemma} no degree")
    if degree != POSITIV:
        ctx.undetermined(UndeterminedKind.RULE, f"no Subrule for the {degree} yet")
    if stamm := ctx.fact(parse.stem(adj)):
        return ctx.decide(stamm, ADJEKTIVSTAMM_UNVERAENDERT, lemma=lemma, lemma_form=MIT_ENDUNG)
    if lemma == "hoch":
        return ctx.decide("hoh", ADJEKTIVSTAMM_HOCH, lemma=lemma)
    if _unbetontes_el(lemma):
        return ctx.decide(lemma[:-2] + "l", ADJEKTIVSTAMM_EL, lemma=lemma)
    if lemma.endswith("er") and lemma[:-2].endswith(DIPHTHONGE):
        return ctx.decide(dict.fromkeys((lemma[:-2] + "r", lemma), "standard"), ADJEKTIVSTAMM_ER_NACH_DIPHTHONG,
                          lemma=lemma)  # fmt: skip
    if lemma.endswith("e"):
        return ctx.decide(lemma[:-1], ADJEKTIVSTAMM_STAMM_E, lemma=lemma)
    ctx.decide(lemma, ADJEKTIVSTAMM_UNVERAENDERT, lemma=lemma, lemma_form=OHNE_ENDUNG)


ADJEKTIVFORM_UNVERAENDERLICH = Subrule("adjektivform/unveraenderlich", "↑466–468",
                                       "{lemma:zitat} wird nie dekliniert. Also: {value:zitat}.")  # fmt: skip
ADJEKTIVFORM_ENDUNG = Subrule("adjektivform/endung", "↑489, ↑490",
                              "Also: {value:zitat} = {stamm:zitat} + {endung:endung} ({flexion:flexion} Endung, "
                              "{kasus} {spalte:spalte}).")  # fmt: skip


@rule(Adjektivform)
def adjektivform(q, ctx):
    adj = ctx.doc[q.tok]
    if ctx.fact(ctx.lexicon.invariable_adjective(adj)):
        lemma = ctx.fact(parse.lemma(adj))  # as it is: the place-name derivatives keep their capital
        return ctx.decide(lemma, ADJEKTIVFORM_UNVERAENDERLICH, lemma=lemma)
    cell = cell_of(ctx, ctx.fact(parse.head_noun(adj)).i)
    staemme = ctx.ask_all(Adjektivstamm(q.tok))
    flexionen = ctx.ask_all(Adjektivflexion(q.tok))
    endungen = {flexion: ADJEKTIV_ENDUNGEN[flexion][cell.kasus, cell.spalte] for flexion in flexionen}
    forms = {stamm + endung: "standard" for stamm in staemme for endung in endungen.values()}
    ctx.decide(forms, ADJEKTIVFORM_ENDUNG, stamm=tuple(staemme), flexion=tuple(endungen),
               endung=tuple(endungen.values()), kasus=cell.kasus, spalte=cell.spalte)  # fmt: skip


def _ohne_satzanfang(lemma: str) -> str:
    """The lemma in lower case, unless it has a capital after its first letter (US-amerikanisch, Gelb-Rot)."""
    return lemma if any(ch.isupper() for ch in lemma[1:]) else lemma.lower()


def _unbetontes_el(lemma: str) -> bool:
    """Whether the lemma ends in an unstressed -el (dunkel): a consonant before it, and a vowel earlier.

    Spelling shows stress only in part: a vowel right before the e (scheel, viel) rules it out, but a
    stressed -el after a consonant (fidel, parallel) looks unstressed.
    """
    stamm = lemma.removesuffix("el")
    return stamm != lemma and bool(stamm) and stamm[-1] not in VOKALE and any(c in VOKALE for c in stamm)
