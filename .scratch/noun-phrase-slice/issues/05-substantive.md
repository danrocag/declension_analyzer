# 05 Nouns

Status: ready-for-agent
Blocked by: 02, 11, 12, 13

Spec: [spec.md](../spec.md), section *Questions and their Rules*: the rows for Flexionsklasse, GenitivEndung and Substantivform. The Lexicon methods `weak_masculine`, `mixed_noun`, `fixed_phrase_dativ_e` and `plural` are described under *Lexicon*.

## What to build

- **The Flexionsklasse Rule**: K5, mixed nouns → Undetermined (rule), K4, K1, K2. Article-less proper names are not nouns here; their role is `Eigenname`, which has no Rule.
- **The GenitivEndung Rule**, with its five Subrules (↑302–306).
- **The Substantivform Rule**:
  - class I;
  - class II: Genitiv; Dativ through the fixed phrase, the optional *-e* (marked), or no ending;
  - class IV;
  - class V: from `lexicon.plural`, with Dativ Plural *-n* unless the plural ends in *-n* or *-s*; otherwise the observed-form fallback.
- **Lexicon data:**
  - weak masculines: the nouns the doc names under ↑329–332, as a closed list;
  - mixed nouns (↑337–340);
  - fixed phrases with Dativ-e (↑317): *zu/nach Haus*, *bei Tag*, *zu Feld*, *in Grund* …
  - `plural`, which returns `None` from both sources in this slice.
- Subrule templates for all of these.

## Acceptance criteria

Rule tests on hand-built `Doc`s:

- [ ] *dem kleinen Kind* → *Kind* standard and *Kinde* marked.
- [ ] *aus Holz*, with no declined word before it → *Holz* only (↑319).
- [ ] *zu Hause* → *Hause*.
- [ ] Genitiv:
  - *des Windes* → *Windes* and *Winds*;
  - *des Kreises* → *-es* only;
  - *des Busches* → both;
  - *des Segels* → *-s* only;
  - *des Zoos* → *-s* only.
- [ ] Weak masculines:
  - *der Prinz* / *den, dem, des Prinzen*;
  - *dem Jungen*.
- [ ] *der Name* → Undetermined (rule).
- [ ] *die Stadt* → *Stadt* in all four Singular cells.
- [ ] Plural through the test source in `tests/helpers.py` (issue 13) with plural *Kinder* → *Kinder*, and *Kindern* in the Dativ. With plural *Autos* → *Autos* in the Dativ.
- [ ] Plural without a Lexicon plural → the observed form (`substantivform/V-aus-dem-satz`, Premise source `OBSERVED_FORM`). With the noun hidden → Undetermined (lexicon).
- [ ] *Kind* is added to the reading-and-forcing check in `tests/test_paradigm.py` (issue 11).
- [ ] With the real model:
  - *Kind* and *Buch* in *Ich gebe dem kleinen Kind ein rotes Buch.* are regenerated;
  - *Windes* and *Hause* in *Wegen des starken Windes blieben manche kluge Leute zu Hause.* are regenerated;
  - *Präsidenten* in *Der Student hilft dem alten Präsidenten.* is a mismatch.

## Notes

- `weak_masculine`, `mixed_noun` and `fixed_phrase_dativ_e` are closed facts (issue 13). The doc lists name only the listed nouns, and the Lexicon answers False for every other noun.
- Their TOML keys follow issue 13's scheme, for example `"zu haus"` for *zu Hause*.
