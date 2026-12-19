# 03 Remaining Artikelwörter: dieser type and ein type

Status: ready-for-agent
Blocked by: 02

Spec: [spec.md](../spec.md), section *Questions and their Rules*: the rows for HatEndung and Artikelwortform. The type lists are in *Scope*.

## What to build

- Artikelwortform Subrules 2–4:
  - `artikelwortform/dieser-typ` (↑355): stem + *dieser* endings;
  - `artikelwortform/ein-ohne-plural` (↑441): *ein* in the Plural → `chosen == {}`;
  - `artikelwortform/ein-typ` (↑355, ↑447): lemma + *ein*-type endings, with the zero ending in Nom Sg Mask and Nom/Akk Sg Neutr.
- The HatEndung Rule, with its three Subrules and Undetermined (rule) for other Artikelwörter.
- The *dieser* and *ein*-type ending tables in `rules/tables.py`, with ↑ citations.
- Subrule templates for all of these. Wording follows the spec's *Explanations* section.

## Acceptance criteria

- [ ] *dieser* and *mancher* in all 16 cells (through `forced`), matching the doc's *dieser* table.
- [ ] *ein*: 12 Singular cells correct. The 4 Plural cells give `chosen == {}` with Subrule `artikelwortform/ein-ohne-plural`.
- [ ] *kein* and *mein* in all 16 cells, including the Plural (*keine, keinen, keiner*).
- [ ] HatEndung is *no* for *ein* in Nom Sg Mask, Nom Sg Neutr and Akk Sg Neutr. It is *yes* in the other *ein* cells and always *yes* for *der* and *dieser*.
- [ ] *unser* and *euer* are Undetermined (rule): out of scope.
- [ ] With the real model:
  - *ein* in *Ich gebe dem kleinen Kind ein rotes Buch.* is regenerated;
  - *meines* in *Er wohnt mit dem Bruder meines alten Freundes in der Stadt.* is regenerated;
  - *manche* in *Wegen des starken Windes blieben manche kluge Leute zu Hause.* is regenerated.
