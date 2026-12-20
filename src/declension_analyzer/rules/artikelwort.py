"""The Rules for Artikelwörter: their forms, and whether they carry an ending in their Cell.

The Lexicon gives each Artikelwort its type (↑355): der; the dieser type (dieser, jener, jeder,
welcher, mancher, solcher), the stem plus the dieser endings; or the ein type (ein, kein and the
possessives), the lemma plus the same endings with none in three Cells. unser and euer are out of
scope: the Lexicon gives them no type, so their Decisions are Undetermined (rule).
"""
from declension_analyzer import parse
from declension_analyzer.derivation import Subrule, UndeterminedKind, rule
from declension_analyzer.rules import Artikelwortform, HatEndung, Numerus
from declension_analyzer.rules.paradigm import cell_of
from declension_analyzer.rules.tables import DER, DIESER_ENDUNGEN, EIN_ENDUNGEN, KEINE_ENDUNG, PLURAL

#: The types of Artikelwort the Lexicon gives (artikelwort_type).
DER_TYP, DIESER_TYP, EIN_TYP = "der", "dieser", "ein"
#: The indefinite article, the one ein-type word without a Plural (↑441, ↑444).
EIN = "ein"


def _no_subrule(ctx, art):
    lemma = ctx.fact(parse.lemma(art))
    ctx.undetermined(UndeterminedKind.RULE, f"no Subrule for the Artikelwort {lemma} yet")


def _endung(endung: str) -> str:
    """An ending as the prose shows it: -en, or no ending."""
    return f"-{endung}" if endung else "no ending"


ARTIKELWORTFORM_DER = Subrule("artikelwortform/der", "↑384", "{value} = the definite article in the {kasus} {spalte}")
ARTIKELWORTFORM_DIESER = Subrule("artikelwortform/dieser-typ", "↑355",
                                 "{value} = {stamm} + {endung} for the {kasus} {spalte} (dieser type)")  # fmt: skip
ARTIKELWORTFORM_EIN_OHNE_PLURAL = Subrule("artikelwortform/ein-ohne-plural", "↑441",
                                          "{value}: the indefinite article ein has no Plural")  # fmt: skip
ARTIKELWORTFORM_EIN = Subrule("artikelwortform/ein-typ", "↑355, ↑447",
                              "{value} = {lemma} + {endung} for the {kasus} {spalte} (ein type)")  # fmt: skip


@rule(Artikelwortform)
def artikelwortform(q, ctx):
    art = ctx.doc[q.tok]
    typ = ctx.fact(ctx.lexicon.artikelwort_type(art))
    if typ == DER_TYP:
        cell = cell_of(ctx, ctx.fact(parse.head_noun(art)).i)
        return ctx.decide(DER[cell.kasus, cell.spalte], ARTIKELWORTFORM_DER, kasus=cell.kasus, spalte=cell.spalte)
    if typ not in (DIESER_TYP, EIN_TYP):
        return _no_subrule(ctx, art)
    lemma = ctx.fact(parse.lemma(art)).lower()
    noun = ctx.fact(parse.head_noun(art)).i
    if typ == DIESER_TYP:
        stamm = lemma.removesuffix("er")
        cell = cell_of(ctx, noun)
        endung = DIESER_ENDUNGEN[cell.kasus, cell.spalte]
        return ctx.decide(stamm + endung, ARTIKELWORTFORM_DIESER,
                          stamm=stamm, endung=_endung(endung), kasus=cell.kasus, spalte=cell.spalte)  # fmt: skip
    if lemma == EIN and ctx.ask(Numerus(noun)) == PLURAL:
        return ctx.decide({}, ARTIKELWORTFORM_EIN_OHNE_PLURAL)
    cell = cell_of(ctx, noun)
    endung = EIN_ENDUNGEN[cell.kasus, cell.spalte]
    ctx.decide(lemma + endung, ARTIKELWORTFORM_EIN,
               lemma=lemma, endung=_endung(endung), kasus=cell.kasus, spalte=cell.spalte)  # fmt: skip


HAT_ENDUNG_D_UND_DIESER = Subrule("hat-endung/d-und-dieser-typ", "↑355", "{value}: {lemma} always has an ending")
HAT_ENDUNG_EIN_ENDUNGSLOS = Subrule("hat-endung/ein-typ-endungslos", "↑355, ↑448",
                                    "{value}: {lemma} has no ending in the {kasus} {spalte}")  # fmt: skip
HAT_ENDUNG_EIN = Subrule("hat-endung/ein-typ", "↑355, ↑448",
                         "{value}: {lemma} has an ending in the {kasus} {spalte}")  # fmt: skip


@rule(HatEndung)
def hat_endung(q, ctx):
    art = ctx.doc[q.tok]
    typ = ctx.fact(ctx.lexicon.artikelwort_type(art))
    if typ not in (DER_TYP, DIESER_TYP, EIN_TYP):
        return _no_subrule(ctx, art)
    lemma = ctx.fact(parse.lemma(art))
    if typ in (DER_TYP, DIESER_TYP):
        return ctx.decide(True, HAT_ENDUNG_D_UND_DIESER, lemma=lemma)
    cell = cell_of(ctx, ctx.fact(parse.head_noun(art)).i)
    if EIN_ENDUNGEN[cell.kasus, cell.spalte] == KEINE_ENDUNG:
        return ctx.decide(False, HAT_ENDUNG_EIN_ENDUNGSLOS, lemma=lemma, kasus=cell.kasus, spalte=cell.spalte)
    ctx.decide(True, HAT_ENDUNG_EIN, lemma=lemma, kasus=cell.kasus, spalte=cell.spalte)
