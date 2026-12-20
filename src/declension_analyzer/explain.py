"""Renderers over a Derivation.

to_json   the structured Derivation, with Subrule ids, Duden citations and Premises
prose     the Derivation as English, one line per Decision; hidden words appear as ___
topics    the Subrule ids of a Derivation, so exercises can be picked by topic
"""
from declension_analyzer.derivation import Decision, Premise, WordRef, label
from declension_analyzer.rules.paradigm import is_form_question

BLANK = "___"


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


def _text(v, doc, hidden) -> str:
    """A value or param as prose: a word as its text, or ___ if it is hidden."""
    if isinstance(v, WordRef):
        return BLANK if v.i in hidden else doc[v.i].text
    if isinstance(v, bool):
        return "yes" if v else "no"
    return str(v)


def _chosen_text(d: Decision, doc, hidden) -> str:
    """The chosen values as prose. The forms of a hidden word are what the learner must find: ___."""
    if d.question.tok in hidden and is_form_question(d.question):
        return BLANK
    if not d.chosen:
        return "no form"
    return " / ".join(
        _text(v, doc, hidden) + ("" if verdict == "standard" else f" ({verdict})") for v, verdict in d.chosen.items()
    )


def prose(d: Decision, doc, hidden: frozenset[int] = frozenset()) -> list[str]:
    """One line per Decision, depth first, each Decision once.

    A determined Decision fills its Subrule's template with {value} and its params, and is left out if
    the template is empty. An Undetermined Decision says that it cannot be decided, and why. Duden
    citations stay out: they are in to_json.
    """
    lines = []
    for x in d.walk():
        if x.undetermined:
            lines.append(f"{label(x.question, doc, hidden)} cannot be decided: {x.undetermined.reason}")
        elif x.subrule.template:
            params = {k: _text(v, doc, hidden) for k, v in x.params.items()}
            lines.append(x.subrule.template.format(value=_chosen_text(x, doc, hidden), **params))
    return lines


def topics(d: Decision) -> list[str]:
    """Every Subrule id in the Derivation once, depth first."""
    ids: list[str] = []
    for x in d.walk():
        if x.subrule and x.subrule.id not in ids:
            ids.append(x.subrule.id)
    return ids
