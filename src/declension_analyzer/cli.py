"""Explain the declension of German words and turn them into fill-in exercises."""
import argparse
import json
import sys

import requests

from declension_analyzer import wikipedia
from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import analyse_article, blanks_json, load_model, sentence_json


def token_ids(text: str) -> list[int]:
    """Token indices written as 2,3."""
    try:
        return [int(i) for i in text.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected token indices like 2,3, got {text!r}") from None


def print_json(result: dict) -> None:
    print(json.dumps(result, ensure_ascii=False, indent=2))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="declension-analyzer")
    commands = parser.add_subparsers(dest="command", required=True)

    sentence = commands.add_parser("sentence", help="analyse one German sentence")
    sentence.add_argument("text", metavar="Satz", help="the sentence")
    sentence.add_argument("--blanks", type=token_ids, metavar="2,3",
                          help="judge these tokens as the Blanks of one exercise")  # fmt: skip

    article = commands.add_parser("wikipedia", help="analyse a German Wikipedia article")
    article.add_argument("title", metavar="Titel", help="the article's title")

    args = parser.parse_args(argv)
    if args.command == "sentence":
        doc = load_model()(args.text)
        if args.blanks is None:
            print_json(sentence_json(doc, default_lexicon()))
            return 0
        try:
            print_json(blanks_json(doc, args.blanks, default_lexicon()))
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
    print_json(analyse_article(title, text))
    return 0
