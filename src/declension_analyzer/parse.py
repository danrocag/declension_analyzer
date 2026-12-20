"""The query module: the only code that knows spaCy's labels.

It reads the TIGER dependency labels and the morph features of de_core_news_sm. Every query returns
a Premise, or None when the parse has no such fact, so that the Context records where each fact
came from. Rules read the parse only through these queries.
"""
from declension_analyzer.derivation import Premise, Source, WordRef

#: spaCy's morph values, and the German value names the queries give for them.
KASUS_LABELS = {"Nom": "Nominativ", "Acc": "Akkusativ", "Dat": "Dativ", "Gen": "Genitiv"}
NUMERUS_LABELS = {"Sing": "Singular", "Plur": "Plural"}
GENUS_LABELS = {"Masc": "Maskulinum", "Fem": "Femininum", "Neut": "Neutrum"}
DEGREE_LABELS = {"Pos": "Positiv", "Cmp": "Komparativ", "Sup": "Superlativ"}
#: Dependency labels that name a phrase's function in its clause.
FUNKTION_LABELS = {
    "sb": "Subjekt",
    "pd": "Prädikativ",
    "oa": "Akkusativobjekt",
    "da": "Dativobjekt",
    "og": "Genitivobjekt",
    "ag": "Genitivattribut",
}
NOUN_LIKE = frozenset({"NOUN", "PROPN"})
VERBAL = frozenset({"VERB", "AUX"})
#: Foreign material (TIGER FM, and XY for non-words, both X in spaCy), numbers and symbols.
FOREIGN_NUMBER_SYMBOL = frozenset({"X", "NUM", "SYM"})
#: Punctuation after which a word starts a sentence of its own: a colon, an opening quotation mark.
OPENS_SENTENCE = frozenset({":", "„", "»", "‚", '"'})

ARTIKELWORT = "Artikelwort"
ADJEKTIV = "Adjektiv"
SUBSTANTIV = "Substantiv"
EIGENNAME = "Eigenname"
PRONOMEN = "Pronomen"


def _premise(query, tok, value, source):
    return Premise(f"{query}({tok.text})", value, source, tok.i)


def _morph(tok, feature, names, query, source):
    values = tok.morph.get(feature)
    if not values or values[0] not in names:
        return None
    return _premise(query, tok, names[values[0]], source)


# --- What the learner is given ------------------------------------------------------------------


def lemma(tok):
    return _premise("lemma", tok, tok.lemma_, Source.GIVEN)


def degree(tok):
    """Positiv, Komparativ or Superlativ: an adjective's degree, which its Candidate forms reveal."""
    return _morph(tok, "Degree", DEGREE_LABELS, "degree", Source.GIVEN)


# --- The word's own form -----------------------------------------------------------------------


def observed_form(tok):
    return _premise("observed_form", tok, tok.text, Source.OBSERVED_FORM)


def kasus(tok):
    return _morph(tok, "Case", KASUS_LABELS, "morph.Case", Source.PARSE_MORPH)


def numerus(tok):
    return _morph(tok, "Number", NUMERUS_LABELS, "morph.Number", Source.PARSE_MORPH)


def genus(tok):
    return _morph(tok, "Gender", GENUS_LABELS, "morph.Gender", Source.PARSE_MORPH)


# --- Relations between words -------------------------------------------------------------------


def funktion(noun):
    """The phrase's function in its clause, if its label is one that fixes the Kasus."""
    name = FUNKTION_LABELS.get(noun.dep_)
    return _premise("funktion", noun, name, Source.PARSE_RELATION) if name else None


def head_noun(tok):
    """The noun heading tok's phrase: tok itself, or the noun an Artikelwort or adjective belongs to."""
    if tok.pos_ in NOUN_LIKE:
        return _premise("head_noun", tok, WordRef(tok.i), Source.PARSE_RELATION)
    if role(tok) in (ARTIKELWORT, ADJEKTIV):
        return _premise("head_noun", tok, WordRef(tok.head.i), Source.PARSE_RELATION)
    return None


def governing_preposition(noun):
    """The preposition the noun hangs under, if any."""
    if noun.dep_ == "nk" and noun.head.pos_ == "ADP":
        return _premise("governing_preposition", noun, WordRef(noun.head.i), Source.PARSE_RELATION)
    return None


def artikelwort_before(adj):
    """The last Artikelwort before adj in its phrase, or none (↑1518: of several, the last decides)."""
    if role(adj) != ADJEKTIV:
        return None
    before = [t for t in phrase_words(adj.head) if role(t) == ARTIKELWORT and t.i < adj.i]
    return _premise("artikelwort_before", adj, WordRef(before[-1].i) if before else None, Source.PARSE_RELATION)


def declined_word_before(noun):
    """The last Artikelwort or adjective before the noun in its phrase, or none."""
    before = [t for t in phrase_words(noun)[1:] if t.i < noun.i]
    return _premise("declined_word_before", noun, WordRef(before[-1].i) if before else None,
                    Source.PARSE_RELATION)  # fmt: skip


def clause_of(tok):
    """The nearest VERB or AUX above tok."""
    for ancestor in tok.ancestors:
        if ancestor.pos_ in VERBAL:
            return _premise("clause_of", tok, WordRef(ancestor.i), Source.PARSE_RELATION)
    return None


# --- Helpers that are not facts ----------------------------------------------------------------


def role(tok):
    """Which kind of declined word tok is, or None."""
    in_phrase = tok.dep_ == "nk" and tok.head.pos_ in NOUN_LIKE
    if tok.pos_ == "DET" and in_phrase:
        return ARTIKELWORT
    if tok.pos_ == "ADJ" and in_phrase:
        return ADJEKTIV
    if tok.pos_ == "NOUN":
        return SUBSTANTIV
    if tok.pos_ == "PROPN":
        return EIGENNAME
    if tok.pos_ == "PRON":
        return PRONOMEN
    return None


def phrase_words(noun):
    """The noun first, then its Artikelwörter and adjectives from left to right."""
    return [noun] + [t for t in noun.children if role(t) in (ARTIKELWORT, ADJEKTIV)]


def matches(tok, forms) -> bool:
    """Whether tok's observed form is among forms. At the start of a sentence, in lower case too."""
    if tok.text in forms:
        return True
    return _starts_sentence(tok) and tok.text[:1].lower() + tok.text[1:] in forms


def _starts_sentence(tok) -> bool:
    """Whether tok is the first word of its sentence, or follows a colon or an opening quotation mark.

    Opening quotes and brackets before the first word don't count: spaCy marks them as the start.
    """
    before = tok.i - 1
    while before >= tok.sent.start and tok.doc[before].is_punct:
        if tok.doc[before].text in OPENS_SENTENCE:
            return True
        before -= 1
    return before < tok.sent.start


# --- Helpers for the sentence pre-filter -------------------------------------------------------


def without_outer_space(sent):
    """The sentence without the whitespace tokens (paragraph breaks) spaCy attaches to its ends."""
    start, end = sent.start, sent.end
    while start < end and sent.doc[start].is_space:
        start += 1
    while end > start and sent.doc[end - 1].is_space:
        end -= 1
    return sent.doc[start:end]


def is_finite_verb(tok) -> bool:
    return "Fin" in tok.morph.get("VerbForm")


def is_foreign_number_or_symbol(tok) -> bool:
    return tok.pos_ in FOREIGN_NUMBER_SYMBOL
