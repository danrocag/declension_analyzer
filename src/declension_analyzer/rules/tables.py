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


def _table(rows: dict[str, str]) -> dict[tuple[str, str], str]:
    """Rows of four entries, in the order Maskulinum, Femininum, Neutrum, Plural."""
    return {(kasus, spalte): entry for kasus, row in rows.items() for spalte, entry in zip(SPALTEN, row.split())}


#: The definite article (↑384).
DER = _table({
    #             Mask  Fem   Neutr Plural
    "Nominativ": "der   die   das   die",
    "Akkusativ": "den   die   das   die",
    "Dativ":     "dem   der   dem   den",
    "Genitiv":   "des   der   des   der",
})  # fmt: skip
