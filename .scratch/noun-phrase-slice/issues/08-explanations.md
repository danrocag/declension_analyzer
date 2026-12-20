# 08 Explanations

Status: resolved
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

- [x] *Ich gebe dem kleinen Kind ein rotes Buch.*, with the real model, for *dem*:
  - `explanation` names the Dativ and its source (Dativobjekt), the Numerus and the word it comes from, the Neutrum of *Kind*, and the definite-article form;
  - `blank.explanation` shows *dem* as `___` and takes the Numerus from *Kind*.
- [x] A toy Subrule with an empty template doesn't appear in the prose, but its children do.
- [x] An Undetermined Decision appears as "cannot be decided" with its reason.
- [x] `topics` lists every Subrule id in the masked Derivation once.

## Comments

Implemented: `explain.prose(decision, doc, hidden)` and `explain.topics(decision)`. They fill `explanation` (from the full Derivation) and `blank.explanation` / `blank.topics` (from the masked one). Choices:

- **Template convention**, written down in `rules/__init__.py` for issues 03–05:
  - a form Question reads `{value} = how the form is built`;
  - any other Question reads `{value}: why`.

  All existing templates now follow it. *dem* reads:

  ```
  dem = the definite article in the Dativ Neutrum
  Dativ: the phrase is the Dativobjekt
  Singular: the parser's reading of Kind
  Neutrum: the Genus of Kind
  ```
- **In `blank.explanation`, the Blank's own forms are `___` too** (`___ = the definite article in the Dativ Neutrum`), not only words named in params. The learner's explanation should use only what the learner sees, and the form is what they have to find. `rules.is_form_question(q)` tells which Decisions hold a word's forms.
- **Undetermined:** `Numerus(Kind) cannot be decided: nothing visible in the phrase shows the Numerus`.
- **Schwankung:** `Kind / Kinde (marked)`.
- **Values:** a `bool` is `yes`/`no` (for HatEndung in issue 03), and `{}` is `no form`.
