"""Explain the declension of German words and turn them into fill-in exercises."""
import argparse
import json
import sys
from xml.etree.ElementTree import ParseError

import requests
from urllib3.exceptions import HTTPError

from declension_analyzer import wikipedia
from declension_analyzer.lexicon import default_lexicon, wiktionary
from declension_analyzer.pipeline import (
    analyse_article,
    blanks_debug_json,
    blanks_json,
    load_model,
    sentence_debug_json,
    sentence_json,
)


def token_ids(text: str) -> list[int]:
    """Token indices written as 2,3."""
    try:
        return [int(i) for i in text.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected token indices like 2,3, got {text!r}") from None


DEBUG_HELP = "print every word with a role, its Derivations and its Suitability, instead of the exercises"


def print_json(result: dict | list) -> None:
    print(json.dumps(result, ensure_ascii=False, indent=2))


def install_wiktionary(dump: str | None) -> int:
    path = wiktionary.table_path()
    if path is None:
        print(f"{wiktionary.ENV} is empty, which turns Wiktionary off; unset it or give it a path", file=sys.stderr)
        return 1
    print("reading the Wiktionary dump; this takes a few minutes", file=sys.stderr)
    try:
        table = wiktionary.read_dump(dump) if dump else wiktionary.download()
    # A broken download shows as a network error, or as an incomplete bz2 stream or XML document.
    except (requests.RequestException, HTTPError, OSError, EOFError, ParseError) as error:
        print(f"could not read the Wiktionary dump: {error}", file=sys.stderr)
        return 1
    wiktionary.save(table, path)
    print(f"stored the Genus of {len(table.nouns)} noun forms and {len(table.names)} names in {path}", file=sys.stderr)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="declension-analyzer")
    commands = parser.add_subparsers(dest="command", required=True)

    sentence = commands.add_parser("sentence", help="analyse one German sentence")
    sentence.add_argument("text", metavar="Satz", help="the sentence")
    sentence.add_argument("--blanks", type=token_ids, metavar="2,3",
                          help="instead of the Exercise, print exactly these tokens as Blanks")  # fmt: skip
    sentence.add_argument("--debug", action="store_true", help=DEBUG_HELP)

    article = commands.add_parser("wikipedia", help="analyse a German Wikipedia article")
    article.add_argument("title", metavar="Titel", help="the article's title")
    article.add_argument("--debug", action="store_true", help=DEBUG_HELP)

    table = commands.add_parser("wiktionary", help="install the Genera of the German Wiktionary on this machine",
                                description="Read the dump of de.wiktionary.org (about 270 MB) and store the Genus of "
                                            "its nouns on this machine. The analyzer then prefers them to spaCy's. "
                                            "Wiktionary's text is licensed CC BY-SA.")  # fmt: skip
    table.add_argument("--dump", metavar="FILE", help="a dump already downloaded (.xml.bz2)")

    args = parser.parse_args(argv)
    if args.command == "wiktionary":
        return install_wiktionary(args.dump)
    if args.command == "sentence":
        doc = load_model()(args.text)
        if args.blanks is None:
            print_json((sentence_debug_json if args.debug else sentence_json)(doc, default_lexicon()))
            return 0
        try:
            print_json((blanks_debug_json if args.debug else blanks_json)(doc, args.blanks, default_lexicon()))
        except ValueError as error:
            parser.error(str(error))
        return 0

    try:
        title, text = wikipedia.fetch_extract(args.title)
    except wikipedia.ArticleNotFound:
        print(f"no German Wikipedia article titled {args.title!r}", file=sys.stderr)
        return 1
    except requests.RequestException as error:
        print(f"could not fetch the article: {error}", file=sys.stderr)
        return 1
    print_json(analyse_article(title, text, debug=args.debug))
    return 0
