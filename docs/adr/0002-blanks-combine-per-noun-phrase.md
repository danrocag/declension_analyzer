# Blanks are combined per noun phrase, and the analyzer chooses the exercise

A real exercise blanks several words of a sentence, and Blanks can take each other's clues away. In *Ich gebe ___ ___ ein Buch.* (*dem*, *Kind* hidden), both *dem Kind* and *den Kindern* are right, so the exercise is unfair. The analyzer therefore chooses each sentence's exercise itself, by a fixed policy. In each noun phrase it hides the largest set of words that is still solvable with all of them hidden. On a tie, it keeps the noun visible. The consumer gets finished exercises and does not combine Blanks.

The search runs **per noun phrase** (a noun with its Artikelwörter and adjectives, as `parse.phrase_words` gives them), not over the whole sentence. This works because a masked Derivation reads the facts that hiding can remove (Kasus, Numerus and observed form, from `PARSE_MORPH` and `OBSERVED_FORM`) only from the words of its own phrase. Kasus from a preposition or from the word's function in the clause does not depend on what is hidden. So Blanks in different phrases cannot take each other's clues, and the sentence's exercise is the union of each phrase's choice. A phrase has at most a handful of declined words, so trying every subset is cheap. On the *Mittelalter* article (221 sentences, 614 phrases with a Blank), it took 185 `check_blanks` calls and under 3 s.

## Considered options

- **The analyzer reports which combinations can be solved, and the consumer chooses.** This keeps teaching choices (which topics, how many Blanks) out of the analyzer, but every consumer would have to understand combinations. No consumer exists yet, and choosing by topic can still filter finished exercises.
- **The consumer checks its own combinations** through `check_blanks`. A consumer that reads only JSON cannot do this.
- **Search over subsets of the whole sentence.** This needs no assumption about where Rules read their evidence, but it grows exponentially, and nothing would be gained while Rules stay inside the phrase.
- **Other tie-breaks.** Ties are the norm once nouns can be Blanks. In about 95 % of the simulated phrases, hiding the noun leaves room for only one other Blank. Keeping the Artikelwort visible instead would give up the most common Blank (*der*, *dem*, *eine*). Rotating, or choosing by topic, would bring back the consumer-side choice.

## Consequences

- **A Rule that reads a Premise from a word outside the phrase it decides for breaks this design.** Examples: subject–verb agreement giving the Numerus, a relative pronoun agreeing with its antecedent, apposition. Such a Rule means changing how Blanks are combined: the search must then run over the groups such Rules connect. A test guards the assumption: hiding every other phrase leaves each phrase's masked Derivations unchanged.
- **Noun forms will rarely be Blanks.** Because the noun stays visible on a tie, a noun is a Blank only where its whole phrase stays solvable with it hidden (about 5 % of phrases on *Mittelalter*). The tie-break is one line of policy and can change without touching the Rules.
- A Blank's correct forms, Candidate forms and explanation come from the Derivation with the whole exercise hidden, not from judging the word alone.
