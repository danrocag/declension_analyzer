"""The Lexicon: facts fixed per lexeme, asked of its sources in order.

Rules ask the Lexicon through its typed methods, one per fact. Each method takes the tokens the fact
is about, for provenance, and returns a LEXICON Premise, or None when no source knows an open fact.

A source is the seam to one body of data. It has one method, answer(fact, *args), called with the
typed method's own arguments, which returns (value, provenance) or None when it is silent. The
Lexicon asks its sources in order, so a better source can be put in front without changing any Rule,
and it builds every Premise itself:

  name   fact(args) [provenance]: a token argument as its lemma, any other argument as text,
         joined by spaces, e.g. "fixed_phrase_dativ_e(zu Haus) [doc lists, ↑317]"
  token  the last token among the arguments

The closed facts are lists in the doc: a word they don't name has the value False. Only when every
source is silent on a closed fact does the Lexicon answer False, with a Premise that names the list,
so a source stacked after the doc lists can still answer.
"""
from spacy.tokens import Token

from declension_analyzer import parse
from declension_analyzer.derivation import Premise, Source
from declension_analyzer.lexicon import wiktionary
from declension_analyzer.lexicon.doc_lists import DocListsSource
from declension_analyzer.lexicon.spacy_source import SpacySource

#: The closed facts, each with the citation of its list in the doc.
CLOSED = {
    "weak_masculine": "↑329–332",
    "mixed_noun": "↑337–340",
    "invariable_adjective": "↑466–468",
    "fixed_phrase_dativ_e": "↑317",
    "schwankung_after": "↑1526",
    "steigerung_umlaut": "↑498",
    "steigerung_unregelmaessig": "↑501",
}


class Lexicon:
    """Asks its sources in order; the first that answers decides."""

    def __init__(self, *sources):
        self.sources = sources

    def genus(self, noun: Token) -> Premise | None:
        """Maskulinum, Femininum or Neutrum."""
        return self._ask("genus", noun)

    def plural(self, noun: Token) -> Premise | None:
        """The noun's Nominativ Plural."""
        return self._ask("plural", noun)

    def weak_masculine(self, noun: Token) -> Premise | None:
        """Whether the noun is a weak masculine (↑329–332). Closed."""
        return self._ask("weak_masculine", noun)

    def mixed_noun(self, noun: Token) -> Premise | None:
        """Whether the noun inflects mixed, like Name or Herz (↑337–340). Closed."""
        return self._ask("mixed_noun", noun)

    def artikelwort_type(self, art: Token) -> Premise | None:
        """der, dieser or ein: the pattern the Artikelwort inflects by."""
        return self._ask("artikelwort_type", art)

    def preposition_case(self, prep: Token) -> Premise | None:
        """The Kasus a preposition governs, or "wechsel" for a Wechselpräposition."""
        return self._ask("preposition_case", prep)

    def fixed_phrase_dativ_e(self, prep: Token, noun: Token) -> Premise | None:
        """Whether prep + noun is a fixed phrase with Dativ -e, like zu Hause (↑317). Closed."""
        return self._ask("fixed_phrase_dativ_e", prep, noun)

    def invariable_adjective(self, adj: Token) -> Premise | None:
        """Whether the adjective never inflects, like lila (↑466–468). Closed."""
        return self._ask("invariable_adjective", adj)

    def schwankung_after(self, art: Token, numerus: str) -> Premise | None:
        """Whether an adjective after art may be strong or weak in that Numerus (↑1526). Closed."""
        return self._ask("schwankung_after", art, numerus)

    def steigerung_umlaut(self, adj: Token) -> Premise | None:
        """Whether the Komparativ and Superlativ have Umlaut: "immer", "meist" or "beide" (↑498). Closed."""
        return self._ask("steigerung_umlaut", adj)

    def steigerung_unregelmaessig(self, adj: Token, degree: str) -> Premise | None:
        """The irregular stem of the adjective in that degree, like best for gut (↑501). Closed."""
        return self._ask("steigerung_unregelmaessig", adj, degree)

    def _ask(self, fact: str, *args) -> Premise | None:
        for source in self.sources:
            if (answer := source.answer(fact, *args)) is not None:
                value, provenance = answer
                return _premise(fact, args, value, provenance)
        if fact in CLOSED:
            return _premise(fact, args, False, f"not in the doc lists, {CLOSED[fact]}")
        return None


def _premise(fact: str, args: tuple, value, provenance: str) -> Premise:
    named = " ".join(parse.lemma(a).value if isinstance(a, Token) else str(a) for a in args)
    token = [a for a in args if isinstance(a, Token)][-1]
    return Premise(f"{fact}({named}) [{provenance}]", value, Source.LEXICON, token.i)


def default_lexicon() -> Lexicon:
    """The doc's lists first, then Wiktionary where its table is installed, then spaCy's Genus."""
    sources = (DocListsSource(), wiktionary.installed(), SpacySource())
    return Lexicon(*(source for source in sources if source is not None))
