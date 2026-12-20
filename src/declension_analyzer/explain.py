"""Renderers over a Derivation.

to_json   the structured Derivation, with Subrule ids, Duden citations and Premises
prose     the Derivation as German feedback for the learner, the reasons first and the form last
topics    the Subrule ids of a Derivation, so exercises can be picked by topic

The prose is shown after the learner has answered, so it names every word, hidden or not. It says
nothing about where a fact comes from (the parser, the Lexicon): that is in to_json.
"""
import string
from typing import Mapping

from declension_analyzer.derivation import Decision, Premise, WordRef, label
from declension_analyzer.rules.paradigm import is_form_question
from declension_analyzer.rules.tables import PLURAL

GENUS = {"Maskulinum": "maskulin", "Femininum": "feminin", "Neutrum": "neutral"}
ARTIKEL = {"Maskulinum": "der", "Femininum": "die", "Neutrum": "das"}  # for „der Hund“
FLEXION = {"stark": "starke", "schwach": "schwache"}  # for „starke Endung“
MARKED = " (auch möglich, aber weniger üblich)"


def _value(v, doc):
    """A value as JSON: a word as its text, anything else as it is."""
    return doc[v.i].text if isinstance(v, WordRef) else v


def _premise(p: Premise, doc) -> dict:
    return {"fact": p.name, "value": _value(p.value, doc), "source": p.source.value, "token": p.token}


def chosen_to_json(chosen: dict | None, doc) -> dict | None:
    """value -> Verdict as JSON; None for Undetermined."""
    return None if chosen is None else {_value(v, doc): verdict for v, verdict in chosen.items()}


def to_json(d: Decision, doc) -> dict:
    """The Derivation rooted at d. A Decision shared by several Decisions appears in full under each."""
    return {
        "question": label(d.question, doc),
        "chosen": chosen_to_json(d.chosen, doc),
        "undetermined": d.undetermined and {"kind": d.undetermined.kind.value, "reason": d.undetermined.reason},
        "subrule": d.subrule and d.subrule.id,
        "duden": d.subrule and d.subrule.duden,
        "params": {k: _value(v, doc) for k, v in d.params.items()},
        "premises": [_premise(p, doc) for p in d.premises],
        "hidden": [_premise(p, doc) for p in d.hidden],
        "children": [to_json(c, doc) for c in d.children],
    }


class _German(string.Formatter):
    """Fills a template with the Decision's chosen values ({value}) and its params.

    A field is one value, a tuple of values, or the chosen values with their Verdicts; several are
    joined with „oder“, and a marked one gets a note. A word (WordRef) is its text. The format spec
    says how a value reads:

    zitat „alt“    stamm „teur-“    endung „-en“    angehaengt + „-em“, or ohne Endung
    spalte Singular maskulin, or Plural    genus maskulin    artikel der    flexion starke
    """

    def __init__(self, doc):
        self.doc = doc

    def format_field(self, value, format_spec: str) -> str:
        if isinstance(value, dict):
            items = list(value.items())
        else:
            items = [(v, "standard") for v in (value if isinstance(value, tuple) else (value,))]
        return " oder ".join(
            self._one(v, format_spec) + (MARKED if verdict == "marked" else "") for v, verdict in items
        )

    def _one(self, v, spec: str) -> str:
        v = _value(v, self.doc)
        match spec:
            case "":
                return str(v)
            case "zitat":
                return f"„{v}“"
            case "stamm":
                return f"„{v}-“"
            case "endung":
                return f"„-{v}“"
            case "angehaengt":
                return f"+ „-{v}“" if v else "ohne Endung"
            case "spalte":
                return PLURAL if v == PLURAL else f"Singular {GENUS[v]}"
            case "genus":
                return GENUS[v]
            case "artikel":
                return ARTIKEL[v]
            case "flexion":
                return FLEXION[v]
        raise ValueError(f"no format spec {spec!r} in the prose")


def _reasoning_order(d: Decision) -> list[Decision]:
    """Every Decision of the Derivation once, each after the Decisions it asked for."""
    seen: set[int] = set()
    order: list[Decision] = []

    def visit(x: Decision) -> None:
        if id(x) not in seen:
            seen.add(id(x))
            for child in x.children:
                visit(child)
            order.append(x)

    visit(d)
    return order


def _template(d: Decision, doc) -> str:
    template = d.subrule.template
    return template[_value(d.params[d.subrule.by], doc)] if isinstance(template, Mapping) else template


def _und(words: list[str]) -> str:
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " und " + words[-1]


def prose(d: Decision, doc) -> list[str]:
    """German feedback, one line per Decision that gives a reason, in reasoning order: the form comes last.

    A Decision whose template is empty has no line, but the Decisions it asked for do. A form with
    several correct values is followed by a line naming them all. An Undetermined Derivation has no
    lines. Duden citations stay out: they are in to_json.
    """
    if d.undetermined:
        return []
    german = _German(doc)
    lines = []
    for x in _reasoning_order(d):
        if template := _template(x, doc):
            lines.append(german.format(template, value=x.chosen, **x.params))
        if is_form_question(x.question) and len(x.chosen) > 1:
            alle = "Beide" if len(x.chosen) == 2 else "Alle"
            lines.append(f"{alle} Formen sind richtig: {_und([f'„{v}“' for v in x.chosen])}.")
    return lines


def topics(d: Decision) -> list[str]:
    """Every Subrule id in the Derivation once, depth first."""
    ids: list[str] = []
    for x in d.walk():
        if x.subrule and x.subrule.id not in ids:
            ids.append(x.subrule.id)
    return ids
