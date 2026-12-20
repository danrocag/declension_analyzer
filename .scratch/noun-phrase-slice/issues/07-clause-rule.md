# 07 Clause rule: a mismatch counts against its clause

Status: resolved
Blocked by: 06

Spec: [spec.md](../spec.md), section *Analysing a sentence*, step 2.

## What to build

- After step 1, collect the mismatches: words whose Derivation is determined but doesn't contain the observed form.
- For each mismatch, take `parse.clause_of` (the nearest VERB/AUX ancestor). Every word whose phrase's Kasus was decided by `kasus/funktion` under that same clause becomes an Abstention. Its reason names the mismatching word: "a word in its clause did not regenerate: der".
- Phrases whose Kasus comes from the preposition table, or that sit under another clause, are unaffected.

## Acceptance criteria

Hand-built `Doc`s, with the labels the real parser gives:

- [x] *Die Katze sieht der Hund.*, with *Katze* `sb`, *Hund* `oa` and `Case=Nom` on *der*/*Hund*:
  - *der* is a mismatch;
  - *Die*, *Katze* and *Hund* are Abstentions, and their reasons name *der*.
- [x] *Die Katze sieht der Hund mit dem Ball.*: *dem* and *Ball* are unaffected (Kasus from *mit*).
- [x] A phrase in a second clause of the same sentence is unaffected.
- [x] A sentence without a mismatch is unchanged.

## Comments

Implemented in `pipeline.clause_rule`, run at the end of step 1 (`derive_all`). Choices:

- **How the phrase's Kasus is found.** The step-1 Context is asked for `Kasus(head noun)`. The code does not look for `kasus/funktion` inside the word's own Derivation. Without the noun Rules, *Katze* and *Hund* become Undetermined before they ask for the Kasus, and a class-I noun may never ask for it, even with the noun Rules from issue 05.
- **The mismatching word itself** gets no clause reason: its own reason is the mismatch.
- **Every mismatch counts against its clause**, including one whose own Kasus came from a preposition.
- **Pronouns** have no head noun, so they are unaffected. They are Abstentions anyway.
- **The clause** is the `clause_of` of the mismatching word and of each phrase's head noun. Words outside any clause (`None`) form one clause together.
- In the test sentences, *Katze* and *Hund* also have the reason "no Rule" until issue 05. The tests check that the clause reason is among their reasons. For *Die*, which regenerates, it is the only one.
