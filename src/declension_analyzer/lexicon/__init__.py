"""The Lexicon: facts fixed per lexeme, behind one interface.

Each method takes the token, for provenance, and returns a LEXICON Premise, or None when the source
does not know. A source overrides the methods it can answer. StackedLexicon asks its sources in
order, so a better source (a Wiktionary lexicon, say) can be put in front later without changing
any Rule. Each Premise names the source that answered.
"""
from declension_analyzer.derivation import Premise


class Lexicon:
    """The interface. Every method returns None here: a source answers only what it knows."""

    def genus(self, noun) -> Premise | None:
        """Maskulinum, Femininum or Neutrum."""
        return None

    def plural(self, noun) -> Premise | None:
        """The noun's Nominativ Plural."""
        return None

    def weak_masculine(self, noun) -> Premise | None:
        """Whether the noun is a weak masculine (↑329–332)."""
        return None

    def mixed_noun(self, noun) -> Premise | None:
        """Whether the noun inflects mixed, like Name or Herz (↑337–340)."""
        return None

    def artikelwort_type(self, art) -> Premise | None:
        """der, dieser or ein: the pattern the Artikelwort inflects by."""
        return None

    def preposition_case(self, prep) -> Premise | None:
        """The Kasus a preposition governs, or "wechsel" for a Wechselpräposition."""
        return None

    def fixed_phrase_dativ_e(self, prep, noun) -> Premise | None:
        """Whether prep + noun is a fixed phrase with Dativ -e, like zu Hause (↑317)."""
        return None

    def invariable_adjective(self, adj) -> Premise | None:
        """Whether the adjective never inflects, like lila (↑466–467)."""
        return None

    def schwankung_after(self, art, numerus) -> Premise | None:
        """Whether an adjective after art may be strong or weak in that Numerus (↑1526)."""
        return None


class StackedLexicon(Lexicon):
    """Asks its sources in order; the first that knows answers."""

    def __init__(self, *sources: Lexicon):
        self.sources = sources

    def genus(self, noun):
        return self._first("genus", noun)

    def plural(self, noun):
        return self._first("plural", noun)

    def weak_masculine(self, noun):
        return self._first("weak_masculine", noun)

    def mixed_noun(self, noun):
        return self._first("mixed_noun", noun)

    def artikelwort_type(self, art):
        return self._first("artikelwort_type", art)

    def preposition_case(self, prep):
        return self._first("preposition_case", prep)

    def fixed_phrase_dativ_e(self, prep, noun):
        return self._first("fixed_phrase_dativ_e", prep, noun)

    def invariable_adjective(self, adj):
        return self._first("invariable_adjective", adj)

    def schwankung_after(self, art, numerus):
        return self._first("schwankung_after", art, numerus)

    def _first(self, method, *args):
        for source in self.sources:
            if (premise := getattr(source, method)(*args)) is not None:
                return premise
        return None


def default_lexicon() -> Lexicon:
    """The doc's lists first, then spaCy's Genus."""
    # Imported here: the sources import Lexicon from this module.
    from declension_analyzer.lexicon.doc_lists import DocListsLexicon
    from declension_analyzer.lexicon.spacy_lexicon import SpacyLexicon

    return StackedLexicon(DocListsLexicon(), SpacyLexicon())
