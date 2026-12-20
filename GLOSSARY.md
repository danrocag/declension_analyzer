# Declension Analyzer

The analyzer takes German sentences and, for every declined word, explains why the word has its form and offers candidate forms for a fill-in exercise. Grammatical terms (Kasus, Flexionsklasse, Hauptmerkmalträger …) are used as defined in `docs/german-declension.md`; this glossary holds the analyzer's own terms.

## Words and forms

**Declined word**:
A word whose form depends on Kasus, Numerus and Genus: an Artikelwort, Pronomen, Adjektiv (including attributive participles and substantivizations) or Substantiv.
_Avoid_: inflected word (also covers verbs)

**Observed form**:
The form a declined word has in the sentence being analysed.
_Avoid_: actual form, given form

**Cell**:
One combination of Kasus, Numerus and Genus in a declined word's Paradigm, as `docs/german-declension.md` uses the word. A noun's Cells differ only in Kasus and Numerus, because its Genus is fixed. stark and schwach are not part of a Cell: an adjective has a form of each in every Cell.
_Avoid_: Zelle, slot

**Paradigm**:
The Cells a declined word can stand in, and its forms in each.
_Avoid_: table (an ending table belongs to a declension type, not to one word)

## Explaining a form

**Question**:
A point where German grammar chooses between alternatives for one word or phrase, such as "strong or weak ending?" or "Genitiv *-es* or *-s*?".

**Duden rule**:
A rule as the Duden states it, identified by its Randnummer (↑1518) or label (K2, G1).

**Rule**:
The analyzer's way of answering one Question. It cites the Duden rules it rests on; one Rule may cite several.
_Avoid_: "rule" alone when a Duden rule is meant

**Subrule**:
One step in a Rule's ordered list, tried from the top; the first that applies decides the Question. A Subrule usually corresponds to one Duden rule.
_Avoid_: case (clashes with Kasus), clause (clashes with Satz)

**Decision**:
The answer to one Question for one word or phrase: the alternatives, the chosen ones (several under a Schwankung) or Undetermined, the Subrule that decided with its Duden citation, and the Premises it rests on.

**Undetermined**:
The outcome of a Decision whose Premises conflict or are missing, so that the Question cannot be answered. Not the same as a Schwankung, where several answers are correct.
_Avoid_: unknown, ambiguous

**Premise**:
A fact a Decision rests on, together with where it comes from (the Lexicon, the parser, the observed form of a word, or another Decision) and which word it rests on.

**Derivation**:
The tree of Decisions that leads to a declined word's correct forms. Explanations are built from it.
_Avoid_: trace, proof

**Counterfactual Derivation**:
A Derivation re-run with one Decision or Premise forced to another value. Its form, if wrong, is a Distractor, and the forced value is its "would be right if…" explanation.

**Lexicon**:
The source of facts fixed per lexeme: a noun's Genus, plural and Flexionsklasse, whether an adjective is invariable, and similar.
_Avoid_: dictionary, word list

## Exercises

**Blank**:
A declined word removed from its sentence for the learner to fill in from the Candidate forms.
_Avoid_: gap, slot

**Suitability**:
Whether a declined word may become a Blank. It is judged by deriving the word again with its form hidden: its observed form and the parser's reading of its Kasus, Numerus and Genus are withheld, while what the learner's list of forms reveals (the lexeme, its Lexicon facts, an adjective's degree) stays available.
_Avoid_: quality, appropriateness

**Verdict**:
The status of a form in its context: *standard* (correct), *marked* (colloquial, regional, dated or not generally accepted; accepted with a note) or *wrong*.

**Candidate form**:
A form in the list the learner chooses from for a Blank: any form the Rules give for the word, in any Cell, with the word's own form hidden. Each is either correct or a Distractor.
_Avoid_: option, answer

**Distractor**:
A Candidate form whose Verdict is *wrong*. A *marked* form is never a Distractor.

**Exercise**:
The Blanks the analyzer chooses for one sentence. In each noun phrase, they are the largest set of suitable words that stays solvable with all of them hidden; on a tie, the noun stays visible. Each Blank is judged with the whole Exercise hidden.
_Avoid_: quiz, task

**Format version**:
The integer `format_version` at the top of the article JSON, naming the version of its default shape. It goes up with every change a consumer could notice, and a consumer rejects a version it does not know.
_Avoid_: schema version, version (alone: could mean the package's)

**Abstention**:
The analyzer declining to make a word a Blank because its Derivation cannot be trusted. The word may still be explained.
