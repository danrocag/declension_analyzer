# 12 The word analysis module: steps 1–6 behind analyze and check_blanks

Status: resolved
Blocked by: 07, 11

Spec: [spec.md](../spec.md), sections *Analysing a sentence* and *Code layout*.

## Why

Judging one word is split between two modules, and each points at the other:

- `pipeline.py` runs steps 1 and 2 and builds a mutable `WordAnalysis`. The clause rule appends to its `clause_reasons`. Its `blank` stays `None` until `analyze` or `check_blanks` sets it.
- `suitability.py` runs steps 3–6. It imports `WordAnalysis` from `pipeline.py` under `TYPE_CHECKING`. Its `full_reasons` repeats the step-1 check that `WordAnalysis.regenerated` already makes.
- The Abstention reasons are put together from pieces in both modules.

The tests already go through `pipeline.analyze` and `pipeline.check_blanks`. The only exception was `suitability.cells`, and issue 11 moves it. So those two calls are already the real interface.

## What to build

- **New module `analysis.py` holding steps 1–6.** It contains:
  - `WordAnalysis`, `Blank` and `CellWithoutForm`;
  - the full Derivation and the clause rule;
  - the masked Derivation and the Candidate forms;
  - the Suitability conditions, the correct forms and the Distractors.

  Its docstring lists the six steps. Delete `suitability.py`.
- **`pipeline.py` keeps only the article level:** `MODEL`, `load_model`, `sentence_json`, `blanks_json` and `analyse_article`.
- **The interface stays exactly as it is:**
  - `analyze(doc, lexicon)`: every word with a role, each judged as a Blank on its own;
  - `check_blanks(doc, token_ids, lexicon)`: the given words as the Blanks of one exercise. It still raises `ValueError` for a word that isn't declined.
- **Results are finished when they are returned.**
  - `WordAnalysis` and `Blank` are frozen dataclasses.
  - `WordAnalysis.blank` is always a `Blank`, never `None`, and `clause_reasons` is complete.
  - Step 1 still runs for every word before step 2. An intermediate step-1 record is fine, as long as it stays private to the module.
- The step-1 reasons come from `WordAnalysis.regenerated` and `mismatch`, not from a second check.
- The clause rule keeps comparing against `KASUS_FUNKTION`, imported from `rules/phrase.py`.
- `WordAnalysis.to_json` and `Blank.to_json` move with their types. The JSON format doesn't change.
- `cli.py` keeps importing from `pipeline.py`.

## Tests

No new tests, because the interface doesn't change. The tests only change their imports:

- `tests/test_suitability.py`, `tests/test_clause_rule.py` and `tests/test_explain.py` import `analyze` and `check_blanks` from `analysis`. `blanks_json` still comes from `pipeline`.
- `tests/test_pipeline.py` and `tests/test_wikipedia.py` don't change.

List fields stay lists, so assertions like `clause_reasons == []` still hold.

## Acceptance criteria

- [x] `analysis.py` holds steps 1–6, `suitability.py` no longer exists, and `pipeline.py` holds only the article level.
- [x] No module imports `WordAnalysis` under `TYPE_CHECKING`.
- [x] `WordAnalysis` and `Blank` are frozen, and `blank` is never `None`.
- [x] Every Abstention reason is put together in `analysis.py`.
- [x] The JSON output is unchanged.
- [x] `uv run pytest -m "not model"` passes, with only import changes in the tests.
- [x] The spec's *Analysing a sentence* and *Code layout* name `analysis.py` for steps 1–6, instead of `pipeline.py` and `suitability.py`.

## Comments

Implemented. Choices that later issues should know:

- **The step-1 record.** `_FullDerivation` (token, role, question, derivation) holds `regenerated` and `mismatch`. `WordAnalysis` subclasses it and adds `clause_reasons` and `blank`, so the step-1 reason (`_full_reasons`) and `WordAnalysis` read the same two properties. `_FullDerivation` stays private: `analyze` and `check_blanks` return only `WordAnalysis`.
- **The clause rule** returns its reasons by token index (`dict[int, list[str]]`) instead of appending to the words. Each word gets its own list, so `clause_reasons == []` still holds.
- **Flow.** `analyze` and `check_blanks` both call `_full_derivations` (steps 1 and 2, the whole sentence, one Context) and then `_judge` (steps 3–6, one Context with all the Blanks hidden). `analyze` calls `_judge` once per word.
- All the helpers in `analysis.py` are private (`_candidate_forms`, `_root_causes`, the `_…_reasons`). `GRAMMAR` and `CellWithoutForm` are public.
- `pipeline.py` imports `analyze` and `check_blanks` from `analysis.py` for its own use. The JSON for the acceptance sentences and both `--blanks` cases is byte-identical before and after.
