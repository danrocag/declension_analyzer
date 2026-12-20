"""The article level: sentences in, JSON out.

sentence_json   every declined word of one sentence, each judged as a Blank on its own (analysis.analyze)
blanks_json     the given words as the Blanks of one exercise (analysis.check_blanks)
analyse_article splits a text into sentences, pre-filters them, and analyses the rest

Judging one word (steps 1–6 of the spec's "Analysing a sentence") is in analysis.py.
"""
from collections import Counter
from functools import cache

import spacy

from declension_analyzer import parse, prefilter
from declension_analyzer.analysis import analyze, check_blanks
from declension_analyzer.lexicon import Lexicon, default_lexicon

MODEL = "de_core_news_sm"


@cache
def load_model():
    return spacy.load(MODEL)


def sentence_json(doc, lexicon: Lexicon) -> dict:
    return {"text": doc.text.strip(), "words": [word.to_json() for word in analyze(doc, lexicon)]}


def blanks_json(doc, token_ids, lexicon: Lexicon) -> dict:
    """The check_blanks result: the exercise is suitable if every one of its Blanks is."""
    words = check_blanks(doc, token_ids, lexicon)
    return {
        "text": doc.text.strip(),
        "blanks": [word.token.i for word in words],
        "suitable": all(word.blank.suitable for word in words),
        "words": [word.to_json() for word in words],
    }


def analyse_article(title: str, text: str, *, origin: str = "Wikipedia", nlp=None, lexicon=None) -> dict:
    """Split the text into sentences, pre-filter them, and analyse the rest, each as a Doc of its own.

    Rejected sentences are counted per reason, not analysed.
    """
    nlp = nlp or load_model()
    lexicon = lexicon or default_lexicon()
    sentences, rejected = [], Counter()
    for sent in nlp(text).sents:
        sent = parse.without_outer_space(sent)
        if not len(sent):
            continue
        if reason := prefilter.rejection(sent):
            rejected[reason] += 1
        else:
            sentences.append(sentence_json(sent.as_doc(), lexicon))
    return {"title": title, "origin": origin, "sentences": sentences, "rejected": dict(rejected)}
