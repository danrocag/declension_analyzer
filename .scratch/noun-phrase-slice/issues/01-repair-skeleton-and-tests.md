# 01 Repair the skeleton and set up tests

Status: resolved
Blocked by: —

Spec: [spec.md](../spec.md), sections *Command line and Wikipedia*, *Code layout*, *Testing*.

## What to build

- Delete `src/declension_analyzer/analyze.py` and `src/declension_analyzer/scrape.py`. They are broken stubs: `analyze_article` is defined twice, `spacy` isn't imported, `trim` and `validate` don't exist, and the import in `scrape.py` fails. Keep the `requests` dependency for issue 09.
- Add `src/declension_analyzer/__init__.py` and `cli.py`: an argparse CLI with the subcommands `sentence` and `wikipedia`.
  - For now, `sentence "<Satz>"` parses the sentence with `de_core_news_sm` and prints one line per token: index, text, lemma, POS, dep, head, morph.
  - `wikipedia` prints "not implemented yet" and exits with status 1.
- Point `[project.scripts] declension-analyzer` in `pyproject.toml` to `declension_analyzer.cli:main`.
- Declare `de-core-news-sm` 3.8.0 as a dependency through its wheel URL: `https://github.com/explosion/spacy-models/releases/download/de_core_news_sm-3.8.0/de_core_news_sm-3.8.0-py3-none-any.whl`. Add `pytest` as a dev dependency, then update `uv.lock`.
- Add a test helper `make_doc(rows)` that builds a spaCy `Doc` by hand on `spacy.blank("de").vocab`, so Rule tests need no model:

  ```python
  doc = make_doc([
      # word    lemma   pos     dep     head  morph
      ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
      ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
      ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
  ])
  ```

  `head` is the absolute token index, and the root points to itself. `spacy.tokens.Doc(vocab, words=…, heads=…, deps=…, pos=…, morphs=…, lemmas=…)` accepts exactly this.
- Register a pytest marker `model` for tests that load `de_core_news_sm`.

## Acceptance criteria

- [x] `uv run declension-analyzer sentence "Ich gebe dem kleinen Kind ein rotes Buch."` prints the parse. *dem* and *kleinen* show `nk` with head *Kind*, and *Kind* shows `da` with head *gebe*.
- [x] `uv run pytest` passes. It includes a test of `make_doc` (heads, deps, morph, lemma and sentence start readable on the built `Doc`) and one `model` test that loads the model.
- [x] `uv run pytest -m "not model"` passes without loading the model.

## Notes

- The working tree contains an untracked folder `src/declension_analyzer/prototype_architecture/`. It is a throwaway prototype, kept on branch `prototype/architecture`. Do not commit it to main.

## Comments

Resolved in commit 358418b.
