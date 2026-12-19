"""The Rules for Artikelwörter."""
from declension_analyzer import parse
from declension_analyzer.derivation import Subrule, UndeterminedKind, rule
from declension_analyzer.rules import Artikelwortform
from declension_analyzer.rules.phrase import zelle
from declension_analyzer.rules.tables import DER

ARTIKELWORTFORM_DER = Subrule("artikelwortform/der", "↑384", "{value} is the definite article in the {kasus} {spalte}")


@rule(Artikelwortform)
def artikelwortform(q, ctx):
    art = ctx.doc[q.tok]
    typ = ctx.fact(ctx.lexicon.artikelwort_type(art))
    if typ == "der":
        kasus, spalte = zelle(ctx, ctx.fact(parse.head_noun(art)).i)
        return ctx.decide(DER[kasus, spalte], ARTIKELWORTFORM_DER, kasus=kasus, spalte=spalte)
    lemma = ctx.fact(parse.lemma(art))
    ctx.undetermined(UndeterminedKind.RULE, f"no Subrule for the Artikelwort {lemma} yet")
