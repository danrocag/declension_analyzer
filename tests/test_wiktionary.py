"""The Wiktionary source: reading the Genera out of a dump, storing them, and looking a noun up."""
import bz2
import io
import json

import pytest
from helpers import make_doc

from declension_analyzer.cli import main
from declension_analyzer.lexicon import default_lexicon, wiktionary
from declension_analyzer.lexicon.wiktionary import ENV, Table, WiktionarySource, genera_of_page, read_dump

ELEKTRON = """== Elektron ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{n}} ===

{{Deutsch Substantiv Übersicht
|Genus=n
|Nominativ Singular=Elektron
|Nominativ Plural=Elektronen
|Genitiv Singular=Elektrons
|Dativ Singular=Elektron
|Akkusativ Singular=Elektron
|Bild=Elektron.svg|mini|1|ein ''Elektron''
}}

== Elektron ({{Sprache|Englisch}}) ==
=== {{Wortart|Substantiv|Englisch}}, {{m}} ===
"""
SEE = """== See ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{m}} ===
{{Deutsch Substantiv Übersicht
|Genus=m
|Nominativ Singular=See
|Genitiv Singular=Sees
}}
=== {{Wortart|Substantiv|Deutsch}}, {{f}}, ''Meer'' ===
{{Deutsch Substantiv Übersicht
|Genus=f
|Nominativ Singular=See
|Genitiv Singular=See
}}
"""
EUROPA = """== Europa ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{n}}, {{Wortart|Toponym|Deutsch}} ===
{{Deutsch Toponym Übersicht
|Bild 1=Europe.svg|mini|1|''Europa''
}}
"""
VIRUS = """== Virus ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{nm}} ===
{{Deutsch Substantiv Übersicht
|Genus 1=n
|Genus 2=m
|Nominativ Singular 1=Virus
|Nominativ Singular 2=Virus
}}
"""
WERTHER = """== Werther ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{n}}, {{Wortart|Toponym|Deutsch}} ===
{{Deutsch Toponym Übersicht
}}
=== {{Wortart|Substantiv|Deutsch}}, {{mf}}, {{Wortart|Nachname|Deutsch}} ===
{{Deutsch Nachname Übersicht}}
"""
ANNA = """== Anna ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{f}}, {{Wortart|Vorname|Deutsch}} ===
{{Deutsch Vorname Übersicht f
}}
"""
ABGEORDNETE = """== Abgeordnete ({{Sprache|Deutsch}}) ==
=== {{Wortart|Substantiv|Deutsch}}, {{f}}, {{adjektivische Deklination}} ===
{{Deutsch adjektivisch Übersicht
|Genus=f
|Stamm=Abgeordnete
}}
"""


# --- Reading a page -----------------------------------------------------------------------------


def test_every_singular_form_has_the_genus():
    assert genera_of_page("Elektron", ELEKTRON) == ({"Elektron": {"n"}, "Elektrons": {"n"}}, {})


def test_a_word_with_two_nouns_has_both_genera():
    assert genera_of_page("See", SEE) == ({"See": {"m", "f"}, "Sees": {"m"}}, {})


def test_a_table_with_two_genera_gives_both():
    assert genera_of_page("Virus", VIRUS) == ({"Virus": {"n", "m"}}, {})


def test_a_place_name_has_its_genus_in_the_heading_only():
    assert genera_of_page("Europa", EUROPA) == ({}, {"Europa": {"n"}})


def test_a_person_can_have_another_genus_than_the_town():
    assert genera_of_page("Werther", WERTHER) == ({}, {"Werther": {"m", "f", "n"}, "Werthers": {"m", "f"}})
    assert genera_of_page("Anna", ANNA) == ({}, {"Anna": {"f"}, "Annas": {"f"}})


def test_a_table_that_contradicts_its_heading_gives_both():
    page = ELEKTRON.replace("|Genus=n", "|Genus=m")
    assert genera_of_page("Elektron", page)[0]["Elektron"] == {"n", "m"}


