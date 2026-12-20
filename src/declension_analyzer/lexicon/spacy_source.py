"""spaCy's reading of a noun's Genus, as a Lexicon source.

Genus is fixed per lexeme, so the parser's Gender on the noun counts as a Lexicon fact. Unlike the
parser's Kasus and Numerus, it is not hidden when the noun is hidden.
"""
from declension_analyzer import parse

PROVENANCE = "spaCy"


class SpacySource:
    """Answers genus only, from the parser's Gender on the noun."""

    def answer(self, fact: str, *args) -> tuple[str, str] | None:
        if fact != "genus":
            return None
        (noun,) = args
        reading = parse.genus(noun)
        return None if reading is None else (reading.value, PROVENANCE)
