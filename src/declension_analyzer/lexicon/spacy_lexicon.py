"""spaCy's reading of a noun's Genus, as a Lexicon source.

Genus is fixed per lexeme, so the parser's Gender on the noun counts as a Lexicon fact. Unlike the
parser's Kasus and Numerus, it is not hidden when the noun is hidden.
"""
from declension_analyzer import parse
from declension_analyzer.derivation import Premise, Source
from declension_analyzer.lexicon import Lexicon


class SpacyLexicon(Lexicon):
    def genus(self, noun):
        reading = parse.genus(noun)
        if reading is None:
            return None
        return Premise(f"genus({parse.lemma(noun).value}) [spaCy]", reading.value, Source.LEXICON, noun.i)
