"""The Rules for the features of a phrase: Kasus, Numerus, Genus."""
from declension_analyzer import parse
from declension_analyzer.derivation import Subrule, UndeterminedKind, WordRef, rule
from declension_analyzer.rules import Genus, Kasus, Numerus
from declension_analyzer.rules.tables import KASUS, PLURAL

WECHSEL = "wechsel"  # what the Lexicon gives for a Wechselpräposition
#: The Kasus of a phrase by its function in the clause (↑199).
FUNKTION_KASUS = {
    "Subjekt": "Nominativ",
    "Prädikativ": "Nominativ",
    "Akkusativobjekt": "Akkusativ",
    "Dativobjekt": "Dativ",
    "Genitivobjekt": "Genitiv",
    "Genitivattribut": "Genitiv",
}


def first_visible(ctx, noun, query):
    """(word, value) for the first phrase word whose fact query is visible, or (None, None)."""
    for word in parse.phrase_words(noun):
        if (value := ctx.fact(query(word))) is not None:
            return WordRef(word.i), value
    return None, None


def lemma_of(ctx, word: WordRef):
    return ctx.fact(parse.lemma(ctx.doc[word.i]))


KASUS_PRAEPOSITION = Subrule("kasus/praeposition", "↑895ff", "Nach {praeposition:zitat} steht der {value}.")
#: The parse reads the Kasus; the line gives the rule it follows, which the analyzer cannot apply.
KASUS_WECHSEL = Subrule("kasus/wechselpraeposition-aus-parse", "↑895ff",
                        "Nach {praeposition:zitat} steht der Dativ bei einem Ort („wo?“) und der Akkusativ bei "
                        "einer Richtung („wohin?“). Hier: {value}.")  # fmt: skip
KASUS_FUNKTION = Subrule("kasus/funktion", "↑199", {
    "Subjekt": "{nomen:zitat} ist das Subjekt („wer?“). Das Subjekt steht im {value}.",
    "Akkusativobjekt": "{nomen:zitat} ist das Akkusativobjekt („wen oder was?“). Das Akkusativobjekt steht im {value}.",
    "Dativobjekt": "{nomen:zitat} ist das Dativobjekt („wem?“). Das Dativobjekt steht im {value}.",
    "Genitivobjekt": "{nomen:zitat} ist das Genitivobjekt („wessen?“). Das Genitivobjekt steht im {value}.",
    "Genitivattribut": "{nomen:zitat} ergänzt ein anderes Nomen („wessen?“). Dann steht der {value}.",
    "Prädikativ": "{nomen:zitat} steht nach „sein“, „werden“ oder „bleiben“. Dann steht der {value}.",
}, by="funktion")  # fmt: skip
#: No line: the parse gives no reason, and the form's line names the Cell.
KASUS_AUS_PARSE = Subrule("kasus/aus-parse", "", "")


@rule(Kasus)
def kasus(q, ctx):
    noun = ctx.doc[q.tok]
    praeposition = ctx.fact(parse.governing_preposition(noun))
    rektion = praeposition and ctx.fact(ctx.lexicon.preposition_case(ctx.doc[praeposition.i]))
    if rektion in KASUS:
        return ctx.decide(rektion, KASUS_PRAEPOSITION, praeposition=lemma_of(ctx, praeposition))
    if rektion == WECHSEL:
        wort, gelesen = first_visible(ctx, noun, parse.kasus)
        if gelesen:
            return ctx.decide(gelesen, KASUS_WECHSEL, praeposition=lemma_of(ctx, praeposition), wort=wort)
    if funktion := ctx.fact(parse.funktion(noun)):
        return ctx.decide(FUNKTION_KASUS[funktion], KASUS_FUNKTION, funktion=funktion, nomen=WordRef(noun.i))
    wort, gelesen = first_visible(ctx, noun, parse.kasus)
    if gelesen:
        return ctx.decide(gelesen, KASUS_AUS_PARSE, wort=wort)
    ctx.undetermined(UndeterminedKind.EVIDENCE, "nothing visible in the phrase shows the Kasus")


NUMERUS_AUS_PARSE = Subrule("numerus/aus-parse", "", "")  # no line, as for kasus/aus-parse


@rule(Numerus)
def numerus(q, ctx):
    wort, gelesen = first_visible(ctx, ctx.doc[q.tok], parse.numerus)
    if gelesen:
        return ctx.decide(gelesen, NUMERUS_AUS_PARSE, wort=wort)
    ctx.undetermined(UndeterminedKind.EVIDENCE, "nothing visible in the phrase shows the Numerus")


KEIN_GENUS = "kein Genus"
GENUS_PLURAL = Subrule("genus/kein-genus-im-plural", "↑233",
                       "Im Plural gibt es keinen Unterschied zwischen maskulin, feminin und neutral.")  # fmt: skip
GENUS_LEXIKON = Subrule("genus/lexikon", "↑200", "{lemma:zitat} ist {value:genus} („{value:artikel} {lemma}“).")


@rule(Genus)
def genus(q, ctx):
    noun = ctx.doc[q.tok]
    if ctx.ask(Numerus(q.tok)) == PLURAL:
        return ctx.decide(KEIN_GENUS, GENUS_PLURAL)
    lemma = ctx.fact(parse.lemma(noun))
    if lexikon_genus := ctx.fact(ctx.lexicon.genus(noun)):
        return ctx.decide(lexikon_genus, GENUS_LEXIKON, lemma=lemma)
    ctx.undetermined(UndeterminedKind.LEXICON, f"the Lexicon has no Genus for {lemma}")
