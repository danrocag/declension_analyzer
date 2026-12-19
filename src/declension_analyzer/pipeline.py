"""From a parsed sentence to one analysis per declined word.

Step 1, the full Derivation: each word with a role is derived in one Context with nothing hidden.
It is regenerated if its Derivation is determined and its observed form is among the chosen forms.
"""
from dataclasses import dataclass

from spacy.tokens import Token

from declension_analyzer import explain, parse
from declension_analyzer.derivation import Context, Decision
from declension_analyzer.lexicon import Lexicon
from declension_analyzer.rules import QUESTION_FOR_ROLE


@dataclass
class WordAnalysis:
    token: Token
    role: str
    derivation: Decision  # the full Derivation, nothing hidden

    @property
    def regenerated(self) -> bool:
        return self.derivation.chosen is not None and parse.matches(self.token, self.derivation.chosen)

    def to_json(self) -> dict:
        doc = self.token.doc
        return {
            "token": self.token.i,
            "observed": self.token.text,
            "role": self.role,
            "lemma": parse.lemma(self.token).value,
            "forms": explain.chosen_to_json(self.derivation.chosen, doc),
            "regenerated": self.regenerated,
            "derivation": explain.to_json(self.derivation, doc),
        }


def analyze(doc, lexicon: Lexicon) -> list[WordAnalysis]:
    """Step 1 for every token with a role, in one Context: shared answers (a phrase's Kasus) are reused."""
    ctx = Context(doc, lexicon)
    return [
        WordAnalysis(tok, role, ctx.derive(QUESTION_FOR_ROLE[role](tok.i)))
        for tok in doc
        if (role := parse.role(tok))
    ]


def sentence_json(doc, lexicon: Lexicon) -> dict:
    return {"text": doc.text.strip(), "words": [word.to_json() for word in analyze(doc, lexicon)]}
