"""The sentence pre-filter: rejects sentences that are unlikely to parse well, before word analysis.

rejection(sent) gives the reason of the first condition that holds, in the spec's order, or None for
a sentence that passes. The thresholds are the module constants.
"""
from declension_analyzer import parse

MIN_TOKENS = 4
MAX_TOKENS = 40
FINAL_PUNCTUATION = frozenset({".", "!", "?"})
MAX_BRACKET_PAIRS = 1
MAX_FOREIGN_SHARE = 0.20  # of the tokens: foreign material, numbers, symbols

BRACKETS = {"(": ")", "[": "]"}


def rejection(sent) -> str | None:
    """Why the sentence (a span without outer whitespace) is rejected, or None if it passes."""
    tokens = [t for t in sent if not t.is_space]
    if len(tokens) < MIN_TOKENS:
        return "too short"
    if len(tokens) > MAX_TOKENS:
        return "too long"
    if tokens[-1].text not in FINAL_PUNCTUATION:
        return "no final punctuation"
    if not any(parse.is_finite_verb(t) for t in tokens):
        return "no finite verb"
    if "\n" in sent.text:
        return "line break"
    if not _balanced(sent.text):
        return "unbalanced brackets or quotes"
    if sum(sent.text.count(opening) for opening in BRACKETS) > MAX_BRACKET_PAIRS:
        return "more than one bracket pair"
    if sum(parse.is_foreign_number_or_symbol(t) for t in tokens) > MAX_FOREIGN_SHARE * len(tokens):
        return "too much foreign material, numbers or symbols"
    return None


def _balanced(text: str) -> bool:
    """Whether every bracket and quotation mark is closed, in order.

    German quotes open with „ and close with “ (or ”); English ones open with “ and close with ”.
    Guillemets go either way round (»…« or «…»), and a straight quote closes the one before it.
    """
    closes = {")": "(", "]": "[", "”": "„“", "“": "„", "«": "»", "»": "«", '"': '"'}  # what each one may close
    must_close = {")", "]", "”"}  # the others open when there is nothing for them to close
    stack: list[str] = []
    for ch in text:
        if ch not in closes and ch not in BRACKETS and ch != "„":
            continue
        if ch in closes and stack and stack[-1] in closes[ch]:
            stack.pop()
        elif ch in must_close:
            return False
        else:
            stack.append(ch)
    return not stack
