"""The German Wiktionary's Genera, as a Lexicon source that is used only where its table is installed.

The data is not part of the repository or the package. `declension-analyzer wiktionary` reads the
official dump of de.wiktionary.org and stores a table on this machine (table_path); default_lexicon
uses the table if it is there. Wiktionary's text is licensed CC BY-SA.

  genera_of_page, read_dump   dump → a Table: for nouns and for names, {singular form: its Genera as letters},
                              e.g. {"Sees": "m", "See": "fm"}
  save, installed             the stored table
  WiktionarySource            looks a noun up in it
"""
import bz2
import json
import os
import re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple
from xml.etree import ElementTree

import requests

from declension_analyzer import parse

DUMP_URL = "https://dumps.wikimedia.org/dewiktionary/latest/dewiktionary-latest-pages-articles.xml.bz2"
#: As for Wikipedia: descriptive, without personal data.
USER_AGENT = "declension-analyzer/0.1"
TIMEOUT = 60  # seconds without any data

#: The environment variable with the table's path. Set but empty, it turns the source off.
ENV = "DECLENSION_ANALYZER_WIKTIONARY"
#: The version of the stored table; a table of another version has to be made again.
FORMAT = 1

PROVENANCE = "Wiktionary"
GENERA = {"m": "Maskulinum", "f": "Femininum", "n": "Neutrum"}


class Table(NamedTuple):
    """Singular form → its Genera as letters, sorted: for ordinary nouns and for names."""

    nouns: dict[str, str]
    names: dict[str, str]


# --- From the dump to the table ------------------------------------------------------------------

_GERMAN = re.compile(r"^== [^=\n]*\(\{\{Sprache\|Deutsch\}\}\) ==$(.*?)(?=^== |\Z)", re.M | re.S)
_ENTRY = re.compile(r"^=== (.*?) ===$(.*?)(?=^=== |\Z)", re.M | re.S)
#: Not the table of adjectival nouns (der/die Abgeordnete): it fixes no Genus.
_TABLE = re.compile(r"\{\{Deutsch (Substantiv|Toponym|Eigenname) Übersicht(.*?)^\}\}", re.M | re.S)
_PERSON = re.compile(r"\{\{Deutsch (?:Nachname|Vorname) Übersicht(?: ([mfn])\b)?")
_HEADING_GENUS = re.compile(r"\{\{([mfn]{1,3})\.?\}\}")
_FIELD = re.compile(r"^\|\s*(Genus|(?:Nominativ|Genitiv|Dativ|Akkusativ) Singular)( \d)?\**\s*=\s*(.*?)\s*$", re.M)
_WORD = re.compile(r"[^\W\d_][\w-]+")


def genera_of_page(title: str, text: str) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    """Each singular form of the page's German nouns, and of its names, with its Genera as letters.

    The Genus is read from the entry's heading and from its table. A form keeps every Genus it is
    given, so one on which the two disagree counts as undecided. So does a surname: der or die Werther.
    """
    nouns, names = defaultdict(set), defaultdict(set)
    for german in _GERMAN.finditer(text):
        for heading, body in _ENTRY.findall(german[1]):
            if person := _PERSON.search(body):
                for form in (title, title + "s"):
                    names[form] |= set(person[1] or "mf")
            elif table := _TABLE.search(body):
                for form, genera in _genera_of_table(title, heading, table[2]).items():
                    (nouns if table[1] == "Substantiv" else names)[form] |= genera
    return dict(nouns), dict(names)


def _genera_of_table(title: str, heading: str, table: str) -> dict[str, set[str]]:
    in_heading = {g for letters in _HEADING_GENUS.findall(heading) for g in letters}
    fields = _FIELD.findall(table)
    in_table = defaultdict(set)  # by the number of the column, "" if there is only one
    for name, column, value in fields:
        if name == "Genus":
            in_table[column] |= set(value) & GENERA.keys()
    every = in_heading.union(*in_table.values())
    if not every:
        return {}
    genera = defaultdict(set, {title: set(every)})
    for name, column, value in fields:
        if name != "Genus" and _WORD.fullmatch(value):
            several = len(in_table) > 1 and column in in_table
            genera[value] |= in_table[column] if several else every
    return genera


def read_dump(file) -> Table:
    """The table of a compressed dump, read as a stream."""
    table = Table(defaultdict(set), defaultdict(set))
    with bz2.open(file) as xml:
        root = title = namespace = None
        for event, element in ElementTree.iterparse(xml, events=("start", "end")):
            if root is None:
                root = element
            if event == "start":
                continue
            tag = element.tag.rpartition("}")[2]
            if tag == "title":
                title = element.text
            elif tag == "ns":
                namespace = element.text
            elif tag == "text" and namespace == "0" and element.text:
                for part, of_page in zip(table, genera_of_page(title, element.text), strict=True):
                    for form, genera in of_page.items():
                        part[form] |= genera
            elif tag == "page":
                root.clear()  # or the whole dump stays in memory
    return Table(*({form: "".join(sorted(genera)) for form, genera in part.items()} for part in table))


