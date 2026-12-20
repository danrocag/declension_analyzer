# 03 Remaining Artikelwörter: dieser type and ein type

Status: resolved
Blocked by: 02, 11, 12, 13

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

- [x] *dieser* and *mancher* in all 16 cells (through `forced`), matching the doc's *dieser* table.
- [x] *ein*: 12 Singular cells correct. The 4 Plural cells give `chosen == {}` with Subrule `artikelwortform/ein-ohne-plural`.
- [x] *kein* and *mein* in all 16 cells, including the Plural (*keine, keinen, keiner*).
- [x] HatEndung is *no* for *ein* in Nom Sg Mask, Nom Sg Neutr and Akk Sg Neutr. It is *yes* in the other *ein* cells and always *yes* for *der* and *dieser*.
- [x] *unser* and *euer* are Undetermined (rule): out of scope.
- [x] *dieser* and *ein* are added to the reading-and-forcing check in `tests/test_paradigm.py` (issue 11).
- [x] With the real model:
  - *ein* in *Ich gebe dem kleinen Kind ein rotes Buch.* is regenerated;
  - *meines* in *Er wohnt mit dem Bruder meines alten Freundes in der Stadt.* is regenerated;
  - *manche* in *Wegen des starken Windes blieben manche kluge Leute zu Hause.* is regenerated.

## Comments

Implemented. Choices that later issues should know:

- **HatEndung** decides `True` or `False` (the prose shows *yes* / *no*). Issue 04's Adjektivflexion asks it of `artikelwort_before(adj)`. For *der* and the *dieser* type it doesn't read the Cell; for the *ein* type it reads the Cell with `cell_of`. In the Plural the *ein* type has an ending (*keine*), and so does *ein* itself, although *ein* has no Plural form.
- **One table decides the zero ending.** `rules/tables.py` has `DIESER_ENDUNGEN` and `EIN_ENDUNGEN`, written like the doc's tables. The zero ending is `–` in the table and `KEINE_ENDUNG` (`""`) in the dict. HatEndung's `ein-typ-endungslos` Subrule applies exactly where `EIN_ENDUNGEN` has no ending, so the two can't disagree.
- **Forms are built on the lower-cased lemma**, so a capitalised lemma at the start of a sentence still gives *keinen*. The *dieser* stem is the lemma without *-er* (`dies`, `manch`, `jen`).
- **ein in the Plural.** For the lemma *ein*, the Rule asks the Numerus first and decides no form in the Plural without asking the Kasus. In *ein*'s explanation the Numerus line therefore comes before the Kasus line. Other Artikelwörter keep the order Kasus, Numerus, Genus.
- **Templates and params**, e.g.:
  - `manche = manch + -e for the Nominativ Plural (dieser type)`, params `stamm`, `endung`, `kasus`, `spalte`;
  - `ein = ein + no ending for the Akkusativ Neutrum (ein type)` and `meines = mein + -es for the Genitiv Maskulinum (ein type)`, params `lemma`, `endung`, `kasus`, `spalte`. The `endung` param is `-es`, or `no ending`;
  - `no form: the indefinite article ein has no Plural`;
  - HatEndung: `yes: der always has an ending`, `no: ein has no ending in the Akkusativ Neutrum`, `yes: kein has an ending in the Dativ Neutrum`.
- **Tests that changed because *ein* now has a Rule:** `test_pipeline.py` (*ein* is no longer among the words without a Rule; its blank is suitable, with the four Plural Cells as `grammar`) and `test_cli.py` (the same).
- With the real model, *ein*, *meines* and *manche* in the three sentences are regenerated and suitable. Their Candidate forms are *ein eine einen einem einer eines*, *mein meine meinen meinem meiner meines*, and *mancher manche manches manchen manchem*. The JSON of every *der* is unchanged.
- The Genitiv *-en* of *mancher* (↑356) stays out of scope, as the spec says. Only *manches* is generated in the Genitiv Singular Maskulinum/Neutrum.