@pytest.mark.parametrize("page", [
    ABGEORDNETE,  # der and die Abgeordnete: the form does not show the Genus
    ELEKTRON.replace("|Deutsch}}", "|Schwedisch}}"),  # another language
])
def test_pages_without_a_fixed_genus_give_nothing(page):
    assert genera_of_page("X", page) == ({}, {})


# --- The dump -----------------------------------------------------------------------------------


def dump(*pages, ns="0"):
    body = "".join(
        f"<page><title>{title}</title><ns>{ns}</ns><revision><text>{text}</text></revision></page>"
        for title, text in pages
    )
    xml = f'<mediawiki xmlns="http://www.mediawiki.org/xml/export-0.11/">{body}</mediawiki>'
    return io.BytesIO(bz2.compress(xml.encode()))


def test_the_dump_becomes_a_table_of_forms():
    assert read_dump(dump(("Elektron", ELEKTRON), ("See", SEE), ("Europa", EUROPA))) == Table(
        nouns={"Elektron": "n", "Elektrons": "n", "See": "fm", "Sees": "m"}, names={"Europa": "n"}
    )


def test_only_articles_are_read():
    assert read_dump(dump(("Vorlage:Elektron", ELEKTRON), ns="10")) == Table({}, {})


# --- Looking a noun up ---------------------------------------------------------------------------

NOUNS = {"Haus": "n", "Hauses": "n", "Tafel": "f", "Klavier": "n", "Klaviers": "n", "Vier": "f", "Schmelze": "f",
         "Schmelzen": "n", "See": "fm", "Hammer": "m", "Gelenk": "n", "Gelenks": "n", "Beamte": "m",
         "Beamten": "m", "Schaft": "m", "Regel": "f", "Kaiser": "m"}  # fmt: skip
NAMES = {"Europa": "n", "Lich": "n", "Werther": "fmn", "Haus": "fm", "Tafelhaus": "fm"}
TABLE = Table(NOUNS, NAMES)


def answer(text, lemma=None, pos="NOUN"):
    noun = make_doc([(text, lemma or text, pos, "ROOT", 0, "")])[0]
    return WiktionarySource(TABLE).answer("genus", noun)


@pytest.mark.parametrize("text, lemma, expected", [
    ("Haus", "Haus", ("Neutrum", "Wiktionary")),
    ("Hauses", "Haus", ("Neutrum", "Wiktionary")),
    ("Schmelzen", "Schmelze", ("Neutrum", "Wiktionary")),  # the text, not spaCy's lemma
    ("Regeln", "Regel", ("Femininum", "Wiktionary")),  # an unknown form: the lemma
    ("Tafelklavier", "Tafelklavier", ("Neutrum", "Wiktionary, from Klavier")),
    ("Tafelklaviers", "Tafelklavi", ("Neutrum", "Wiktionary, from Klaviers")),
    ("Tafelhauses", "Tafelhaus", ("Neutrum", "Wiktionary, from Hauses")),  # listed as a surname only
    ("Europa", "Europa", ("Neutrum", "Wiktionary")),  # a name that spaCy takes for a noun
    ("Hammer-Gelenks", "Hammer-Gelenk", ("Neutrum", "Wiktionary, from Gelenks")),
])
def test_the_genus_of(text, lemma, expected):
    assert answer(text, lemma) == expected


@pytest.mark.parametrize("text", [
    "See",  # two Genera
    "Clavier",  # not Cla + Vier: Cla is no word
    "Beamtenschaft",  # -schaft is a suffix, not der Schaft
    "Kaiserlich",  # not Kaiser + Lich: Lich is a town
    "Quark",
])
def test_it_is_silent_about(text):
    assert answer(text) is None


def test_a_name_is_not_taken_apart():
    assert answer("Tafelhaus", pos="PROPN") is None


def test_a_name_needs_one_genus_in_all_its_entries():
    assert answer("Europa", pos="PROPN") == ("Neutrum", "Wiktionary")
    assert answer("Klavier", pos="PROPN") == ("Neutrum", "Wiktionary")
    assert answer("Werther", pos="PROPN") is None
    assert answer("Haus", pos="PROPN") is None  # Mr or Ms Haus
    assert answer("Haus") == ("Neutrum", "Wiktionary")


