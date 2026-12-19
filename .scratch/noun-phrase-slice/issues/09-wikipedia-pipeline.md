# 09 Wikipedia pipeline

Status: ready-for-agent
Blocked by: 08

Spec: [spec.md](../spec.md), sections *Sentence pre-filter*, *Command line and Wikipedia*, and *Output* (the article level).

## What to build

- **`prefilter.py`**, with the spec's conditions and thresholds as module constants. Each rejection carries its reason.
- **`wikipedia.py`**: fetches the plain-text extract of a German Wikipedia article through the API (`action=query&prop=extracts&explaintext`). It sends the User-Agent `declension-analyzer/0.1` with no personal data.
- **`pipeline.analyse_article(title, text)`**: splits the text into sentences with spaCy, pre-filters them, analyses the rest, and returns the article JSON. Add a count of rejected sentences per reason (`"rejected": {"too long": 3, …}`).
- **CLI:** `declension-analyzer wikipedia "<Titel>"` prints the article JSON.

## Acceptance criteria

- [ ] One test per pre-filter condition, both rejecting and accepting.
- [ ] A test of `wikipedia.py` with the HTTP call mocked. Tests never touch the network.
- [ ] A test of `analyse_article` on a short fixed text (no network), checking the JSON shape.
- [ ] A manual run of `declension-analyzer wikipedia "Hund"` prints valid JSON. Note the sentence and rejection counts in this issue's Comments.
