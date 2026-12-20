# 10 Acceptance suite

Status: ready-for-agent
Blocked by: 04, 05, 07, 08, 11, 12, 13

Spec: [spec.md](../spec.md), section *Acceptance examples*.

## What to build

`tests/test_acceptance.py`, marked `model`, with one test per row of the spec's acceptance table. For each word it asserts:

- whether the word is suitable;
- its correct forms with Verdicts, where the table gives them;
- its Candidate forms, where the table gives them;
- the kinds of its cells without a form;
- for Abstentions, the reason, by kind or by a distinctive substring: "no Rule", "Numerus", "clause", "only one Candidate form", "mismatch";
- the content the spec requires of `explanation` and `blank.explanation`.

## Acceptance criteria

- [ ] Every row of the spec's acceptance table is covered and passes.
- [ ] `uv run pytest` (all tests, including `model`) passes.

## Notes

- If an expectation fails because the real parse differs from what the spec assumes (another label, another head), don't change the expectation silently. Describe the difference under `## Comments` in this file, set `Status: needs-info`, and stop.
