"""From a parsed sentence to one analysis per declined word.

Step 1, the full Derivation: each word with a role is derived in one Context with nothing hidden.
It is regenerated if its Derivation is determined and its observed form is among the chosen forms,
and a mismatch if it is determined but its observed form is not among them.
Step 2, the clause rule: a mismatch counts against every phrase whose Kasus comes from its function
in the same clause.
Steps 3–6 (Suitability) are in suitability.py: by default each word is judged as a Blank on its own,
and check_blanks judges several words as the Blanks of one exercise.

analyse_article runs this on every sentence of an article that passes the pre-filter.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from functools import cache

import spacy
from spacy.tokens import Token

from declension_analyzer import explain, parse, prefilter, suitability
from declension_analyzer.derivation import Context, Decision, Question
from declension_analyzer.lexicon import Lexicon, default_lexicon
from declension_analyzer.rules import QUESTION_FOR_ROLE, Kasus
from declension_analyzer.rules.phrase import KASUS_FUNKTION

MODEL = "de_core_news_sm"


@cache
def load_model():
    return spacy.load(MODEL)


@dataclass
class WordAnalysis:
    token: Token
    role: str
    question: Question  # the word's form Question
    derivation: Decision  # the full Derivation, nothing hidden
    clause_reasons: list[str] = field(default_factory=list)  # step 2: mismatches in its clause
    blank: suitability.Blank | None = None  # set by analyze and check_blanks

    @property
    def regenerated(self) -> bool:
        return self.derivation.chosen is not None and parse.matches(self.token, self.derivation.chosen)

    @property
    def mismatch(self) -> bool:
        """Determined, but the observed form is not among the regenerated forms."""
        return self.derivation.chosen is not None and not self.regenerated

    def to_json(self) -> dict:
        doc = self.token.doc
        return {
            "token": self.token.i,
            "observed": self.token.text,
            "role": self.role,
            "lemma": parse.lemma(self.token).value,
            "forms": explain.chosen_to_json(self.derivation.chosen, doc),
            "regenerated": self.regenerated,
            "explanation": explain.prose(self.derivation, doc),
            "derivation": explain.to_json(self.derivation, doc),
            "blank": self.blank and self.blank.to_json(),
        }


def derive_all(doc, lexicon: Lexicon) -> list[WordAnalysis]:
    """Steps 1 and 2 for every token with a role.

    Step 1 runs in one Context, so shared answers (a phrase's Kasus) are reused, and step 2 reads them.
    """
    ctx = Context(doc, lexicon)
    words = []
    for tok in doc:
        if role := parse.role(tok):
            q = QUESTION_FOR_ROLE[role](tok.i)
            words.append(WordAnalysis(tok, role, q, ctx.derive(q)))
    clause_rule(words, ctx)
    return words


def clause_rule(words: list[WordAnalysis], ctx: Context) -> None:
    """Step 2: a mismatch counts against its whole clause.

    A mismatch suggests the parser misread the clause, so every word whose phrase's Kasus comes from
    its function in the clause (kasus/funktion) becomes an Abstention. The phrase's Kasus is asked of
    the step-1 Context, whether or not the word's own Derivation got as far as asking it. Phrases whose
    Kasus comes from a preposition, and phrases in another clause, are unaffected.
    """
    for mismatch in (w for w in words if w.mismatch):
        clause = _clause(mismatch.token)
        for word in words:
            head = parse.head_noun(word.token)
            if word is mismatch or head is None:
                continue
            noun = head.value.i
            if _clause(ctx.doc[noun]) == clause and ctx.derive(Kasus(noun)).subrule is KASUS_FUNKTION:
                word.clause_reasons.append(f"a word in its clause did not regenerate: {mismatch.token.text}")


def _clause(tok):
    """The verb heading tok's clause, or None outside any clause."""
    premise = parse.clause_of(tok)
    return premise and premise.value


def analyze(doc, lexicon: Lexicon) -> list[WordAnalysis]:
    """Every word with a role, each judged as a Blank on its own."""
    words = derive_all(doc, lexicon)
    for word in words:
        (word.blank,) = suitability.judge([word], lexicon)
    return words


def check_blanks(doc, token_ids, lexicon: Lexicon) -> list[WordAnalysis]:
    """The given words as the Blanks of one exercise: each must pass with all of them hidden."""
    by_token = {word.token.i: word for word in derive_all(doc, lexicon)}
    not_declined = [i for i in token_ids if i not in by_token]
    if not_declined:
        named = ", ".join(f"{i} ({doc[i].text})" if 0 <= i < len(doc) else str(i) for i in not_declined)
        raise ValueError(f"not a declined word: {named}")
    words = [by_token[i] for i in sorted(set(token_ids))]
    for word, blank in zip(words, suitability.judge(words, lexicon)):
        word.blank = blank
    return words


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
