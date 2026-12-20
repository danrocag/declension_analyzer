# 04 Adjectives

Status: ready-for-agent
Blocked by: 03, 11, 12, 13

Spec: [spec.md](../spec.md), section *Questions and their Rules*: the rows for Adjektivflexion, Adjektivstamm and Adjektivform. The Lexicon methods `invariable_adjective` and `schwankung_after` are described under *Lexicon*.

## What to build

- **The Adjektivflexion Rule** with its four Subrules. The Schwankung comes from `lexicon.schwankung_after`. Fill its data with the ↑1526 entry *mancher* in the Plural.
- **The Adjektivstamm Rule:**
  - degree ≠ Positiv → Undetermined (rule); the degree comes from `parse.degree`, a `GIVEN` fact;
  - `adjektivstamm/hoch`, `adjektivstamm/el-tilgung`, `adjektivstamm/er-nach-diphthong` (both stems standard, the shortened one first), `adjektivstamm/stamm-e`, `adjektivstamm/unveraendert`.
- **The Adjektivform Rule:**
  - `adjektivform/unveraenderlich`, from `lexicon.invariable_adjective`. Fill its data from ↑466–467: colour words in a full vowel, *prima/trendy/sexy*, *-er* place-name derivatives.
  - `adjektivform/endung`: each stem × each chosen Adjektivflexion.
- The strong and weak ending tables in `rules/tables.py`.
- Subrule templates for all of these.

## Acceptance criteria

Rule tests on hand-built `Doc`s:

- [ ] *dem kleinen Kind* → schwach (`adjektivflexion/artikelwort-mit-endung`), *kleinen*.
- [ ] *ein rotes Buch* → stark (`adjektivflexion/artikelwort-ohne-endung`), *rotes*.
- [ ] *kaltes Wasser* → stark (`adjektivflexion/ohne-artikelwort`).
- [ ] *manche kluge Leute* → both stark and schwach; forms *kluge* and *klugen*, both standard.
- [ ] *das hohe Haus*; *ein dunkler Wald*; *ein teures Kleid* (forms *teures* and *teueres*); *die müden Kinder*.
- [ ] *ein lila Kleid* → *lila* (invariable).
- [ ] A comparative (*den größeren Hund*, `Degree=Cmp`) → Undetermined (rule).
- [ ] *klein* is added to the reading-and-forcing check in `tests/test_paradigm.py` (issue 11), including the forced Adjektivflexion.
- [ ] With the real model:
  - *kleinen* and *rotes* in *Ich gebe dem kleinen Kind ein rotes Buch.* are regenerated;
  - *alten* in *Er wohnt mit dem Bruder meines alten Freundes in der Stadt.* is regenerated;
  - *kluge* in *Wegen des starken Windes blieben manche kluge Leute zu Hause.* has forms *kluge* and *klugen*.

## Notes

- `schwankung_after` and `invariable_adjective` are closed facts (issue 13). The doc lists name only the listed words, and the Lexicon answers False for every other word.
- Their TOML keys follow issue 13's scheme: the ↑1526 entry is keyed `"mancher Plural"`.
