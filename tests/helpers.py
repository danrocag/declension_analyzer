import spacy
from spacy.tokens import Doc

from declension_analyzer.lexicon.doc_lists import key
from declension_analyzer.rules import Genus, Kasus, Numerus

# A blank German pipeline: its vocab holds the strings, no model is loaded.
_VOCAB = spacy.blank("de").vocab


def make_doc(rows):
    """Build a parsed Doc by hand, so Rule tests need no model.

    Each row is (word, lemma, pos, dep, head, morph). `head` is the absolute
    index of the head token; the root points to itself. `morph` is in the
    parser's format ("Case=Dat|Gender=Neut|Number=Sing"), empty for none.
    """
    words, lemmas, pos, deps, heads, morphs = zip(*rows)
    return Doc(
        _VOCAB,
        words=list(words),
        lemmas=list(lemmas),
        pos=list(pos),
        deps=list(deps),
        heads=list(heads),
        morphs=list(morphs),
    )


def cells(table, stem=None, new_stem=None):
    """(Kasus, Spalte, form) for each cell of a table written as in the doc; stem → new_stem in each form."""
    header, *rows = table.strip().splitlines()
    spalten = header.split()
    for row in rows:
        kasus, *forms = row.split()
        for spalte, form in zip(spalten, forms):
            yield kasus, spalte, form.replace(stem, new_stem, 1) if stem else form


def forced_cell(noun, kasus, spalte):
    """Force the phrase headed by noun into one cell: (Kasus, Genus) in the Singular, or (Kasus, Plural)."""
    if spalte == "Plural":
        return {Kasus(noun): kasus, Numerus(noun): "Plural"}
    return {Kasus(noun): kasus, Numerus(noun): "Singular", Genus(noun): spalte}


class DictSource:
    """A Lexicon source that answers from a dict, fact → key → value, keyed like the doc lists ("zu haus")."""

    def __init__(self, facts: dict[str, dict]):
        self.facts = facts

    def answer(self, fact, *args):
        table = self.facts.get(fact, {})
        k = key(*args)
        return (table[k], "stub") if k in table else None
