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

ADJEKTIVFLEXION_SCHWANKUNG = Subrule("adjektivflexion/schwankung", "↑1526",
                                     "{value}: after {art} in the {numerus}, both are standard")  # fmt: skip
ADJEKTIVFLEXION_OHNE_ARTIKELWORT = Subrule("adjektivflexion/ohne-artikelwort", "↑1518",
                                           "{value}: no Artikelwort precedes it, so it carries the ending "
                                           "(Hauptmerkmalträger)")  # fmt: skip
ADJEKTIVFLEXION_MIT_ENDUNG = Subrule("adjektivflexion/artikelwort-mit-endung", "↑1518",
                                     "{value}: {art} before it already carries the ending "
                                     "(Hauptmerkmalträger)")  # fmt: skip
ADJEKTIVFLEXION_OHNE_ENDUNG = Subrule("adjektivflexion/artikelwort-ohne-endung", "↑1521",
                                      "{value}: {art} before it has no ending, so the adjective carries it "
                                      "(Hauptmerkmalträger)")  # fmt: skip


@rule(Adjektivflexion)
def adjektivflexion(q, ctx):
    adj = ctx.doc[q.tok]
    art = ctx.fact(parse.artikelwort_before(adj))
    if art is None:
        return ctx.decide(STARK, ADJEKTIVFLEXION_OHNE_ARTIKELWORT)
    numerus = ctx.ask(Numerus(ctx.fact(parse.head_noun(adj)).i))
    if ctx.fact(ctx.lexicon.schwankung_after(ctx.doc[art.i], numerus)):
        return ctx.decide(dict.fromkeys(FLEXIONEN, "standard"), ADJEKTIVFLEXION_SCHWANKUNG,
                          art=art, numerus=numerus)  # fmt: skip
    if ctx.ask(HatEndung(art.i)):
        return ctx.decide(SCHWACH, ADJEKTIVFLEXION_MIT_ENDUNG, art=art)
    ctx.decide(STARK, ADJEKTIVFLEXION_OHNE_ENDUNG, art=art)


ADJEKTIVSTAMM_HOCH = Subrule("adjektivstamm/hoch", "↑495", "{value}: {lemma} becomes hoh- before an ending")
ADJEKTIVSTAMM_EL = Subrule("adjektivstamm/el-tilgung", "↑494", "{value}: {lemma} drops the e of -el before an ending")
ADJEKTIVSTAMM_ER_NACH_DIPHTHONG = Subrule("adjektivstamm/er-nach-diphthong", "↑494",
                                          "{value}: after a diphthong, {lemma} may drop the e of -er "
                                          "before an ending")  # fmt: skip
ADJEKTIVSTAMM_STAMM_E = Subrule("adjektivstamm/stamm-e", "↑487",
                                "{value}: the final e of {lemma} merges with the ending")  # fmt: skip
#: An empty template: the form's own line already shows the stem.
ADJEKTIVSTAMM_UNVERAENDERT = Subrule("adjektivstamm/unveraendert", "↑493", "")


@rule(Adjektivstamm)
def adjektivstamm(q, ctx):
    adj = ctx.doc[q.tok]
    degree = ctx.fact(parse.degree(adj))
    lemma = ctx.fact(parse.lemma(adj)).lower()
    if degree is None:
        ctx.undetermined(UndeterminedKind.EVIDENCE, f"the parser gives {lemma} no degree")
    if degree != POSITIV:
        ctx.undetermined(UndeterminedKind.RULE, f"no Subrule for the {degree} yet")
    if lemma == "hoch":
        return ctx.decide("hoh", ADJEKTIVSTAMM_HOCH, lemma=lemma)
    if _unbetontes_el(lemma):
        return ctx.decide(lemma[:-2] + "l", ADJEKTIVSTAMM_EL, lemma=lemma)
    if lemma.endswith("er") and lemma[:-2].endswith(DIPHTHONGE):
        return ctx.decide(dict.fromkeys((lemma[:-2] + "r", lemma), "standard"), ADJEKTIVSTAMM_ER_NACH_DIPHTHONG,
                          lemma=lemma)  # fmt: skip
    if lemma.endswith("e"):
        return ctx.decide(lemma[:-1], ADJEKTIVSTAMM_STAMM_E, lemma=lemma)
    ctx.decide(lemma, ADJEKTIVSTAMM_UNVERAENDERT, lemma=lemma)


ADJEKTIVFORM_UNVERAENDERLICH = Subrule("adjektivform/unveraenderlich", "↑466–467",
                                       "{value} = {lemma}, which never inflects")  # fmt: skip
ADJEKTIVFORM_ENDUNG = Subrule("adjektivform/endung", "↑489, ↑490",
                              "{value} = {stamm} + {endung} for the {kasus} {spalte}")  # fmt: skip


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
    ctx.decide(forms, ADJEKTIVFORM_ENDUNG, stamm=" / ".join(staemme),
               endung=" / ".join(f"{flexion} -{endung}" for flexion, endung in endungen.items()),
               kasus=cell.kasus, spalte=cell.spalte)  # fmt: skip


def _unbetontes_el(lemma: str) -> bool:
    """Whether the lemma ends in an unstressed -el (dunkel): a consonant before it, and a vowel earlier.

    Spelling shows stress only in part: a vowel right before the e (scheel, viel) rules it out, but a
    stressed -el after a consonant (fidel, parallel) looks unstressed.
    """
    stamm = lemma.removesuffix("el")
    return stamm != lemma and bool(stamm) and stamm[-1] not in VOKALE and any(c in VOKALE for c in stamm)
