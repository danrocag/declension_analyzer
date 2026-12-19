import argparse
import sys

import spacy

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
        for line in format_parse(doc):
            print(line)
        return 0

    print("not implemented yet", file=sys.stderr)
    return 1


def format_parse(doc):
    """One line per token, in aligned columns: index, text, lemma, POS, dep, head, morph."""
    padded = [
        (str(t.i), t.text, t.lemma_, t.pos_, t.dep_, f"{t.head.text}({t.head.i})")
        for t in doc
    ]
    morphs = [str(t.morph) for t in doc]  # last column, left unpadded
    widths = [max(map(len, column)) for column in zip(*padded)]
    return [
        "  ".join([cell.ljust(width) for cell, width in zip(row, widths)] + [morph]).rstrip()
        for row, morph in zip(padded, morphs)
    ]
