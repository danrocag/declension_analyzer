# 06 Suitability and Candidate forms

Status: resolved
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

- [x] *mit dem Kind*, hand-built: *dem* is suitable.
  - Its masked Derivation takes the Numerus from *Kind* and lists `morph.Number(dem)` as hidden. (Partly: see Comments.)
  - Its Candidate forms are *der die das den dem des*, in the spec's cell order.
- [x] Toy Rules:
  - a word whose Candidate forms are just its observed form is an Abstention (the at-least-one-other-form rule);
  - `chosen == {}` cells are recorded with kind `grammar`;
  - Undetermined cells are recorded with their kind.
- [x] A word whose masked Derivation is Undetermined is an Abstention, and its reason names the root cause.
- [x] `check_blanks` hides all the given words at once: two words that only show each other's Numerus fail together.

## Comments

Implemented. Choices that later issues should know:

- **Where `check_blanks` lives.** It is `pipeline.check_blanks(doc, token_ids, lexicon)`, next to `analyze`, not in `suitability.py`. Both need steps 1–2 for the whole sentence (the clause rule looks at every word), and `suitability.py` would otherwise have to import `pipeline.py`, which imports it. `suitability.judge(words, lexicon)` does steps 3–6 for words judged together: `analyze` calls it once per word, `check_blanks` once for all the Blanks.
- **`morph.Number(dem)` is not listed as hidden in *mit dem Kind*.** The Numerus Rule reads the noun first (issue 02). In *mit dem Kind*, *Kind* shows the Numerus, so the Rule never reads *dem*'s Numerus and there is nothing to hide. The test asserts that. The hidden listing is tested where it does happen: in a parse that gives *Kind* no Numerus, the masked Numerus lists `morph.Number(dem)` as hidden and is Undetermined (evidence).
- **Cells.** `suitability.cells(role)`: Artikelwörter 16, adjectives 32 (each cell stark, then schwach), nouns 8 (Kasus × Numerus, the Genus is not forced). Pronouns and proper names get no cells, so their reason includes "no Candidate forms". A cell is written `"Dativ Singular Neutrum"`, `"Nominativ Plural"`, `"Akkusativ Singular Maskulinum stark"`.
- **Values for issue 04.** `rules/tables.py` now has `SINGULAR`, `NUMERI`, `STARK`, `SCHWACH` and `FLEXIONEN`. The Adjektivflexion Rule must decide `"stark"`/`"schwach"`, because Candidate forms force those values.
- **Reasons**, in the order of the conditions:
  - `cannot be derived: <root causes>`;
  - `mismatch: the Rules give den, not der`;
  - (step 2) `a word in its clause did not regenerate: der`;
  - `cannot be derived as a Blank: <root causes>` and `as a Blank, the Rules give …, not …`;
  - `no Candidate forms`, `the Candidate forms (…) lack …` and `only one Candidate form: …`.

  A root cause is written `Numerus(___): nothing visible in the phrase shows the Numerus`. `Decision.root_causes()` and `Decision.walk()` are new in the core.
- **Cells without a form.** The reason of a `grammar` cell names the Subrule: `the grammar has no form here (artikelwortform/ein-ohne-plural)`.
- **`--blanks` output**: `{"text", "blanks": [token ids], "suitable": every Blank suitable, "words": [the word JSON of each Blank]}`. A token that is not a declined word is an error (exit status 2).
- The toy-Rule tests swap a role's form Question with `monkeypatch.setitem(QUESTION_FOR_ROLE, …)`.
