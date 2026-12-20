# 13 The Lexicon owns stacking, Premises and closed lists

Status: resolved
Blocked by: 02

Spec: [spec.md](../spec.md), section *Lexicon*.

## Why

- Every Lexicon fact is written three times: as a stub on the `Lexicon` interface, as a forwarder on `StackedLexicon`, and as a method on the source that answers it.
- Each source builds its own Premise and its own provenance string.
- Issues 04 and 05 add six facts. Some of their keys don't fit `DocListsLexicon._lookup`: `fixed_phrase_dativ_e(prep, noun)` needs two lemmas, and `schwankung_after(art, numerus)` needs a lemma and a Numerus.
- The spec makes the weak masculines a closed list ("not listed → False"). With today's stacking, a source that answers False for every unlisted noun stops all the sources after it. Only the order of the sources makes this safe, and nothing in the code shows that.

## What to build

### The Lexicon (`lexicon/__init__.py`)

- **One concrete `Lexicon(*sources)`** that asks its sources in order. `StackedLexicon` and the interface stubs are gone.
- **Rules don't change.** They keep calling the same typed methods with the same arguments: `genus`, `plural`, `weak_masculine`, `mixed_noun`, `artikelwort_type`, `preposition_case`, `fixed_phrase_dativ_e`, `invariable_adjective`, `schwankung_after`.
- **The Lexicon builds every `LEXICON` Premise** from a source's answer:
  - **name:** `fact(lemmas) [provenance]`. The lemmas of the token arguments are used as given, any other argument as text, all joined by spaces. Today's names stay the same: `artikelwort_type(der) [doc lists, ↑384]`, `preposition_case(mit) [doc lists, ↑895ff]`, `genus(Kind) [spaCy]`.
  - **token:** the last token among the arguments. That is the noun for `fixed_phrase_dativ_e(prep, noun)` and the Artikelwort for `schwankung_after(art, numerus)`.
- **Closed lists.** The Lexicon declares five closed facts once, each with its citation:
  - `weak_masculine` ↑329–332
  - `mixed_noun` ↑337–340
  - `invariable_adjective` ↑466–467
  - `fixed_phrase_dativ_e` ↑317
  - `schwankung_after` ↑1526

  Only when **every** source is silent on a closed fact does the Lexicon answer False. It records the False as a Premise that names the list, for example `weak_masculine(Präsident) [not in the doc lists, ↑329–332]`. A source stacked after the doc lists can therefore still answer.
- **The other four facts stay open.** When no source knows them, the Lexicon returns `None`.
- `default_lexicon()` returns a Lexicon over the doc lists first, then spaCy.

### The sources (the adapters at the seam)

- **A source has one method, `answer(fact, *args)`.** It is called with the typed method's own arguments and returns a value and a provenance label, or `None`.
- Sources no longer subclass `Lexicon` and no longer build Premises. Name them as sources, for example `DocListsSource` and `SpacySource`.
- **The doc lists source builds its keys generically:**
  - the lower-cased lemma of each token argument, plus any other argument as text, joined by spaces: `"mit"`, `"zu haus"`, `"mancher Plural"`;
  - the TOML stays one table per fact, and a missing table or key gives `None`;
  - adding a fact needs only a TOML table, no code;
  - provenance: `doc lists, <duden>`.
- **The spaCy source answers `genus` only,** from the parser's Gender on the noun. Provenance: `spaCy`.

### The test source (`tests/helpers.py`)

A source that answers from a dict (fact → key → value), keyed like the doc lists, with provenance `stub`. Issue 05's plural tests use it.

## Tests

Rewrite `tests/test_lexicon.py` for the new interface. Its `Stub(Lexicon)` and its `StackedLexicon` tests go. The new tests cover:

- sources asked in order, using the test source;
- an open fact that no source knows: `None`;
- a closed fact that no source knows: False, with the list's citation in the Premise name;
- a closed fact answered by a source stacked after the doc lists: that source's answer wins;
- keys for a two-token fact and for a token plus a value;
- the Premise resting on the last token argument;
- the existing doc lists and spaCy cases, which keep passing.

## Acceptance criteria

- [x] `StackedLexicon` and the per-source Premise building are gone. Each fact is written once, as a typed method on `Lexicon`.
- [x] The five closed facts answer False, recorded with their citation, only after every source is silent.
- [x] The Premise names asserted in `tests/test_pipeline.py` and `tests/test_phrase_rules.py` don't change, and those tests pass without edits.
- [x] The test source lives in `tests/helpers.py`.
- [x] `uv run pytest -m "not model"` passes.
- [x] The spec's *Lexicon* section describes the concrete Lexicon, the source seam, the generic keys and the closed-list rule.

## Comments

Implemented. Choices that later issues should know:

- **Files.** `lexicon/__init__.py` holds `Lexicon`, `CLOSED` (fact → citation) and `default_lexicon()`. The sources are `DocListsSource` in `lexicon/doc_lists.py` and `SpacySource` in `lexicon/spacy_source.py` (renamed from `spacy_lexicon.py`). The sources don't import the Lexicon, so `default_lexicon` imports them at the top of the module.
- **Keys.** `doc_lists.key(*args)` builds a key: each token as its lower-cased lemma, anything else with `str()`, joined by spaces. The test source `DictSource` in `tests/helpers.py` uses the same function. Issue 04 passes the Numerus as the string `"Plural"`, so its ↑1526 entry is keyed `"mancher Plural"`.
- **Premise names** use each token's lemma as spaCy gives it (not lower-cased), and `str()` for other arguments. The names of today's Premises are unchanged, and the JSON for the acceptance sentences is byte-identical before and after.
- **A closed fact's TOML table lists only the words that have the fact,** e.g. `[weak_masculine]` with `student = { value = true, duden = "↑329" }`. No table yet exists for the five closed facts: issues 04 and 05 add them. Until then each closed fact answers False with `[not in the doc lists, ↑…]`.
- `DocListsSource(tables)` takes the tables as a dict for tests; by default it reads `data/doc_lists.toml`. A source may answer `False` itself; only a silent source (`None`) lets the next one answer.
