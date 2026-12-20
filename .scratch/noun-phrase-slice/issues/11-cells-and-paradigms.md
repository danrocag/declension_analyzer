# 11 Cells and Paradigms: one home in the rules package

Status: resolved
Blocked by: 02, 06

Spec: [spec.md](../spec.md), sections *Questions and their Rules* (the helper `zelle`), *Analysing a sentence* step 4, and *Code layout*. Terms: **Cell** and **Paradigm** in [GLOSSARY.md](../../../GLOSSARY.md).

## Why

A word's Cell is read in one module and forced in another, and nothing checks that the two agree:

- `zelle()` in `rules/phrase.py` reads the Cell. It asks `Kasus`, `Numerus` and `Genus` of the head noun and returns a `(kasus, spalte)` tuple.
- `Cell.forced()` in `suitability.py` forces the Cell. It sets the same Questions plus `Adjektivflexion`. In the same module, `cells(role)` lists the Cells of each kind of declined word, and `candidate_forms` looks up the head noun itself.
- `QUESTION_FOR_ROLE` in `rules/__init__.py` gives each kind of word its form Question.

Suppose a Rule reaches its Cell through a Question that `Cell.forced` doesn't force. Then every Cell gives the same form, and the word becomes an Abstention ("only one Candidate form") without any error. Issues 03–05 add three more Rules that read Cells.

## What to build

A new module `rules/paradigm.py` that owns everything about Cells.

- **`Cell`** holds a Kasus, a Numerus and a Genus.
  - The Genus is `None` in the Plural. It is also `None` in a noun's Cells to force, because the noun keeps its own Genus.
  - stark/schwach is **not** part of a Cell.
  - `Cell.spalte` gives the Genus in the Singular, or `"Plural"`. The form tables in `rules/tables.py` therefore stay keyed by (Kasus, Spalte).
- **Reading a Cell.** Rename `zelle(ctx, noun)` (for example to `cell_of`) and make it return a `Cell`. A Cell that has been read always has its Genus in the Singular. Update its caller in `rules/artikelwort.py`.
- **One Paradigm per kind of declined word.** These replace `QUESTION_FOR_ROLE` and `suitability.cells`:

  | Kind | Form Question | Cells |
  |---|---|---|
  | Artikelwort | `Artikelwortform` | each Kasus × Maskulinum, Femininum, Neutrum, Plural (16) |
  | Adjektiv | `Adjektivform` | the same 16, each forced stark and then schwach |
  | Substantiv | `Substantivform` | each Kasus × Singular, Plural (8); the noun keeps its Genus |
  | Eigenname | `Eigennamenform` | none in this slice |
  | Pronomen | `Pronomenform` | none in this slice |

- **Forcing.** For a word, give the list of (label, forced answers) over its Paradigm.
  - Keep today's order: Kasus outermost, then the Spalte, then stark before schwach.
  - Keep today's labels ("Nominativ Singular Maskulinum stark").
  - The module finds the noun the word's Cell sits on (its head noun, or the word itself), so Suitability no longer has to.

Then update the callers:

- `suitability.candidate_forms` loops over that list. For each entry it derives the form Question with those forced answers and collects the forms. `suitability.py` no longer imports `Kasus`, `Numerus`, `Genus`, `Adjektivflexion` or the Cell constants of `rules/tables.py`, and no longer calls `parse.head_noun`.
- `pipeline.derive_all` takes each word's form Question from its Paradigm.
- `explain` uses the Paradigms to decide whether a Question is a form Question.
- `paradigm.py` lives under `rules/`, so `tests/test_rule_convention.py` applies to it. It reads the parse only through `parse` queries.

## Tests

- Add a new `tests/test_paradigm.py` with two kinds of test:
  - **The Cells and labels of each Paradigm.** Move `test_the_cells_of_each_role` here from `tests/test_suitability.py`.
  - **Reading and forcing agree.** For each Paradigm that has a Rule, take a word whose form depends on every forced dimension. For every Cell in which the form Question gets a form, every forced Question must appear in the Derivation (`derivation.walk()`). Today that word is *der* in *mit dem Kind*, hidden. Skip Cells without a form (*ein* in the Plural). Don't use words whose form ignores the Cell (*lila*). Issues 03–05 each add their kind of word to this test.
- The three toy-Rule tests in `tests/test_suitability.py` swap the form Question by monkeypatching the Paradigm table instead of `QUESTION_FOR_ROLE`.
- Every other test passes unchanged.

## Acceptance criteria

- [x] `rules/paradigm.py` holds `Cell`, reading a Cell, forcing, and the Paradigms. `zelle`, `QUESTION_FOR_ROLE`, `suitability.Cell`, `Cell.forced` and `suitability.cells` are gone.
- [x] `suitability.py` names no Question type and doesn't look up the head noun.
- [x] The JSON output is unchanged: the same Candidate forms in the same order, and the same `cells_without_form` labels.
- [x] `tests/test_paradigm.py` covers the Cells of each Paradigm and the reading-and-forcing check for *der*.
- [x] `uv run pytest -m "not model"` passes.
- [x] The spec's *Questions and their Rules* (the helper line), *Analysing a sentence* step 4 and *Code layout* describe the new module.

## Comments

Implemented. Choices that later issues should know:

- **The interface of `rules/paradigm.py`:**
  - `Cell(kasus, numerus, genus=None)`, frozen, with `spalte` and `str(cell)` ("Dativ Singular Neutrum", "Dativ Plural").
  - `cell_of(ctx, noun) -> Cell` asks `Kasus`, `Numerus` and, in the Singular only, `Genus`, in that order, as `zelle` did. The der Rule now writes `DER[cell.kasus, cell.spalte]`.
  - `PARADIGMS`: role → `Paradigm(question, cells, flexionen)`. `Paradigm.forcings(noun, word)` gives `(label, forced answers)` per Cell; the adjective's Paradigm has `flexionen = FLEXIONEN`, so each Cell is forced stark and then schwach.
  - `forcings(word)` finds the noun the Cell sits on (`parse.head_noun`, or the word itself) and returns its Paradigm's forcings. `form_question(word)` and `is_form_question(q)` read the Paradigms.
- **The reading-and-forcing check** in `tests/test_paradigm.py` reads its words from the `CHECKED` table (kind → words). A guard test asserts that every Paradigm whose form Question has a Rule has words there, so adding the Adjektivform or Substantivform Rule (issues 04, 05) fails that guard until *klein* or *Kind* is added. The check skips Cells without a form and Undetermined Cells, and requires at least one Cell with a form.
- The toy-Rule tests in `tests/test_suitability.py` swap a form Question with `swap_form_question(monkeypatch, role, Question)`, which replaces the role's Paradigm by a copy with another `question`.
- The JSON for the acceptance sentences (and a few with *dieser*, *jeder*, *kein*, *unser*) is byte-identical before and after.
