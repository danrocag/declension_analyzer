# 07 Clause rule: a mismatch counts against its clause

Status: ready-for-agent
Blocked by: 06

Spec: [spec.md](../spec.md), section *Analysing a sentence*, step 2.

## What to build

- After step 1, collect the mismatches: words whose Derivation is determined but doesn't contain the observed form.
- For each mismatch, take `parse.clause_of` (the nearest VERB/AUX ancestor). Every word whose phrase's Kasus was decided by `kasus/funktion` under that same clause becomes an Abstention. Its reason names the mismatching word: "a word in its clause did not regenerate: der".
- Phrases whose Kasus comes from the preposition table, or that sit under another clause, are unaffected.

## Acceptance criteria

Hand-built `Doc`s, with the labels the real parser gives:

- [ ] *Die Katze sieht der Hund.*, with *Katze* `sb`, *Hund* `oa` and `Case=Nom` on *der*/*Hund*:
  - *der* is a mismatch;
  - *Die*, *Katze* and *Hund* are Abstentions, and their reasons name *der*.
- [ ] *Die Katze sieht der Hund mit dem Ball.*: *dem* and *Ball* are unaffected (Kasus from *mit*).
- [ ] A phrase in a second clause of the same sentence is unaffected.
- [ ] A sentence without a mismatch is unchanged.
