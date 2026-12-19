"""Renderers over a Derivation. For now the structured one: to_json. Prose comes in issue 08."""
from declension_analyzer.derivation import Decision, Premise, WordRef, label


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
