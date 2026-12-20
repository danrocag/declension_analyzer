"""The value names of the cells, and the form tables, each with its Duden citation.

The tables are those of "The three ending sets side by side" in docs/german-declension.md. A table
maps a cell, (Kasus, Spalte), to its entry. The Spalte (column) is a Genus in the Singular, or "Plural".
"""

KASUS = ("Nominativ", "Akkusativ", "Dativ", "Genitiv")
GENERA = ("Maskulinum", "Femininum", "Neutrum")
SINGULAR = "Singular"
PLURAL = "Plural"
NUMERI = (SINGULAR, PLURAL)
SPALTEN = GENERA + (PLURAL,)
#: The two adjective declensions, the values of Adjektivflexion (↑1518).
STARK = "stark"
SCHWACH = "schwach"
FLEXIONEN = (STARK, SCHWACH)
#: The zero ending, written "–" in the tables below, as in the doc.
KEINE_ENDUNG = ""


def _table(rows: dict[str, str]) -> dict[tuple[str, str], str]:
    """Rows of four entries, in the order Maskulinum, Femininum, Neutrum, Plural. "–" is the zero ending."""
    return {
        (kasus, spalte): KEINE_ENDUNG if entry == "–" else entry
        for kasus, row in rows.items()
        for spalte, entry in zip(SPALTEN, row.split())
    }


#: The definite article (↑384).
DER = _table({
    #             Mask  Fem   Neutr Plural
    "Nominativ": "der   die   das   die",
    "Akkusativ": "den   die   das   die",
    "Dativ":     "dem   der   dem   den",
    "Genitiv":   "des   der   des   der",
})  # fmt: skip


#: The endings of the dieser type (↑355, ↑379), added to the stem: the lemma without -er (dies-, manch-).
DIESER_ENDUNGEN = _table({
    #             Mask  Fem   Neutr Plural
    "Nominativ": "er    e     es    e",
    "Akkusativ": "en    e     es    e",
    "Dativ":     "em    er    em    en",
    "Genitiv":   "es    er    es    er",
})  # fmt: skip

#: The endings of the ein type (↑355, ↑369, ↑448), added to the lemma (ein-, kein-, mein-): the dieser
#: endings, but none in the Nominativ Singular Maskulinum and the Nominativ/Akkusativ Singular Neutrum.
EIN_ENDUNGEN = _table({
    #             Mask  Fem   Neutr Plural
    "Nominativ": "–     e     –     e",
    "Akkusativ": "en    e     –     e",
    "Dativ":     "em    er    em    en",
    "Genitiv":   "es    er    es    er",
})  # fmt: skip

#: The strong adjective endings (↑489): the dieser endings, but -en in the Genitiv Singular
#: Maskulinum and Neutrum (↑356).
STARKE_ENDUNGEN = _table({
    #             Mask  Fem   Neutr Plural
    "Nominativ": "er    e     es    e",
    "Akkusativ": "en    e     es    e",
    "Dativ":     "em    er    em    en",
    "Genitiv":   "en    er    en    er",
})  # fmt: skip

#: The weak adjective endings (↑490): -en in the Plural, the Dativ and the Genitiv, and in the
#: Akkusativ Singular Maskulinum; -e everywhere else.
SCHWACHE_ENDUNGEN = _table({
    #             Mask  Fem   Neutr Plural
    "Nominativ": "e     e     e     en",
    "Akkusativ": "en    e     e     en",
    "Dativ":     "en    en    en    en",
    "Genitiv":   "en    en    en    en",
})  # fmt: skip

#: The adjective endings by Adjektivflexion.
ADJEKTIV_ENDUNGEN = {STARK: STARKE_ENDUNGEN, SCHWACH: SCHWACHE_ENDUNGEN}
