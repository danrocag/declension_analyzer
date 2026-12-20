# 09 Wikipedia pipeline

Status: resolved
Blocked by: 08

Spec: [spec.md](../spec.md), sections *Sentence pre-filter*, *Command line and Wikipedia*, and *Output* (the article level).

## What to build

- **`prefilter.py`**, with the spec's conditions and thresholds as module constants. Each rejection carries its reason.
- **`wikipedia.py`**: fetches the plain-text extract of a German Wikipedia article through the API (`action=query&prop=extracts&explaintext`). It sends the User-Agent `declension-analyzer/0.1` with no personal data.
- **`pipeline.analyse_article(title, text)`**: splits the text into sentences with spaCy, pre-filters them, analyses the rest, and returns the article JSON. Add a count of rejected sentences per reason (`"rejected": {"too long": 3, …}`).
- **CLI:** `declension-analyzer wikipedia "<Titel>"` prints the article JSON.

## Acceptance criteria

- [x] One test per pre-filter condition, both rejecting and accepting.
- [x] A test of `wikipedia.py` with the HTTP call mocked. Tests never touch the network.
- [x] A test of `analyse_article` on a short fixed text (no network), checking the JSON shape.
- [x] A manual run of `declension-analyzer wikipedia "Hund"` prints valid JSON. Note the sentence and rejection counts in this issue's Comments.

## Comments

Implemented. Choices:

- **Rejections.** `prefilter.rejection(sent)` returns the reason of the first condition that holds, in the spec's order, so the counts add up to the number of rejected sentences. The reasons are: `too short`, `too long`, `no final punctuation`, `no finite verb`, `line break`, `unbalanced brackets or quotes`, `more than one bracket pair`, `too much foreign material, numbers or symbols`.
- **Outer whitespace is stripped first** (`parse.without_outer_space`). spaCy attaches a paragraph break to the sentence before it, which would otherwise count as a line break.
- **Brackets and quotes.** Balanced means:
  - `(` `)` and `[` `]` nest properly;
  - `„` is closed by `“` or `”`, and `“` (English) by `”`;
  - guillemets close either way round (`»…«` or `«…»`);
  - a straight `"` closes the one before it.

  Single quotes are not checked: `’` doubles as an apostrophe.
- **Foreign material** is POS `X` (TIGER `FM`, and `XY` for non-words), `NUM` or `SYM`. spaCy tags `€` as `PROPN`, so it doesn't count.
- **Labels stay in `parse.py`.** The helpers that read spaCy's labels (`is_finite_verb`, `is_foreign_number_or_symbol`) live there, so it stays the only module that knows them.
- **Sentences.** Each sentence that passes is analysed as a Doc of its own (`sent.as_doc()`), so token indices count from the start of the sentence, as with `sentence --blanks`.
- **Signatures.** `analyse_article(title, text, *, origin="Wikipedia", nlp=None, lexicon=None)`: the keyword arguments let tests pass a hand-built Doc. `wikipedia.fetch_extract(title)` returns the title after redirects along with the text.
- **No network in tests.** `tests/conftest.py` has an autouse fixture that makes every HTTP request through `requests` fail.

**Manual run** of `declension-analyzer wikipedia "Hund"` on 2026-12-20. It printed valid JSON (16.7 MB). *Hund* redirects to *Haushund*.

- 1012 sentences: 464 analysed, 548 rejected.
  - too short: 375. Mostly the pieces of section headings (`== Geschichte ==`), which spaCy splits into tiny sentences.
  - no final punctuation: 67
  - no finite verb: 52
  - too long: 26
  - more than one bracket pair: 13
  - line break: 8
  - unbalanced brackets or quotes: 5
  - too much foreign material, numbers or symbols: 2
- 4299 declined words: 761 regenerated, 754 suitable Blanks (all forms of *der*), 14 mismatches, 39 words hit by the clause rule.
- Most mismatches are the parser's misreadings. Two are a capitalised *Der* in a title in mid-sentence (*Bild Der heilige Hieronymus*), which only matches as a sentence start.
- A third of the output is the `cells_without_form` of nouns and adjectives that have no Rule yet. It shrinks with issues 03–05.
