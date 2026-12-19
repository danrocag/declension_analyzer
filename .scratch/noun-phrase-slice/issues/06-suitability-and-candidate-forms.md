# 06 Suitability and Candidate forms

Status: ready-for-agent
Blocked by: 02

Spec: [spec.md](../spec.md), section *Analysing a sentence*: steps 3–6 and *Several Blanks in one exercise*. The `blank` section is under *Output*.

The clause rule (step 2) is issue 07. Explanations and topics are issue 08.

## What to build

- **`suitability.py`:**
  - step 3: the masked Derivation;
  - step 4: Candidate forms, by forcing every cell with the word hidden (the cell lists are in the spec). Cells without a form are recorded with their kind: `grammar` for `chosen == {}`, otherwise the Undetermined kind;
  - step 5: the Suitability conditions, except the clause rule. Every failed condition goes into `reasons`;
  - step 6: correct forms and Distractors;
  - `check_blanks(doc, token_ids)`.
- **The `blank` section of the JSON**: `suitable`, `reasons`, `candidates`, `correct`, `cells_without_form`. The keys `explanation` and `topics` are present but empty until issue 08.
- **CLI:** `sentence … --blanks 2,3` prints the `check_blanks` result.

## Acceptance criteria

The tests use only the Rules from issue 02 (the *der* article) plus toy Rules, so this issue doesn't wait for issues 03–05. The full examples are checked in issue 10.

- [ ] *mit dem Kind*, hand-built: *dem* is suitable.
  - Its masked Derivation takes the Numerus from *Kind* and lists `morph.Number(dem)` as hidden.
  - Its Candidate forms are *der die das den dem des*, in the spec's cell order.
- [ ] Toy Rules:
  - a word whose Candidate forms are just its observed form is an Abstention (the at-least-one-other-form rule);
  - `chosen == {}` cells are recorded with kind `grammar`;
  - Undetermined cells are recorded with their kind.
- [ ] A word whose masked Derivation is Undetermined is an Abstention, and its reason names the root cause.
- [ ] `check_blanks` hides all the given words at once: two words that only show each other's Numerus fail together.