def test_it_answers_no_other_fact():
    noun = make_doc([("Haus", "Haus", "NOUN", "ROOT", 0, "")])[0]
    assert WiktionarySource(TABLE).answer("plural", noun) is None


# --- With and without the table ------------------------------------------------------------------

PROTEIN = make_doc([("Protein", "Protein", "NOUN", "ROOT", 0, "Case=Nom|Gender=Masc|Number=Sing")])[0]


def test_without_a_table_the_lexicon_falls_back_to_spacy(monkeypatch, tmp_path):
    monkeypatch.setenv(ENV, str(tmp_path / "missing.json"))
    assert default_lexicon().genus(PROTEIN).name == "genus(Protein) [spaCy]"


def test_with_a_table_wiktionary_comes_before_spacy(monkeypatch, tmp_path):
    path = tmp_path / "new" / "wiktionary.json"
    monkeypatch.setenv(ENV, str(path))
    wiktionary.save(Table({"Protein": "n"}, {}), path)

    genus = default_lexicon().genus(PROTEIN)
    assert (genus.name, genus.value) == ("genus(Protein) [Wiktionary]", "Neutrum")


def test_a_table_of_another_format_is_refused(monkeypatch, tmp_path):
    path = tmp_path / "wiktionary.json"
    path.write_text(json.dumps({"format": 0}))
    monkeypatch.setenv(ENV, str(path))
    with pytest.raises(ValueError, match="declension-analyzer wiktionary"):
        default_lexicon()


def test_the_table_is_stored_outside_the_repository_by_default(monkeypatch, tmp_path):
    monkeypatch.delenv(ENV)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    assert wiktionary.table_path() == tmp_path / "declension-analyzer" / "wiktionary.json"


# --- The command ---------------------------------------------------------------------------------


def test_the_command_reads_a_dump_file(monkeypatch, tmp_path, capsys):
    path, dump_file = tmp_path / "wiktionary.json", tmp_path / "dump.xml.bz2"
    monkeypatch.setenv(ENV, str(path))
    dump_file.write_bytes(dump(("Elektron", ELEKTRON)).getvalue())

    assert main(["wiktionary", "--dump", str(dump_file)]) == 0
    assert json.loads(path.read_text())["nouns"] == {"Elektron": "n", "Elektrons": "n"}
    assert str(path) in capsys.readouterr().err


def test_the_command_downloads_the_dump(monkeypatch, tmp_path):
    path = tmp_path / "wiktionary.json"
    monkeypatch.setenv(ENV, str(path))

    class Response:
        raw = dump(("Elektron", ELEKTRON))

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def raise_for_status(self):
            pass

    monkeypatch.setattr(wiktionary.requests, "get", lambda url, **kwargs: Response())
    assert main(["wiktionary"]) == 0
    assert json.loads(path.read_text())["nouns"]["Elektron"] == "n"


def test_a_failed_download_keeps_the_old_table(monkeypatch, tmp_path, capsys):
    path = tmp_path / "wiktionary.json"
    monkeypatch.setenv(ENV, str(path))
    wiktionary.save(Table({"Haus": "n"}, {}), path)

    class Broken:
        raw = io.BytesIO(dump(("Elektron", ELEKTRON)).getvalue()[:60])  # the connection broke off
        __enter__ = lambda self: self
        __exit__ = lambda self, *args: None
        raise_for_status = lambda self: None

    monkeypatch.setattr(wiktionary.requests, "get", lambda url, **kwargs: Broken())
    assert main(["wiktionary"]) == 1
    assert "could not read the Wiktionary dump" in capsys.readouterr().err
    assert json.loads(path.read_text())["nouns"] == {"Haus": "n"}


def test_the_command_needs_a_place_for_the_table(monkeypatch, capsys):
    monkeypatch.setenv(ENV, "")
    assert main(["wiktionary"]) == 1
    assert ENV in capsys.readouterr().err
