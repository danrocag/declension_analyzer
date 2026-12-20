"""The closed lists of docs/german-declension.md, as a Lexicon source.

The lists live in data/doc_lists.toml: one table per Lexicon fact, each entry with its value and its
Duden citation. An entry's key is built from the fact's arguments (see key), so adding a fact needs
only a table, no code. A missing table or key leaves the source silent.
"""
import tomllib
from importlib.resources import files

from spacy.tokens import Token

from declension_analyzer import parse

DATA = files("declension_analyzer.lexicon") / "data" / "doc_lists.toml"


def key(*args) -> str:
    """The key of a fact's arguments: a token as its lower-cased lemma, anything else as text, joined by spaces.

    mit → "mit"; zu + Hause → "zu haus"; mancher + "Plural" → "mancher Plural".
    """
    return " ".join(parse.lemma(a).value.lower() if isinstance(a, Token) else str(a) for a in args)


class DocListsSource:
    def __init__(self, tables: dict | None = None):
        """tables: fact → key → {value, duden}; by default, those of data/doc_lists.toml."""
        if tables is None:
            with DATA.open("rb") as f:
                tables = tomllib.load(f)
        self._tables = tables

    def answer(self, fact: str, *args) -> tuple[object, str] | None:
        entry = self._tables.get(fact, {}).get(key(*args))
        if entry is None:
            return None
        return entry["value"], f"doc lists, {entry['duden']}"