def download() -> Table:
    """The table of the current dump (about 270 MB), read while it downloads."""
    with requests.get(DUMP_URL, headers={"User-Agent": USER_AGENT}, timeout=TIMEOUT, stream=True) as response:
        response.raise_for_status()
        return read_dump(response.raw)


# --- The stored table ----------------------------------------------------------------------------


def table_path() -> Path | None:
    """Where this machine keeps the table: $DECLENSION_ANALYZER_WIKTIONARY, or the user's data directory."""
    if (path := os.environ.get(ENV)) is not None:
        return Path(path) if path else None
    data = os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share"
    return Path(data) / "declension-analyzer" / "wiktionary.json"


def save(table: Table, path: Path) -> None:
    """Stores the table, replacing an old one only once the new one is complete."""
    path.parent.mkdir(parents=True, exist_ok=True)
    unfinished = path.with_name(path.name + ".part")
    content = {"format": FORMAT, "source": DUMP_URL, "license": "CC BY-SA", **table._asdict()}
    unfinished.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    unfinished.replace(path)


def installed() -> "WiktionarySource | None":
    """The source, if this machine has the table."""
    path = table_path()
    if path is None or not path.is_file():
        return None
    return _load(path, path.stat().st_mtime_ns)


@lru_cache(maxsize=1)
def _load(path: Path, _modified: int) -> "WiktionarySource":
    content = json.loads(path.read_text(encoding="utf-8"))
    if content.get("format") != FORMAT:
        raise ValueError(f"{path} has another format; run declension-analyzer wiktionary again")
    return WiktionarySource(Table(content["nouns"], content["names"]))


# --- Looking a noun up ---------------------------------------------------------------------------

#: What can join the parts of a compound: Arbeit-s-tag, Tag-es-licht, Straße-n-bahn.
FUGEN = ("", "s", "es", "n", "en", "er", "e", "ens")
MIN_FIRST, MIN_LAST = 3, 4  # letters
#: Endings that are also nouns of another Genus: die Beamtenschaft, but der Schaft.
NOT_LAST = {"Schaft"}


class WiktionarySource:
    """Answers genus only: for the noun as written, else for its lemma, else for the last part of a compound.

    The noun as written comes first because spaCy's lemma can be another noun's (Schmelze for das
    Schmelzen). The source is silent about a noun with several Genera, so the next source decides.
    """

    def __init__(self, table: Table):
        self._nouns, self._names = table

    def answer(self, fact: str, *args) -> tuple[str, str] | None:
        if fact != "genus":
            return None
        (noun,) = args
        words = (noun.text, parse.lemma(noun).value)
        if parse.role(noun) == parse.EIGENNAME:
            # A name can be a town or a person (Werther), so it has the Genera of every entry. Its last
            # part does not decide: die Burg, but das schöne Harburg.
            genera = next(filter(None, ({*self._nouns.get(w, ""), *self._names.get(w, "")} for w in words)), "")
            return _decided(genera, PROVENANCE)
        if known := next((w for w in words if w in self._nouns), None):
            return _decided(self._nouns[known], PROVENANCE)
        # Before the names: Bauhaus is listed as a surname only.
        if last := self._last_part(noun.text):
            return _decided(self._nouns[last], f"{PROVENANCE}, from {last}")
        return _decided(next((self._names[w] for w in words if w in self._names), ""), PROVENANCE)

    def _last_part(self, word: str) -> str | None:
        """The longest known noun that ends the compound, if what comes before it is known too."""
        _, hyphen, last = word.rpartition("-")
        if hyphen:
            return last if last in self._nouns else self._last_part(last)
        for i in range(MIN_FIRST, len(word) - MIN_LAST + 1):
            last = word[i:].capitalize()
            if last in self._nouns and last not in NOT_LAST and self._is_first_part(word[:i]):
                return last
        return None

    def _is_first_part(self, part: str, depth: int = 0) -> bool:
        """Whether part is a known noun with or without a Fuge, or a compound of such nouns."""
        for fuge in FUGEN:
            stem = part.removesuffix(fuge).capitalize()
            if part.endswith(fuge) and len(stem) >= MIN_FIRST and (stem in self._nouns or stem + "e" in self._nouns):
                return True
        return depth < 2 and any(
            part[i:].capitalize() in self._nouns and self._is_first_part(part[:i], depth + 1)
            for i in range(MIN_FIRST, len(part) - MIN_FIRST + 1)
        )


def _decided(genera, provenance: str) -> tuple[str, str] | None:
    return (GENERA[next(iter(genera))], provenance) if len(genera) == 1 else None
