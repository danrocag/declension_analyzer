"""The closed lists of docs/german-declension.md, as a Lexicon source.

The lists live in data/doc_lists.toml: one table per Lexicon method, keyed by lemma, each entry with
its value and its Duden citation.
"""
import tomllib
from importlib.resources import files

from declension_analyzer import parse
from declension_analyzer.derivation import Premise, Source
from declension_analyzer.lexicon import Lexicon

DATA = files("declension_analyzer.lexicon") / "data" / "doc_lists.toml"


class DocListsLexicon(Lexicon):
    def __init__(self):
        with DATA.open("rb") as f:
            self._tables = tomllib.load(f)

    def artikelwort_type(self, art):
        return self._lookup("artikelwort_type", art)

    def preposition_case(self, prep):
        return self._lookup("preposition_case", prep)

    def _lookup(self, table, tok):
        lemma = parse.lemma(tok).value.lower()
        entry = self._tables[table].get(lemma)
        if entry is None:
            return None
        return Premise(f"{table}({lemma}) [doc lists, {entry['duden']}]", entry["value"], Source.LEXICON, tok.i)
