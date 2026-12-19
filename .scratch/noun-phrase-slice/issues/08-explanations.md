# 08 Explanations

Status: ready-for-agent
Blocked by: 06

Spec: [spec.md](../spec.md), section *Explanations*. The fields `explanation`, `blank.explanation` and `blank.topics` are under *Output*.

## What to build

- **The prose renderer in `explain.py`:**
  - walks the Derivation depth first, each Decision once;
  - fills each Subrule template with `{value}` and the params;
  - renders hidden words as `___`;
  - omits Decisions whose template is empty;
  - keeps Duden citations out of the prose.
- **`explanation`**, from the full Derivation. It is also given for Abstentions, as far as the Derivation got. **`blank.explanation`**, from the masked Derivation.
- **`blank.topics`**: the Subrule ids in the masked Derivation.
- **A pass over all Subrule templates written so far**, for consistent wording: English prose, the doc's German terms, one short clause per Decision.

## Acceptance criteria

- [ ] *Ich gebe dem kleinen Kind ein rotes Buch.*, with the real model, for *dem*:
  - `explanation` names the Dativ and its source (Dativobjekt), the Numerus and the word it comes from, the Neutrum of *Kind*, and the definite-article form;
  - `blank.explanation` shows *dem* as `___` and takes the Numerus from *Kind*.
- [ ] A toy Subrule with an empty template doesn't appear in the prose, but its children do.
- [ ] An Undetermined Decision appears as "cannot be decided" with its reason.
- [ ] `topics` lists every Subrule id in the masked Derivation once.
