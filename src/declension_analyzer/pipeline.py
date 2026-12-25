"""The article level: sentences in, JSON out.

exercise_json        one sentence as an array: the text between Blanks, and an object for each Blank
sentence_json        exercise_json for the sentence's Exercise (analysis.exercise)
sentence_debug_json  every declined word of one sentence, with its Derivations and Suitability (--debug)
blanks_json          exercise_json with the given words as the Blanks, in place of the Exercise (analysis.check_blanks)
blanks_debug_json    the given words as the Blanks of one exercise, every one in the --debug shape
analyse_article      splits a text into sentences, pre-filters them, and analyses the rest

Judging one word (steps 1–6 of the spec's "Analysing a sentence") is in analysis.py.
"""
from collections import Counter
from functools import cache

import spacy

from declension_analyzer import parse, prefilter
from declension_analyzer.analysis import WordAnalysis, analyze, check_blanks, exercise
from declension_analyzer.lexicon import Lexicon, default_lexicon

MODEL = "de_core_news_sm"

# The version of the article JSON's default shape (spec, "Output"). Bump it in the same commit as
# any change a consumer could notice: a key's name, presence, type or meaning, or the values of a
# closed field (role, the Verdicts in correct). Rewording explanations and new topics do not count.
FORMAT_VERSION = 1


@cache
def load_model():
    return spacy.load(MODEL)


def exercise_json(doc, blanks: list[WordAnalysis]) -> list:
    """The sentence in order: strings for the text between Blanks, an object for each Blank.

    Joining the strings and each object's observed gives back the sentence (without outer space).
    If any Blank is not suitable, the exercise is not solvable: the whole sentence, as one string.
    """
    text = doc.text
    if not all(word.blank.suitable for word in blanks):
        blanks = []
    pieces, start = [], len(text) - len(text.lstrip())
    for word in blanks:
        pieces += [text[start : word.token.idx], word.to_exercise_json()]
        start = word.token.idx + len(word.token.text)
    pieces.append(text[start:].rstrip())
    return [piece for piece in pieces if piece != ""]


def sentence_json(doc, lexicon: Lexicon) -> list:
    """The sentence's Exercise (step 7), as an array."""
    return exercise_json(doc, exercise(doc, lexicon))


def sentence_debug_json(doc, lexicon: Lexicon) -> dict:
    """Every word with a role, suitable or not, with its full and masked Derivations and its Suitability.

    Each word's blank judges it on its own; in_exercise says whether the sentence's Exercise chose it.
    """
    chosen = {word.token.i for word in exercise(doc, lexicon)}
    words = [word.to_json(in_exercise=word.token.i in chosen) for word in analyze(doc, lexicon)]
    return {"text": doc.text.strip(), "words": words}


def blanks_json(doc, token_ids, lexicon: Lexicon) -> list:
    """The given words as Blanks, judged together (check_blanks), as an array: a developer's set, not the Exercise."""
    return exercise_json(doc, check_blanks(doc, token_ids, lexicon))


def blanks_debug_json(doc, token_ids, lexicon: Lexicon) -> dict:
    """The check_blanks result: the exercise is suitable if every one of its Blanks is."""
    words = check_blanks(doc, token_ids, lexicon)
    return {
        "text": doc.text.strip(),
        "blanks": [word.token.i for word in words],
        "suitable": all(word.blank.suitable for word in words),
        "words": [word.to_json() for word in words],
    }


def analyse_article(
    title: str, text: str, *, origin: str = "Wikipedia", nlp=None, lexicon=None, debug: bool = False
) -> dict:
    """Split the text into sentences, pre-filter them, and analyse the rest, each as a Doc of its own.

    Rejected sentences are counted per reason, not analysed. By default each sentence is its
    sentence_json array, and a sentence without a Blank is counted under "no Blank" instead of listed.
    With debug, each is its sentence_debug_json, and every sentence that passes the pre-filter is listed.
    Only the default shape carries format_version: a debug dump is not the versioned format.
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
        elif debug:
            sentences.append(sentence_debug_json(sent.as_doc(), lexicon))
        else:
            sentence = sentence_json(sent.as_doc(), lexicon)
            if any(isinstance(piece, dict) for piece in sentence):
                sentences.append(sentence)
            else:
                rejected["no Blank"] += 1
    article = {"title": title, "origin": origin, "sentences": sentences, "rejected": dict(rejected)}
    return article if debug else {"format_version": FORMAT_VERSION, **article}
