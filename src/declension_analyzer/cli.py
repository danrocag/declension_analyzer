"""Explain the declension of German words and turn them into fill-in exercises."""
import argparse
import json
import sys

import spacy

from declension_analyzer.lexicon import default_lexicon
from declension_analyzer.pipeline import sentence_json

MODEL = "de_core_news_sm"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="declension-analyzer")
    commands = parser.add_subparsers(dest="command", required=True)

    sentence = commands.add_parser("sentence", help="analyse one German sentence")
    sentence.add_argument("text", metavar="Satz", help="the sentence")

    wikipedia = commands.add_parser("wikipedia", help="analyse a German Wikipedia article")
    wikipedia.add_argument("title", metavar="Titel", help="the article's title")

    args = parser.parse_args(argv)
    if args.command == "sentence":
        doc = spacy.load(MODEL)(args.text)
        print(json.dumps(sentence_json(doc, default_lexicon()), ensure_ascii=False, indent=2))
        return 0

    print("not implemented yet", file=sys.stderr)
    return 1
