import spacy
from spacy.tokens import Doc

# A blank German pipeline: its vocab holds the strings, no model is loaded.
_VOCAB = spacy.blank("de").vocab


def make_doc(rows):
    """Build a parsed Doc by hand, so Rule tests need no model.

    Each row is (word, lemma, pos, dep, head, morph). `head` is the absolute
    index of the head token; the root points to itself. `morph` is in the
    parser's format ("Case=Dat|Gender=Neut|Number=Sing"), empty for none.
    """
    words, lemmas, pos, deps, heads, morphs = zip(*rows)
    return Doc(
        _VOCAB,
        words=list(words),
        lemmas=list(lemmas),
        pos=list(pos),
        deps=list(deps),
        heads=list(heads),
        morphs=list(morphs),
    )
