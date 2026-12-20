# 02 Tracer bullet: the definite article from parse to JSON

Status: resolved
Blocked by: 01

Spec: [spec.md](../spec.md), sections:

- *Core*;
- *Reading the parse*;
- *Lexicon*;
- *Questions and their Rules*: the rows for Kasus, Numerus and Genus, and Subrule 1 of Artikelwortform;
- *Analysing a sentence*, step 1;
- *Output*: the fields `forms`, `regenerated`, `derivation`.

This issue builds one thin path through every layer. Later issues widen it.

## What to build

- **`derivation.py`**, complete as specified:
  - `Question`, `Source` (with `GIVEN`), `Premise`, `Subrule`;
  - `Decision`, where `chosen` is `None` for Undetermined (with a kind: `rule`/`lexicon`/`evidence`), `{}` for "no form", and otherwise value → Verdict;
  - `Context`, with `derive`, `ask`, `ask_all`, `fact`, `decide`, `undetermined`, `hidden` and `forced`;
  - `@rule`.
- **`parse.py`**, with **all** queries from the spec's table, plus `role`, `phrase_words` and the sentence-start matching. Later issues rely on them.
- **`lexicon/`**:
  - the interface with **all** methods from the spec's table;
  - `StackedLexicon`;
  - `SpacyLexicon` (Genus);
  - `DocListsLexicon`, reading `lexicon/data/doc_lists.toml`.

  In this issue, fill the data for `preposition_case` and `artikelwort_type` (all three types), each entry with its ↑. The other methods return `None` until their issues fill their data.
- **`rules/`**:
  - every Question from the spec, declared in `rules/__init__.py`, with `QUESTION_FOR_ROLE`;
  - `phrase.py`, with the Kasus, Numerus and Genus Rules;
  - `artikelwort.py`, with Artikelwortform Subrule 1 (`artikelwortform/der`) only; any other Artikelwort is Undetermined (rule) until issue 03;
  - `tables.py`, with the *der* table.
- **`pipeline.py`**: step 1 for every token with a role, giving `role`, `lemma`, `forms`, `regenerated` and `derivation`. Words whose Question has no Rule yet are Undetermined (rule).
- **`explain.to_json(decision)`**, the structured Derivation. Prose comes in issue 08.
- **CLI:** `sentence` prints the sentence JSON.

## Acceptance criteria

- [x] Core tests with toy Questions and Rules: remembered answers, children attached once, Undetermined spreading upwards (with its kind), hidden Premises (listed, value `None`), forced answers, cycle error, error on a second Rule for the same Question, error when a Rule returns without deciding.
- [x] Rule tests on hand-built `Doc`s, one or more per Subrule:
  - Kasus: `kasus/praeposition` (*mit dem Kind*); `kasus/wechselpraeposition-aus-parse` (*in der Stadt*, `Case=Dat` on *Stadt*); `kasus/funktion` for sb, oa, da, ag; `kasus/aus-parse`; Undetermined (evidence) when every phrase word is hidden.
  - Numerus: read from the noun first; falls back to the next word when the noun is hidden; Undetermined (evidence).
  - Genus: Plural; Lexicon; Undetermined (lexicon).
  - Artikelwortform: the *der* table in all 16 cells, through `forced`.
- [x] `declension-analyzer sentence "Ich gebe dem kleinen Kind ein rotes Buch."`:
  - *dem* has `forms` = `{"dem": "standard"}` and `regenerated: true`;
  - its Derivation shows `kasus/funktion` (Dativobjekt), `numerus/aus-parse` and `genus/lexikon`;
  - the other words are Undetermined (rule).
- [x] `declension-analyzer sentence "Die Katze sieht der Hund."`: *der* has `forms` `{"den": "standard"}` and `regenerated: false`.
- [x] A test fails if any module under `rules/` reads `.morph`, `.dep_`, `.lemma_` or `.head` of a token.

## Notes

- The prototype on branch `prototype/architecture` contains a starting point for `derivation.py`, `parse.py`, `lexicon.py` and the Kasus/Numerus/Genus/Artikelwortform Rules, for example `git show prototype/architecture:src/declension_analyzer/prototype_architecture/derivation.py`. The spec lists where it differs (*Changes since the prototype*).

## Comments

Implemented. Choices that later issues should know:

- `parse.governing_preposition(noun)` returns a `WordRef` to the preposition, not its lemma, so a Rule can pass the token to `lexicon.preposition_case(prep)` (and later `fixed_phrase_dativ_e(prep, noun)`). The Kasus Rule reads the lemma as a `GIVEN` Premise for its `praeposition` param.
- The parser's readings are named `morph.Case(…)`, `morph.Number(…)`, `morph.Gender(…)`, as issue 06 expects (`morph.Number(dem)`).
- `explain.to_json(decision, doc)` takes the doc too: labels and `WordRef`s need its text. It does not render hidden words as `___` yet; reasons built by the Context already do.
- A cell is `(Kasus, Spalte)`: `zelle(ctx, noun)` returns it, and the Spalte is a Genus or `"Plural"` (`tables.SPALTEN`). Subrule params use `kasus` and `spalte`.
- Genus in the Plural decides `"kein Genus"` (`genus/kein-genus-im-plural`).
- `default_lexicon()` lives in `lexicon/__init__.py`.
- The sentence-start match also covers a word after an opening quote or bracket, a colon, or an opening quotation mark (`„Der Hund …“`).

Resolved in commit a23c60a.
