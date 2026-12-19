# German declension: a reference distilled from the Duden grammar

This document explains how declension (*Deklination*) works in German. It is the groundwork for the declension analyzer, which takes a German sentence and, for every declined word, explains why the word has its form and offers candidate forms for an exercise. The emphasis is therefore on three things: the forms, the rules that choose between them, and the places where more than one form is correct.

## Contents

1. [About this document](#about-this-document)
2. [Foundations](#foundations): inflection, paradigms, grammatical features, syncretism
3. [Substantiv I: Genus and Numerus](#substantiv-i-genus-and-numerus): gender assignment, plural formation
4. [Substantiv II: Kasusflexion](#substantiv-ii-kasusflexion): noun case classes I–V, Genitiv and Dativ endings, weak masculines
5. [Artikelwörter und Pronomen I](#artikelwörter-und-pronomen-i-general-patterns-personal-reflexive-possessive-demonstrative): the shared inflection patterns, personal, reflexive, possessive and demonstrative words
6. [Artikelwörter und Pronomen II](#artikelwörter-und-pronomen-ii-definite-article-relative-interrogative-indefinites-indefinite-article): definite article, relatives, interrogatives, indefinites, indefinite article
7. [Adjektiv](#adjektiv): strong/weak inflection and the Wortgruppenflexion rules, comparison, numerals
8. [Putting it together: declining a noun phrase](#putting-it-together-declining-a-noun-phrase): one procedure, worked examples, candidate generation

Each word-class section ends with **Notes for the analyzer**, in four parts:

- (a) the information needed to determine a form;
- (b) syncretisms and ambiguities;
- (c) cells where several forms are correct;
- (d) wrong forms that make good distractors.

## About this document

**Source.** *Duden – Die Grammatik* (Duden Band 4), 8th edition, Mannheim 2009. Most of the content comes from the chapter "Das Wort → Die flektierbaren Wortarten" (authored by Peter Gallmann), without its part on the verb, which is conjugated rather than declined. Two other passages fill gaps that this chapter explicitly hands off:

- the opening of "Das Wort" (*Was ist ein Wort?*, ↑197–207) for the basic concepts in [Foundations](#foundations);
- §2 of the chapter "Kongruenz" (*Die Verteilung der grammatischen Merkmale in der Nominalphrase*, ↑1514–1539). It holds the rules for choosing strong vs weak adjective endings and their doubt cases, and the rules for dropping noun case endings and for the Genitiv. They are written up within the Adjektiv and Substantiv II sections and marked as coming from that chapter.
- Three passages that the pronoun chapters hand off, written up in Artikelwörter und Pronomen II:
  - preposition–article fusion (*zum, im, ans*; ↑924–929);
  - adjectives after *jemand/niemand* (↑1586);
  - gender, number and case of relative pronouns (↑1588–1600, ↑1653–1658).

Each section is a distillation, not a translation: material with no bearing on word forms (semantics, stylistics, history) is compressed or left out. Anything not taken from the Duden is marked *(not from Duden)*.

**Conventions.**

| Convention | Meaning |
|---|---|
| `(↑488)` | Duden *Randnummer* (margin paragraph number) supporting the statement. Use it to look up the original. |
| `kalt**er**` | Bold marks the inflectional ending. |
| `–` | Zero ending (in tables that list endings only). |
| `*vielleichte` | Asterisk: ungrammatical form (Duden convention). |
| Case order | Nominativ, Akkusativ, Dativ, Genitiv. This is the Duden's order: it puts cells that share a form next to each other (↑199). |

German grammatical terms are kept as the Duden uses them, because the code will use them too:

| German term | English |
|---|---|
| Flexion / Deklination / Konjugation / Komparation | inflection / declension (nouns, Artikelwörter, pronouns, adjectives) / conjugation (verbs) / comparison (adjectives) |
| Kasus: Nominativ, Akkusativ, Dativ, Genitiv | case: nominative, accusative, dative, genitive |
| Numerus: Singular, Plural | number |
| Genus: Maskulinum, Femininum, Neutrum | grammatical gender |
| Substantiv (Nomen) | noun |
| Artikelwort | determiner (article-like word in front of a noun: *der, ein, dieser, mein, kein …*) |
| Pronomen | pronoun (the same words, or related forms, used without a noun) |
| Adjektiv | adjective (including adjectivally used participles) |
| starke / schwache / gemischte Flexion | strong / weak / mixed inflection |
| Nennform | citation form (dictionary headword) |
| Paradigma | full set of a word's forms |
| Synkretismus | one form serving several feature combinations |
| Substantivierung | nominalization (*der Neue, das Gute*) |
| Wortgruppenflexion | inflection of the noun phrase as a group: Artikelwort, adjective and noun share out the marking of features |

## Foundations

### Inflection vs word formation

*Flexion* builds the individual forms (*Flexionsformen*) of one lexeme: *der Tag → des Tages, die Tage*. *Wortbildung* builds new lexemes: *finden → der Fund, findig, erfinden*. The inflection of nouns, Artikelwörter/pronouns and adjectives is called *Deklination*; that of verbs, *Konjugation*; building comparative and superlative forms, *Komparation* (↑203).

Nominalized adjectives and infinitives (*der neue Mitarbeiter → der Neue*, *suchen → das Suchen*) are a grey zone between inflection and word formation ("syntactic conversion"). For declension purposes, the Duden treats nominalized adjectives as adjective forms (↑201, ↑207).

### Lexeme, word form, paradigm

A **Wortform** (syntactic word) is a word exactly as it appears in the sentence, with its form and all its grammatical features. In *Auf den Tür**men** wehten bunte Fahnen*, *Türmen* shows Umlaut plus the ending *-en* and carries the features Dativ Plural. A **Lexem** (lexical word) is the dictionary word behind a set of word forms. Its forms are its *Flexionsformen*, and together they make up its **Paradigma** (↑197–198).

Each lexeme has a **Nennform** (citation form): the Nominativ Singular for nouns; for adjectives, the ending-less form used predicatively and adverbially (*hoch*). For adjectives that can only be used attributively, the citation form is usually the weak form in *-e* (*vorder-e*) (↑198).

A dictionary entry such as *Turm, der; -es, Türme* gives just enough to derive the whole noun paradigm: gender (from the article), the Genitiv Singular ending and the Nominativ Plural (↑198). A noun normally has eight forms:

| | Singular | Plural |
|---|---|---|
| Nominativ | (der) Turm | (die) Türm**e** |
| Akkusativ | (den) Turm | (die) Türm**e** |
| Dativ | (dem) Turm | (den) Türm**en** |
| Genitiv | (des) Turm**es** | (der) Türm**e** |

### The grammatical features

The morphosyntactic features that word forms can carry are listed in ↑199. These are the ones relevant to declension:

| Feature class | Values |
|---|---|
| Person | 1., 2., 3. Person (personal pronouns only) |
| Numerus | Singular, Plural |
| Genus | Maskulinum, Femininum, Neutrum |
| Kasus | Nominativ, Akkusativ, Dativ, Genitiv |
| Komparation | Positiv, Komparativ, Superlativ |

The Duden classifies lexemes into five lexical word classes by how they inflect (↑200):

| Word class | Inflects for | Fixed in the lexicon |
|---|---|---|
| Substantiv | Numerus, Kasus | Genus |
| Artikelwort / Pronomen | Numerus, Genus, Kasus; Person (partly) | — |
| Adjektiv | Numerus, Genus, Kasus; strong/weak; Komparation (where semantically possible) | — |
| Verb | Person, Numerus, Tempus, Modus (conjugation, not covered here) | — |
| Nichtflektierbare | nothing | — |

The key asymmetry: **a noun has one fixed gender; Artikelwörter, pronouns and adjectives have no gender of their own** and take on the gender of the noun they go with. In the plural no word class distinguishes gender (↑488).

### Means of inflection

German combines several means to build inflected forms (↑204):

1. **Suffix** (ending) added to the stem: *der Tag → des Tag**es***; *breit → ein breit**er** Graben*.
2. **Umlaut** of the stem vowel: *der Nagel → die Nägel*, *die Tochter → die Töchter*. (Ablaut, the other stem vowel change, belongs to verbs.)
3. **Consonant changes**: *hoch → höh-er*, *nah → (am) näch-sten*, *der Atlas → die Atlant-en* (↑287, ↑345).
4. **Suppletion** (an entirely different stem): *gut → bess-er*.
5. **Combinations**. Each suffix may express its own feature: *breit + -er (Komparativ) + -e (schwach) → (die) breit**ere** (Straße)*, and the features can overlap: *Kind + -er (Plural) + -n (Dativ Plural) → den Kind**ern***. Or several means together express one feature: Umlaut + suffix in *der Storch → die Störch**e***, *lang → läng**er***.

### Syncretism and underspecification

Many paradigms use **one form for several feature combinations** (↑205):

- *(der) Balken → (die) Balken*, *(das) Muster → (die) Muster*: the noun does not mark the plural; the article does.
- *Da liegt etwas* (Nominativ) / *Ich sehe etwas* (Akkusativ).
- *der Prinz* (Nominativ) vs *den / dem / des Prinz**en*** (Akkusativ, Dativ, Genitiv).

The last case can also be described as **underspecification**: *Prinzen* simply means "not Nominativ".

One generalization runs through the whole system: **Nominativ and Akkusativ always share a form in the Neutrum, the Femininum and the Plural.** They differ only in the 1st and 2nd person of the personal pronoun and in (part of) the Maskulinum Singular (↑199). Synkretismus is the reason a word's form alone often cannot tell which case it is in (see each section's "Notes for the analyzer").

### Lexical vs syntactic word class

Word class is assigned first to the **lexeme** (five lexical classes, see above), then by **syntactic use** (↑200–202). The two usually match, but there are systematic mismatches that matter for declension:

- **Participles used attributively** (*der bell**ende** Hund*, *das versunk**ene** Schiff*) are verb forms that inflect exactly like adjectives (↑201, ↑457).
- **Nominalized adjectives and participles** (*der Neue*, *etwas Neues*, *die Angestellten*) form noun phrases syntactically, but they keep adjective inflection, including the strong/weak alternation. The Duden treats their inflection under Adjektiv (↑201–202).
- **Artikelwörter/pronouns** fall into nine syntactic subclasses (definite article, relative pronoun, demonstrative, and so on). The same form can belong to different subclasses depending on context: *das* is a demonstrative in ***Das** ist das einzige Buch*, a definite article in *das einzige Buch* and a relative pronoun in *…, **das** mir genützt hat*; *was* is interrogative, relative or indefinite (↑202).

A practical test for adjectives: whatever can stand between a definite article and a noun is an adjective (*die sichere Rückkehr*, but **die vielleichte Rückkehr*) (↑201, ↑457).

### Where the case comes from (outside this document's scope)

This document covers *how* each case, number and gender is expressed. *Which* case a noun phrase takes is decided by the sentence: verb valency, prepositions, apposition and so on. The Duden covers that in "Der Satz", which is outside this document. ↑199 gives the basic pattern for verbs:

- With one nominal Satzglied (clause constituent), it is in the Nominativ: *Der Hund bellt.*
- With two, the more active semantic role is in the Nominativ and the other in the Akkusativ: *Der Hund sucht den Knochen.*
- With three, the most active role is in the Nominativ, the least active in the Akkusativ and the third in the Dativ: *Der Hund bringt dem Herrchen den Ball.*
- Genitiv objects are special cases: *Der Hund bemächtigte sich des Knochens.*

For the "why" part of the analyzer, case assignment needs its own reference. The relevant Duden passages are "Die Satzbaupläne" (↑1444ff., with the case assignment rules at ↑1449–1452), "Die Kongruenz im Kasus" (↑1540ff.: predicative Nominativ and Akkusativ, apposition) and the chapter on prepositions (↑895ff.).

## Substantiv I: Genus and Numerus

This section covers the two inherent categories of the Substantiv: its **Genus** (which drives the form of every Artikelwort, Adjektiv and Pronomen that agrees with it) and its **Numerus** (which nouns have a plural, and how the plural is formed). Case inflection of the noun (Genitiv -(e)s, Dativ -e, weak masculines, Dativ-Plural-n) is in *Substantiv II*; it is mentioned here only where it interacts with plural formation.

### Overview: the three categories of the Substantiv

Every Substantiv (↑219):

1. has a **fixed Genus**: Maskulinum, Femininum or Neutrum (*der Löffel, die Gabel, das Messer*);
2. is marked for **Numerus**: Singular or Plural (*der Baum → die Bäume, die Pflanze → die Pflanzen, das Blatt → die Blätter*);
3. is marked for **Kasus**: Nominativ, Akkusativ, Dativ, Genitiv (*der Baum, den Baum, dem Baum(e), des Baum(e)s*; see Substantiv II).

The Genus is not normally visible on the noun itself (but see the suffix rules, ↑252–253). It shows on the words that agree with it (↑232):

| Genus | Artikelwort / Adjektiv | Wiederaufnehmendes Pronomen |
|---|---|---|
| Maskulinum | der Löffel, dieser Löffel, ein silberner Löffel | Er liegt neben dem Teller. |
| Femininum | die Gabel, diese Gabel, eine silberne Gabel | Sie liegt neben dem Teller. |
| Neutrum | das Messer, dieses Messer, ein silbernes Messer | Es liegt neben dem Teller. |

**In the Plural, Artikelwörter and Adjektive have no gender-specific forms** (↑233; ↑353, 488): *die/diese/silberne Löffel, Gabeln, Messer*; all are resumed by *sie*. Consequences:

- In a plural noun phrase the Genus of the noun has no influence on the form of determiners and adjectives.
- **Pluraliatantum** (nouns used only in the plural) have **no determinable Genus**: *die Leute, die Trümmer, die Gliedmaßen* (↑233).

The Genus is **fixed per lexeme**: it is neither freely chosen nor determined by the syntactic context. It follows meaning only in part (person nouns, ↑235–250). Even where a noun has two genders, the choice usually reflects a regional or technical variety (↑233):

- regional: *der Dispens* (österreichisch: *die Dispens*)
- technical: *der Raster* (fachsprachlich: *das Raster*)

The full list of standard nouns with variable gender is the table in ↑345 (see Substantiv II).

### Semantic noun classes relevant to Genus and Numerus

§1.2 of the Duden classifies nouns by meaning. Only these points affect form:

- **Countability** ("zählbar" vs. "nicht zählbar") decides whether a noun has a plural at all. It cuts across the Konkreta/Abstrakta distinction: *der Stuhl → zwei Stühle* (Konkretum, zählbar), *das Obst → \*zwei Obste* (Konkretum, nicht zählbar), *die Meinung → zwei Meinungen* (Abstraktum, zählbar), *Ruhe → \*zwei Ruhen* (Abstraktum, nicht zählbar) (↑221). Details below under Numerus (↑258–275).
- **Eigennamen vs. Appellative.** Eigennamen name an individual and therefore normally have no plural. Phrasal Eigennamen contain at least the definite article (*die Schweiz, die Vereinigten Arabischen Emirate*). Articleless names can take a "secondary" article when modified: *Frankreich → das schöne Frankreich* (↑224, 225).
- **Product names and Volksbezeichnungen are Appellative**, so they pluralize like ordinary nouns: *drei Peugeots und zwei Käfer, drei Bibeln, drei Havannas*; *die Deutschen, die Russen, Italienern* (↑226, 227, 230). The same word can be an Eigenname (*Peugeot verhandelt …*, firm) or an Appellativ (*drei Peugeots*, cars) (↑230).
- **Belebtheit** is linked to natural sex and thus, in part, to Genus (↑222, 235–250).

### Genus

#### Three kinds of gender assignment rules

There is **no complete rule system** that predicts the Genus of every noun (*Löffel, Gabel, Messer* cannot be predicted). For parts of the vocabulary there are rules or rules of thumb in three areas (↑234):

1. **semantic factors**: meaning, especially natural sex (↑235–251);
2. **morphological factors**: the last component (compound head, prefix base, suffix) (↑252–253);
3. **phonological factors**: sound shape (↑254).

Where the factors conflict, the Duden states the priority case by case. The most important one is that **diminutive suffixes (-chen, -lein, regional -le) override natural sex** (↑236).

#### Semantic factors: person nouns

The Duden separates the **grammatical gender** (Genus), the **real natural sex** and the **communicatively relevant sex**. For *Ich tröstete das Kind* the Genus is Neutrum and the intended sex is indifferent (generic) (↑236). Three classes of person nouns (↑236):

- **Klasse A**: Genus independent of the sex of the referent; refers to persons of either sex.
  *die Person, die Fachkraft, die Nachtwache; der Mensch, der Star; das Mitglied, das Individuum, das Kind;* (no Genus:) *die Leute*.
- **Klasse B**: always sex-specific. **Semantically male → Maskulinum, semantically female → Femininum**: *der Mann, der Junge, der Herr; die Frau, die Dame; der Fachmann, die Fachfrau*.
  - **Systematic exception**: diminutives in **-chen, -lein** (standard) and regional **-le** are **Neutrum**. The morphological rule is stronger than the semantic one: *das Mädchen, das Büblein, das Jüngelchen, das Herrchen, das Frauchen, das Mädle*, (veraltend) *das Fräulein*. This also holds for personal names: *das kluge Lottchen, das niedliche Karlchen, das eifrige Peterle*.
  - Derivations in **-el, -l** follow the **semantic** rule: *die fleißige Gretel, die schöne Liesel, der dumme Hansel, der kleine Anderl*.
  - Isolated cases: *das Weib* (as a neutral term obsolete, today pejorative), *der Vamp*.
- **Klasse C**: a masculine noun with a **feminine derivation, usually in -in** (Movierung, ↑1113): *Abiturient → Abiturientin, Agent → Agentin, Bürger → Bürgerin, Chef → Chefin, Erbe → Erbin, Freund → Freundin, Kollege → Kollegin, Teilnehmer → Teilnehmerin*.
  - The feminine refers only to women. The masculine either refers specifically to men (*Ärzte … Ärztinnen*) or is used **generically** for both sexes, especially in the plural (*Alle Schüler sind herzlich eingeladen*).
  - Because the generic use is criticized, **Paarformen** are common (*Schülerinnen und Schüler*). In writing they are often shortened, and not all variants are provided for by the official orthography: *Studenten und Studentinnen, Studenten/Studentinnen, Studenten/-innen, Student/-innen, Student/innen, StudentInnen* (↑236).

**Klasse C nouns predicated of an institution or thing** sometimes take the Genus of that noun and sometimes the masculine. Both occur (↑237; ↑1583):
- Femininum → Femininum: *Die Stiftung … als größte Eigentümerin …*
- Femininum → Maskulinum: *Die Erzdiözese Wien hat als Eigentümer …*
- Maskulinum → Maskulinum: *Der Kreis hat als Eigentümer …*
- likewise *die Regierung als einzige Vertreterin / als Vertreter*.

**Other word classes used for persons** (↑238):
- **Substantivierte Adjektive und Partizipien** distinguish Maskulinum and Femininum in the Singular. In the Plural there is a **single form** that can also be used generically: *ein Neuer, eine Neue → viele Neue; der Studierende, die Studierende → die Studierenden*. A child can be referred to with a neuter: *Das Kleine spielte in der Küche.* (For the inflection of these forms see the Adjektiv section, ↑472–475, 488.)
- **Adjectivally inflected Pronomen** behave the same way: *mancher* (mask., male or generic), *manche* (fem.), *manche* (Plural) (↑353).
- ***wer, jemand, jedermann, niemand, man*** have fixed **Maskulinum** when referring to persons, whatever the sex: *Wer hat seine große Liebe … kennengelernt?* In anaphora the natural sex sometimes wins: *niemand, die das nicht will* (↑1590).

**-mann compounds and Ersatzplural -leute** (↑236):
- Older compounds replace the plural with **-leute**, often alongside a regular **-männer**: *der Bergmann → die Bergleute (oder: die Bergmänner); der Fuhrmann → die Fuhrleute (oder: die Fuhrmänner)*. Only *-leute* is given for *der Hauptmann → die Hauptleute; der Landmann → die Landleute; der Landsmann → die Landsleute; der Zimmermann → die Zimmerleute*.
- Newer compounds form the plural regularly: *Biedermänner, Milchmänner, Schutzmänner, Vordermänner, Dienstmänner* (for the historical sense 'Hörige', still mostly *die Dienstleute*).
- Where *-frau* forms exist, *-leute* is the sex-neutral plural (Klasse A): *der Fachmann → die Fachmänner; die Fachfrau → die Fachfrauen; die Fachleute* (= men and women). Likewise *Geschäftsmänner / Geschäftsfrauen / Geschäftsleute*. So *Fachmänner* and *Fachleute* are both correct but mean different things.

#### Semantic factors: animal nouns

For traditional farm animals there is a full system (↑239):

| generisch → Neutrum | männlich → Maskulinum | weiblich → Femininum | Jungtier → Neutrum |
|---|---|---|---|
| das Pferd | der Hengst | die Stute | das Fohlen, das Füllen |
| das Rind | der Stier, der Bulle | die Kuh | das Kalb |
| das Schwein | der Eber | die Sau | das Ferkel |
| das Huhn | der Hahn | die Henne | das Küken |

For other animals the generic term has **no fixed gender**. Sex-specific terms follow sex, and the young animal is mostly Neutrum (↑239):

| generisch | männlich → Mask. | weiblich → Fem. | Jungtier → (meist) Neutrum |
|---|---|---|---|
| die Katze | der Kater | die Katze, verdeutlichend: die Kätzin | das Kätzchen, das Junge |
| der Hund | der Rüde | die Hündin | der Welpe (mask.!) |
| das Reh | der Rehbock | die Rehgeiß | das Kitz |
| die Gans | der Gänserich, der Ganter | die Gans | das Gänseküken, das Gössel (nordd.) |
| die Maus | der Mäuserich (vor allem in Tiererzählungen) | die Maus | das Mäusejunge |
| der Tiger | das Tigermännchen | die Tigerin, das Tigerweibchen | das Tigerjunge |
| der Elefant | der Elefantenbulle | die Elefantenkuh | das Elefantenkalb, das Elefantenjunge |

Where there are no sex-specific forms (e.g. hermaphrodites: *der Wurm, die Schnecke*) the semantic rules do not apply. Tendency only: generic names of **larger species tend to be masculine, smaller ones feminine** (↑239). Note that compounds with *-männchen/-weibchen/-junge* are Neutrum by the head rule (*das Tigermännchen*).

#### Semantic factors: names and words for things

The rules for things are mostly field-specific and many concern Eigennamen (↑240):

1. **Concept hierarchies** (↑241):
   - **Superordinate terms** tend to be **Neutrum**: *das Obst, das Gemüse, das Getränk, das Auto, das Motorrad*.
   - **Basic-level terms**: gender depends on the field.
     - Fruit is mostly **feminine**: *die Birne, die Kirsche, die Mango* (despite *-o*), *die Banane, die Kiwi, die Ananas*; but *der Apfel, der Pfirsich*.
     - Alcoholic drinks are **masculine** (*der Wein, der Schnaps, der Whisky, der Kognak, der Aquavit, der Absinth*), except ***das Bier***. Non-alcoholic drinks are masculine too (*der Saft, der Trunk, der Most, der Nektar*), with special cases *die Milch, die Limonade, das Wasser*.
   - **Subordinate terms** take the gender of the dominant basic term: wine varieties are masculine (*der Cabernet Sauvignon, der Dornfelder, der Portugieser*), beer brands neuter (*das Corona, das Köstritzer*).
   - Carbonated drinks are feminine in the north (after *Limonade*) and neuter in the south (after *Wasser*): ***die/das Cola, die/das Soda***.
2. **Zitatsubstantivierungen are Neutrum** (↑242): *das ieh in empfiehlt; das zweimalige »die«; ohne langes Wenn und Aber*. Letters: *das A und (das) O; ein X für ein U*; also as compound head: *das Doppel-s, das Zungenspitzen-r*. Work titles are also neuter (*das oft gespielte »Tour de France«*), but apposition after a generic noun is often preferred (*das Lied »…«*).
3. **Kurzwörter take the gender of the full form** (↑243): *die CDU, die SPD, das BGB, der Lkw/LKW* (*der Lastkraftwagen*); *der Akku, der Trafo, der Bus, die Lok, die Kripo, das Auto*. Exceptions: *das Kino* (though *der Kinematograph*), *das Foto* (though *die Fotografie*; schweiz. also *die Foto*), *die Taxe / das Taxi* (though *der Taxameter*).
4. **Country and place names** (↑244):
   - **Without an article → Neutrum**, also when an attributive adjective adds a secondary article: *das heutige Frankreich, das sonnige Spanien, das moderne Hamburg*.
   - With the article as a rule: **mostly Femininum** (*die Schweiz, die Lausitz, die Pfalz, die Antarktis*), **all in -ei** (*die Türkei, die Slowakei, die Mandschurei*). Some are Maskulinum (*der Sudan, der Balkan, der Peloponnes*; bildungssprachlich also *die Peloponnes*) or Neutrum (*das Elsass, das Tessin*).
   - Variation in article use and gender: ***der Irak*** (mask., with article) / ***Irak*** (neutr., without article: *Irak, das …*; *das heutige Irak*); ***Kosovo / das Kosovo*** (neutr.) / ***der Kosovo*** (mask.) (also for *Kosova*).
5. **Mountains** are usually **Maskulinum** (*der Brocken, der Großglockner, der Säntis, der Montblanc, der Vesuv, der Kilimandscharo*). Compounds follow their head (*das Matterhorn, die Zugspitze, die Schrattenfluh*). Regional variation: *der Rigi* (schweiz. regional also *die Rigi*). **Mountain ranges** are masculine (*der Harz, der Taunus, der Hunsrück, der Jura, der Himalaja*), feminine (*die Rhön, die Eifel, die Sierra Nevada*) or plural without gender (*die Alpen, die Karpaten, die Pyrenäen, die Dolomiten*) (↑245).
6. **Rivers** (↑246): in the German-speaking area **mostly Femininum** (*die Elbe, die Weser, die Spree, die Oder, die Iller, die Donau*), a few Maskulinum (*der Rhein, der Main, der Neckar, der Inn, der Lech, der Eisack*). Outside it, **mostly Maskulinum** (*der Nil, der Amazonas, der Euphrat, der Tigris, der Mississippi*), **except those ending in -e or -a**, which are feminine (*die Themse, die Rhone, die Seine, die Moskwa*).
7. **Ship names** (↑247) are **Femininum** if based on an articleless name: *die »Bremen«, die »Europa«, die »Bismarck«, die »Kaiser Wilhelm der Große«*. If based on a noun that normally takes an article, its gender is usually kept, but feminine is also possible: *der/die »Pfeil«, das/die »Windspiel«, der/die »Kormoran«*.
8. **Aircraft** (↑248): individual names and model series are **Femininum** (*die »Dresden«, die Boeing 777-200*). With transparent compounds or derivations the head or suffix sometimes wins: *die / der Airbus A340; die / ein HFB-320 Hansajet*.
9. **Vehicle types** (↑249): cars are **Maskulinum** (*der BMW, der Porsche, der Fiat*), motorcycles **Femininum** (*die BMW, die Kawasaki, die Harley-Davidson*). If a generic noun such as *Cabrio, Coupé, Limousine* comes last, it usually determines the gender: *das … Buick-Elektra-Cabrio, die … Audi-A8-Alu-Limousine* (but also *der 280er Mercedes Coupé*).
10. **Hotels, inns, cafés, cinemas** named after persons or with fantasy names are mostly **Neutrum** (after *Hotel, Café, Kino*): *das Continental, das Hilton, ins Kranzler*. Otherwise the generic noun's gender: *die Schauburg* (*die Burg*), *die Filmbühne* (↑250).
11. **Articleless firm names** vary between **Neutrum and Femininum; both are standard**. The gender shows only in resuming words: *Nestlé hat seinen / ihren Umsatz …; Apple hat seine / ihre …; HP hat seinen / ihren …* The feminine comes from an implied *Firma/Gesellschaft/Gruppe*, hence also *die Südzucker* beside *die Südzucker AG* (↑251).

#### Morphological factors: the last component decides

**The last component of a word determines its grammatical features, including Genus** (↑252):

- **Compounds**: the second member (head, Grundwort) decides. *das Haus + die Tür → die Haustür; [12 Meilen] + die Zone → die 12-Meilen-Zone*. The same applies to names that are transparent compounds (*das Matterhorn*, ↑245) and to model names ending in a generic noun (↑249).
- **Prefix derivations** keep the gender of the base: *un- + das Glück → das Unglück; miss- + der Ton → der Misston*.
  - Rare exception: *die Scheu*, but ***der Abscheu*** (beside *die Abscheu*).
  - **Collectives with Ge- are Neutrum**: *das Gerippe* (but *die Rippe*), *das Geflügel* (but *der Flügel*).
- **Suffix derivations**: the suffix decides: *schön + -heit → die Schönheit; Maus + -chen → das Mäuschen; meld(en) + -ung → die Meldung*.

Some **word endings behave like suffixes**, especially in loanwords, even though they are no longer, or only partly, analysable (*-ich → der Bottich; -ion → die Million*) (↑252).

**Suffix / ending → Genus table** (↑252–253). The Duden gives examples for **Sachbezeichnungen only**. For person nouns the semantic rules (↑235–238) take precedence.

| Ending | Genus | Examples | Exceptions / notes (Duden) |
|---|---|---|---|
| -ant | der | der Konsonant, der Foliant | |
| -asmus | der | der Orgasmus, der Sarkasmus | |
| -ich | der | der Bottich, der Fittich, der Kranich, der Teppich, der Estrich | |
| -ig | der | der Käfig, der Honig, der Essig | **das Reisig** |
| -ismus | der | der Organismus, der Nationalismus, der Realismus, der Fanatismus, der Egoismus | |
| -ling | der | der Schmetterling, der Engerling, der Setzling | **die Reling** |
| -or | der | der Motor, der Monitor, der Katalysator | |
| -a | die | die Kamera, die Aula, die Pizza | see **-ma** (das) |
| -ade | die | die Ballade, die Fassade, die Maskerade, die Olympiade, die Marmelade, die Limonade, die Schokolade | |
| -age | die | die Garage, die Etage, die Courage, die Bagage, die Kartonage, die Blamage | |
| -aille | die | die Journaille, die Kanaille | |
| -aise, -äse | die | die Mayonnaise (Majonäse), die Polonaise (Polonäse), die Marseillaise | |
| -ance | die | die Mesalliance, die Renaissance, die Contenance | |
| -äne | die | die Quarantäne, die Fontäne, die Moräne | |
| -anz | die | die Arroganz, die Bilanz, die Brisanz, die Distanz, die Eleganz | |
| -ei | die | die Datei, die Wahrsagerei, die Metzgerei, die Schweinerei | |
| -elle | die | die Bagatelle, die Frikadelle, die Zitadelle, die Morelle, die Forelle | |
| -enz | die | die Frequenz, die Existenz, die Konsequenz, die Audienz, die Tendenz | |
| -ette | die | die Dublette, die Facette, die Pinzette, die Rosette, die Toilette, die Tablette | |
| -heit | die | die Blindheit, die Faulheit, die Sicherheit, die Menschheit, die Einheit | |
| -ie [iː] (stressed) | die | die Geografie, die Kalorie, die Fantasie | **das Genie, der Sellerie** |
| -ie [iə] (unstressed) | die | die Materie, die Folie, die Kastanie, die Pinie | |
| -igkeit | die | die Festigkeit, die Gefühllosigkeit, die Ernsthaftigkeit | |
| -ik | die | die Mathematik, die Musik, die Lyrik, die Politik, die Ethik | |
| -ille | die | die Pupille, die Kamille, die Quadrille | |
| -ine | die | die Margarine, die Latrine, die Maschine, die Vitrine, die Kabine | |
| -ion | die | die Explosion, die Reduktion, die Flexion, die Qualifikation, die Addition | |
| -is | die | die Basis, die Praxis | |
| -isse | die | die Kulisse, die Prämisse, die Narzisse, die Hornisse, die Abszisse | |
| -itis | die | die Bronchitis, die Rachitis, die Arthritis | |
| -ive | die | die Initiative, die Perspektive, die Alternative, die Direktive | |
| -keit | die | die Sichtbarkeit, die Sauberkeit, die Eitelkeit, die Höflichkeit | |
| -ness | die | die Fitness, die Cleverness, die Coolness | |
| -ose | die | die Tuberkulose, die Osmose | |
| -schaft | die | die Freundschaft, die Eigenschaft, die Gesellschaft, die Kundschaft | |
| -tät | die | die Fakultät, die Universität, die Spezialität, die Qualität, die Realität | |
| -ung | die | die Nahrung, die Bildung, die Zeitung, die Lösung, die Bereitstellung | |
| -ur | die | die Figur, die Natur, die Rasur, die Mixtur, die Tortur, die Zensur | |
| -üre | die | die Allüre, die Broschüre, die Bordüre | |
| -är | das | das Nessessär (Necessaire), das Salär, das Militär | |
| -chen | das | das Bäumchen, das Städtchen, das Radieschen, das Mädchen | also for persons (↑236) |
| -ett | das | das Bankett, das Amulett, das Parkett, das Tablett | |
| -in [iːn] (stressed) | das | das Benzin, das Insulin, das Nikotin | not the Movierung suffix -in (fem., ↑236) |
| -ing | das | das Training, das Meeting, das Jogging, das Hearing, das Shopping, das Doping | **der Pudding, das/der Looping**; see -ling |
| -lein | das | das Büchlein, das Ringlein, das Schlüsselein | also for persons (↑236) |
| -ma | das | das Klima, das Dogma, das Plasma, das Komma, das Thema, das Asthma | **die Firma** |
| -ment | das | das Argument, das Dokument, das Pigment, das Experiment; das Appartement, das Engagement, das Abonnement | |
| -um | das | das Album, das Datum, das Faktum, das Maximum, das Aquarium, das Gremium, das Stadium | see -tum |
| -nis | die *or* das | die Betrübnis, die Erlaubnis, die Bedrängnis, die Wildnis, die Finsternis / das Geheimnis, das Erlebnis, das Ereignis, das Bekenntnis, das Bündnis | each word fixed to one gender (↑253) |
| -sal | (seltener) die / (meist) das | die Trübsal, die Labsal, die Drangsal / das Schicksal, das Rinnsal, das Scheusal | each word fixed (↑253) |
| -tum | (seltener) der / (meist) das | der Reichtum, der Irrtum / das Eigentum, das Wachstum, das Herzogtum, das Heldentum | each word fixed (↑253) |
| Ge- (collective prefix) | das | das Gerippe, das Geflügel, das Gebirge | (↑252) |

Implementation hints derived from the Duden's cross-references ("siehe aber auch"): match the **longest ending** first (*-tum* before *-um*, *-ling* before *-ing*, *-ma* before *-a*, *-igkeit* before *-keit*, *-isse/-itis* before *-is*). Distinguish stressed *-in* [iːn] (das) from the feminine Movierung suffix *-in*, and stressed *-ie* [iː] from unstressed *-ie* [iə] (both feminine, but different plural behaviour, see Z3 below). Treat *-nis, -sal, -tum* as lexically fixed.

#### Phonological factors

These are only tendencies, and semantic rules can be stronger (↑254). **Monosyllables with a consonant cluster at the start or end tend to be Maskulinum**: *der Knopf, der Knauf, der Strumpf, der Strand, der Pfropf, der Spund*; but *die Schrift, das Knie, das Obst, die Kunst, die Wurst*.

#### Gender of loanwords; variation and change of gender

- **Loans from languages with (almost) no gender** vary until one gender wins. Semantic, morphological and phonological factors all play a part (↑255). *Dschungel*: dictionaries still list all three genders, older texts have *das Dschungel* and *die Dschungel* (*in der Dschungel* occasionally still found), but **der Dschungel** is now established (after *der Wald, der Urwald*).
- **Loans from languages with gender** keep their gender only in part (↑256):
  - kept: *il salto → der Salto; le carton → der Karton*;
  - changed by German rules: *il conto → das Konto; le masque → die Maske; le bagage → die Bagage* (final *-e*, spoken as schwa in German); *il milione → die Million* (after the abstracts in *-ion*).
  - Uncertainty in names whose parts exist in German with another gender: ***der/die Place de la Concorde; der/die Banco di Credito***.
  - Technical and educated loans from the classical languages usually keep their gender (*das Thema, der Horror*). Older loans may have changed (*murus → die Mauer; fenestra → das Fenster*). Moving into general language can change gender: ***das Virus*** (biology, medicine) → ***der/das Virus*** (general language and computing).
- **Historical change** (↑257): *daz sper → der Speer*.
  - Middle High German masculine thing-nouns in *-e* often became feminine (*der bluome → die Blume; der vane → die Fahne*).
  - Others transferred the Akkusativ/Dativ form to the Nominativ: *der dūme → der Daumen*. For some the process is still unfinished: ***der Haufe / der Haufen*** (both current; case forms ↑337, Substantiv II).
  - Older genders survive regionally: standard *der Bast* (ostmitteld. *das Bast*), standard *die Butter* (schwäb. *der Butter*), standard *der Bach* (mundartlich, esp. norddeutsch *die Bach*).
  - Long-standing variation, both forms current: ***das/die Versäumnis, der/die Wulst, das/der Zepter***.
- For the gender of *Ostern, Pfingsten, Weihnachten* see Pluraliatantum below (↑277). **The complete list of nouns with variable gender, including homonyms distinguished by gender (e.g. *der Band* 'Buch' / *das Band* 'Streifen' / *die Band* 'Musikgruppe'), is the ↑345 table in Substantiv II.**

### Numerus: which nouns have a plural

#### Countability

**Only nouns with the feature "zählbar" can be put in the Plural** (↑258). Two tests:
(a) the noun can take the indefinite article: *ein Stein* vs. *\*ein Sand*;
(b) the noun can combine directly with a cardinal number: *zwei Steine* vs. *\*zwei Sande*.

Uncountable nouns are quantified through a countable measure, quantity, container, shape or collective noun: *zwei Kilogramm Sand, drei Haufen Sand, hundert Sack Sand* (↑258).

Many nouns have both uses: *ein Holz, zwei Hölzer* vs. *ein Stück Holz, zwei Stück Holz* (↑258). Countable nouns often imply natural boundedness: shape for Konkreta (*ein Apfel, zwei Äpfel*), temporal limits for Abstrakta (*ein Sprung, zwei Sprünge*). Some concrete nouns lack it and need an auxiliary noun: *\*zwei Obste → zwei Stück Obst* (↑259).

After a measure or container noun, uncountable nouns stay **Singular** and countable nouns are **Plural**: *zwei Portionen Reis* vs. *zwei Portionen Bohnen* (↑259).

#### Special uses (↑260–275)

Countability is the normal case (↑260). Special groups:

- **Eigennamen** are Singular only (*Hanna, Berlin, die Weser, Gott*). They get a plural when used as an Appellativ: *die Müllers, drei Michaels, beide Amerikas, Goethes (= Menschen wie Goethe), die Ottonen, drei Havannas* (↑261). Plural forms: ↑292–295 below. Some geographic names are plural only: *die Niederlande, die Vereinigten Staaten, die Alpen, die Anden, die Ägäischen Inseln*.
- **Abstrakta**: prototypically Singular only (*Kälte, Hitze, Kindheit, Jugend, Ruhe, Schutz, Treue, Musik, Geheul, Nähe*; substantivized *das Schöne, das Stehen, das Warten*) (↑262).
  - Many have plural uses in a concrete or sort reading (*eine Schönheit, die Schönheiten des Erzgebirges; die Grausamkeiten des Krieges; die Freiheiten der Bürger; große Talente*).
  - Abstracts that include temporal bounds are countable: *die Bemühungen, die Würfe, die Tänze, die Gesänge, die Abstürze*.
  - **Ersatzplurale via a related word**: *der Rat → die Ratschläge; der Streit → die Streitigkeiten; das Alter → die Altersstufen; der Hass → die Hassgefühle; die Scham → die Regungen der Scham*.
  - Plurals also occur in technical language and literature (*Unendlichkeiten*).
- **Stoffbezeichnungen** (mass nouns) are Singular only, quantified with measure, container or shape nouns: *hundert Gramm Mehl, drei Unzen Gold, hundert Blatt Papier, ein Glas Milch, zehn Tage Urlaub*. The same holds for masses of negligible particles: *zehn Kilogramm Sand, ein Päckchen Kaffee, drei Ballen Stroh* (↑263).
  - **Portionenlesart** (the standard portion is implied): the noun stays mostly Singular after numbers above one (↑264). Usual: *zwei Kaffee*; less often *zwei Kaffees*. Usual: *nach fünf Bier*; less often *nach fünf Bieren*. Only *zwei Eis*.
  - **Sortenlesart** ('kinds of'): the noun becomes countable and pluralizes, mainly in technical language: *die Sande, die Bleie, die Eisen, die Salze, die Zemente, die Leinwände, die Stähle*. Plural forms sometimes vary: *Milche / Milchen*. Where no plural is usual, use **Ersatzplurale** with *Sorte/Art*: *zwei Sorten Fleisch, drei Arten Mehl; zwei Fleischsorten, drei Mehlarten* (↑265).
  - **Abundanzplural** for great amounts: *die Wasser* (*über den Wassern*). In the Sortenlesart, *Wasser* has an umlaut plural: ***die Wässer*** (↑266).
  - Many nouns are not fixed to the mass reading: *viel Unkraut* (mass) / *viele Unkräuter* (sorts) / *zwanzig Unkräuter* (plants); *drei Seiten Text / drei Texte; viel Holz / viele Hölzer; zwei Brote / zwei Schnitten Brot* (↑267). Count nouns can also be used as mass nouns: *ein Stück Mensch, drei Viertel Hund* (↑267).
- **Sammelbezeichnungen** (Kollektiva: *Gruppe, Herde, Schwarm, Haufen, Stapel; Wald, Gebirge, Laub, Adel, Menschheit, Publikum*) are usually countable: *zwei Gruppen Jugendlicher, zwei Schwärme, zwei Gebirge*. ***Vieh, Obst, Gemüse, Getreide*** are uncountable superordinate terms, not collectives (↑268).

#### Plural suppression with measure, quantity, container and currency nouns

This is a frequent source of "unexpected" Singular forms after numbers (↑269–275):

- **Masculine and neuter measure and quantity nouns keep the Singular form in measure constructions**, even with plural meaning: *80 Pfund (\*Pfunde) Lebendgewicht, hundert Gramm (\*Gramme) Mehl, drei Prozent (\*Prozente) Wachstum, drei Zoll dick, dreißig Mann Verlust* (↑270).
  - Plural forms can appear only when the measured thing is absent, and even then usage is not fixed: *ein paar Pfunde / ein paar Pfund loswerden; einige Prozente / einige Prozent*.
  - **No Dativ-Plural-n on these singular forms**: *mit drei Gramm (\*Grammen) Mehl, mit 3 Prozent (\*Prozenten)*.
  - **Measure nouns in unstressed -el / -er** can also be read as zero plurals (G3), so the **Dativ-n is optional**: *mit 3 Liter(n), von 5 bis 6 Meter(n), von 10 Zentner(n)*. The -n is more frequent when the measured thing does not follow directly (*in Hektolitern, nach Metern*). Forms without -n predominate when it does follow: *in 100 Meter(n) Höhe, von diesen drei Liter(n) Milch, mit vier Fünftel(n) des Gewichts* (↑270; see ↑342 in Substantiv II).
- **Container and shape nouns** are usually plural. The Singular is possible when the measure function is in the foreground: *zehn Fässer Bier / drei Fass Bier; zwei Gläser Punsch / zwei Glas Punsch; zwei Blätter Papier / zwei Blatt Papier* (↑270).
- **Time expressions are always plural** and take the Dativ-Plural-n: *14 Jahre alt; nach acht Monaten Warten; drei Jahrzehnte Bürgerkrieg* (↑270).
- **The plural ending -en/-n is never dropped**, which in practice affects feminine measure, quantity and container nouns: *drei Ellen Stoff, fünf Flaschen Wein, drei Schachteln Konfekt, nach drei Stunden Fahrt, fünf Unzen Schlangengift* (↑271).
  - Feminine nouns **with e-plural** do drop it: *die Faust → zwei Faust groß; die Maß (auch: Mass) → drei Maß Bier* (↑271).
- **Currency and coin names** (↑272–275):
  - Masculine and neuter ones normally have **no plural ending**: *zehn Euro, dreißig Cent, hundert Dollar, neunzig Pfund, hundert Mark*.
  - In a concrete reading the plural is possible but not obligatory: *in Euros / in Euro; meine Dollars / meine Dollar; für ein paar Cents / für ein paar Cent*.
  - Feminine ones keep -en: *drei Kronen, tausend Peseten*.
  - Foreign currencies sometimes use the source-language plural: *1000 Lei* beside *1000 Leu; 1000 Pesos* beside *1000 Peso*.

#### Pluraliatantum

Nouns used only in the plural, at least in a given sense (↑276). They have no Genus (↑233). Nouns marked **°** occasionally have a Singular with the same or similar meaning.

- **Finance**: die Aktiven (auch: die Aktiva); die Alimente; die Auslagen ('Unkosten'); die Diäten ('Tagegelder'); die Effekten ('Wertpapiere'; distinct from *der Effekt → die Effekte*); die °Einkünfte; die Finanzen; die °Habseligkeiten; die Kosten; die Mobilien; die Naturalien; die Passiven (auch: die Passiva); die Spesen; die Unkosten; die °Zinsen.
- **Geographic names**: die Niederlande; die Vereinigten Staaten von Amerika; die Alpen, die Dolomiten, die Anden; die Molukken, die Ionischen Inseln.
- **Others**: die Allüren ('Benehmen'); die Altwaren; die Annalen; die Annaten; die °Äonen; die °Auspizien; die Blattern; die Briefschaften; die °Brosamen; die °Chemikalien; die °Daten ('Informationseinheiten, Zahlenwerte'); die Dehors; die Dubiosen; die °Eingeweide; die °Eltern; die Exequien; die Fasten ('Fasttage'); die °Faxen; die Ferien; die Fisimatenten; die °Flausen; die Flitterwochen; die Formalien; die °Fossilien; die °Frieseln; die Gebrüder; die Genitalien; die Gerätschaften; die °Geschwister; die °Gewissensbisse; die °Gliedmaßen; die °Graupeln; die °Graupen; die °Hämorrhoiden; die Honneurs; die Honoratioren; die °Hosenträger; die Iden; die Imponderabilien; die °Ingredienzien; die °Insignien; °Jura ('Rechtswissenschaft'); die °Kaldaunen; die °(ollen) Kamellen; die °Katakomben; die Kinkerlitzchen; die Knickerbocker; die Konsorten; die Koteletten ('Backenbart'); die Kurzwaren; die °Kutteln; die Ländereien; die °Lebensmittel; die Leute; die °Machenschaften; die °Machinationen; die Manen; die Masern; die Memoiren; die °Misshelligkeiten; die °Möbel; die Molesten; die Moneten; die Mores; die Musikalien; die Nachwehen; die Odds; die Penaten; die Pocken; die °Präliminarien; die Preziosen; die Quisquilien; die °Ränke; die Rauchwaren; die Realien; die °Repressalien; die Röteln; die °Sämereien; die Saturnalien; die Schraffen; die Shorts; die °Spanten; die Sperenzien (auch: die Sperenzchen); die Spikes; die Spiritualien; die Spirituosen; die °Sporen; die Statuten ('Satzung'; distinct from *das Statut → die Statute*); die °Stoppeln; die °Streusel; die °Subsidien; die Thermen; die Treber; die Tropen; die Trümmer; die °Umtriebe; die Utensilien; die Varia; die Vegetabilien; die °Vergnügungen; die Viktualien; die °Vorfahren; die °Wanten; die °Wehen (Geburtswehen); die Wirkwaren; die Wirren; die °Zeitläuf(t)e; die °Zerealien; die °Zutaten; die °Zwillinge.

Only some are countable (*zehn Leute, drei Gerätschaften, drei Lebensmittel, zwei Vorfahren*). Others are not (*\*drei Ferien, \*drei Einkünfte*) (↑276). Occasional singulars: *eine Brosame, der Elter, dieser Vorfahr / dieser Vorfahre* (↑276).

**Festbezeichnungen *Ostern, Pfingsten, Weihnachten*** (↑277) are originally plurals.
- In the **standard language** they are mostly **Singular Neutrum**: *Hast du ein schönes Ostern gehabt? Ostern ist längst vorbei. Weihnachten fällt … auf einen Mittwoch.*
- Mainly in Süddeutschland, Österreich and the Schweiz the **plural** survives: *Die Ostern waren … kalt; die vergangenen Weihnachten; nächste Pfingsten*.
- In **wishes the plural is usual everywhere**: *Fröhliche Ostern! Frohe Pfingsten! Gesegnete Weihnachten!*
- North German **masculine** use is **not standard**: *nächsten Pfingsten, letzten Ostern*.
- As temporal adverbials, all three are standard: *Ostern / an Ostern / zu Ostern*. With adjectives or Artikelwörter the form without preposition predominates, but *an* is allowed: *dieses Weihnachten / diese Weihnachten / an diesen Weihnachten*.

### Numerus: plural formation

#### Overview of plural types

German has **five native plural endings, -e, -n, -en, -er, -s**, plus **zero plurals**, each partly **with Umlaut** (↑278). Duden overview table (↑278), with plural endings in bold:

| | ohne Pluralendung | mit Pluralendung |
|---|---|---|
| **ohne Umlaut** | der Balken → die Balken<br>das Muster → die Muster | der Tag → die Tag**e**<br>der Staat → die Staat**en**<br>das Auto → die Auto**s** |
| **mit Umlaut** | der Garten → die Gärten<br>die Tochter → die Töchter<br>der Nagel → die Nägel | der Stab → die Stäb**e**<br>der Wald → die Wäld**er**<br>die Wurst → die Würst**e** |

Combined with Umlaut this gives the following inventory. Umlaut occurs only with -e, -er and zero (↑282).

| Plural type | Example | Main source (rule) |
|---|---|---|
| -e | der Tag → die Tag**e**; das Ziel → die Ziel**e** | G1 (M/N) |
| Umlaut + -e | der Stab → die Stäb**e**; die Hand → die Händ**e** | G1+U4 (M), S1+U1 (F) |
| zero | der Balken → die Balken; das Muster → die Muster | G3 (M/N), Z4, Ge-…-e |
| Umlaut + zero | der Garten → die Gärten; die Tochter → die Töchter | G3+U4 (M), S1+U1 (F) |
| -er | das Kind → die Kind**er** | S5 + U2 (no umlautable vowel) |
| Umlaut + -er | der Wald → die Wäld**er**; das Haus → die Häus**er** | S5 + U2 |
| -en | die Last → die Last**en**; der Staat → die Staat**en** | G2 (F), S2 (M/N), Z1 (foreign endings replaced) |
| -n | die Feder → die Feder**n**; der Zeuge → die Zeuge**n** | G3 (F), Z1, S2 |
| -s | das Auto → die Auto**s**; das Hotel → die Hotel**s** | Z2, Z3, S4, ↑289 |
| foreign plurals (-i, -a, -ta, -ora/-era, -izes, …) | der Stimulus → die Stimul**i**; das Thema → die Thema**ta** | lexical, ↑284–285 |

There is **no all-embracing strict system**, but there are clear tendencies (↑278). The Duden arranges them as core rules (G1–G3), stronger special rules (Z1–Z4), lexical special cases (S1–S5) and Umlaut rules (U1–U4).

#### Core rules G1–G3 (↑279)

- **G1**: **Maskulina and Neutra** form the plural in **-e** (Umlaut: ↑282).
- **G2**: **Feminina** form the plural in **-en**.
- **G3**: **Maskulina and Neutra ending in unstressed -el, -en, -er** have a **zero plural**. **Feminina in -el or -er** take the short ending **-n**.

G3 reduces the G1/G2 ending by one *e* (zero instead of -e, -n instead of -en). Most plurals formed by G1–G3 are prosodically a **trochee**: a stressed syllable with a full vowel followed by an unstressed syllable without one.

Duden table (↑279):

| | (Normalfall) | Regel G3: reduzierte Form |
|---|---|---|
| **Regel G1** für Maskulina und Neutra | Endung -e:<br>der Tag → die Tag**e**<br>der Stab → die Stäb**e**<br>der Kontrast → die Kontrast**e**<br>das Ziel → die Ziel**e**<br>das Skelett → die Skelett**e** | endungslos:<br>der Balken → die Balken<br>der Garten → die Gärten<br>der Stummel → die Stummel<br>das Segel → die Segel<br>das Muster → die Muster |
| **Regel G2** für Feminina | Endung -en:<br>die Last → die Last-**en**<br>die Meinung → die Meinung-**en**<br>die Eigenheit → die Eigenheit-**en** | Endung -n:<br>die Tasche → die Tasche-**n**<br>die Regel → die Regel-**n**<br>die Feder → die Feder-**n** |

**Interaction with case**: in the **Dativ Plural**, plurals ending in **-e, -er, -el** add the **Dativ-Plural-n** (↑279). Per ↑341 (Substantiv II), the rule is: Nominativ Plural ending in unstressed -e, -el or -er gets -n; all other plurals (in -n/-en, -s, foreign endings such as *-a*) get no Dativ ending. The plural paradigm (Nominativ = Akkusativ = Genitiv; only the Dativ can differ):

| | -e | Uml. + -e | -er | zero (-el/-er) | zero (-en) | -en | -n | -s | foreign |
|---|---|---|---|---|---|---|---|---|---|
| Nominativ | die Tag-**e** | die Höf-**e** | die Geist-**er** | die Segel | die Gärten | die Frau-**en** | die Feder-**n** | die Auto-**s** | die Vis-**a** |
| Akkusativ | die Tag-**e** | die Höf-**e** | die Geist-**er** | die Segel | die Gärten | die Frau-**en** | die Feder-**n** | die Auto-**s** | die Vis-**a** |
| Dativ | den Tag-**e-n** | den Höf-**e-n** | den Geist-**er-n** | den Segel-**n** | den Gärten | den Frau-**en** | den Feder-**n** | den Auto-**s** | den Vis-**a** |
| Genitiv | der Tag-**e** | der Höf-**e** | der Geist-**er** | der Segel | der Gärten | der Frau-**en** | der Feder-**n** | der Auto-**s** | der Vis-**a** |

#### Additional rules Z1–Z4 (↑280)

These have a restricted scope but are **stronger than G1–G3**: if their condition holds, they apply instead of the core rules.

- **Z1**: nouns ending in **unstressed -e** in the Singular end in **-en** in the Plural (i.e. they add -n), in all three genders. For Feminina, Z1 and G2 reinforce each other.
  - *der Zeuge → die Zeugen; der Rabe → die Raben; der Buchstabe → die Buchstaben* (↑340); *der Haufe → die Haufen* (↑337)
  - *das Auge → die Augen; das Ende → die Enden; das Interesse → die Interessen*
  - *die Tasche → die Taschen; die Garage → die Garagen*
  - **Exceptions (zero plural)**: **Ge- formations** (*das Getriebe → die Getriebe; das Gebirge → die Gebirge; das Gewebe → die Gewebe*); single case *der Käse → die Käse* (Sortenplural).
- **Z2**: words ending in an **unstressed full vowel** (Vollvokal: not schwa) have the **s-plural**, whether native or foreign: *die Oma → die Omas; der Uhu → die Uhus; das Auto → die Autos; der Sozi → die Sozis; die Kamera → die Kameras; der Kakadu → die Kakadus; der Nackedei → die Nackedeis; der Kotau → die Kotaus*.
  - Exception: some **loanwords in -a and -o** take *-en* replacing the vowel (↑285): *die Firma → die Firmen; das Risiko → die Risiken* (seldom also *die Risikos*).
- **Z3**: **loanwords** ending in a **stressed full vowel** have the **s-plural**: *das Komitee → die Komitees; das Resümee → die Resümees; das Tabu → die Tabus; das Büro → die Büros; der Zoo → die Zoos; das Menü → die Menüs*.
  - Exception: **Feminina in -ee and -ie** (stressed) take **-n**: *die Allee → die Alleen; die Tournee → die Tourneen; die Galerie → die Galerien; die Sympathie → die Sympathien*.
  - **Native words and older loans** ending in a stressed full vowel usually have other plurals: *das Reh → die Rehe; der See → die Seen; das Knie → die Knie* (spoken [ˈkniːə] or [kniː]); *der Pfau → die Pfauen; die Wäscherei → die Wäschereien; die Datei → die Dateien*.
- **Z4**: diminutives in **-lein**, like those in *-chen* (G3), have a **zero plural**: *das Blümlein → die Blümlein* (cf. *das Blümchen → die Blümchen*); *das Büchlein → die Büchlein; das Schlüsselein → die Schlüsselein*.

#### Lexical special cases S1–S5 (↑281)

These patterns recur but must be **learned per lexeme** ("lexikalisches Wissen, nicht Regelwissen"). S1 and S2 invert G1 and G2.

- **S1: Feminina with e-plural**, normally with Umlaut (↑282). About **a quarter of all Feminina in the basic vocabulary** follow it; it is rare outside it. *die Kraft → die Kräfte; die Hand → die Hände; die Not → die Nöte; die Schnur → die Schnüre; die Nuss → die Nüsse; die Maus → die Mäuse*. Zero-plural single cases (S1 + G3): ***die Tochter → die Töchter; die Mutter → die Mütter*** (for *Mutter* see also ↑345).
- **S2: Maskulina and Neutra with n-plural**: *der Fürst → die Fürsten; der Prinz → die Prinzen; der Staat → die Staaten; der Muskel → die Muskeln; der Vetter → die Vettern; das Ohr → die Ohren; das Bett → die Betten*. Some of these are weak masculines with -en in the singular case forms as well (*Fürst, Prinz*). Others are strong in the Singular (*des Staates, des Ohres*), i.e. "gemischt" (↑343). Both belong to Substantiv II (↑329–340, 343).
- **S3: loanwords with en-plural and change of the word ending**: *die Firma → die Firmen; der Zyklus → die Zyklen; das Studium → die Studien* (details ↑285–288 below).
- **S4: s-plural** for (a) many loanwords, (b) some native words, (c) especially those of Low German origin (↑289):
  - (a) *das Hotel → die Hotels; das Relief → die Reliefs; der Hit → die Hits; der Klub → die Klubs; die Bar → die Bars; das Back-up → die Back-ups*;
  - (b) *der Treff → die Treffs; der Stau → die Staus; das Tief → die Tiefs* (↑290); *das Besteck → die Bestecks* (**only regional**; standard: ***die Bestecke***);
  - (c) *das Haff → die Haffs; das Deck → die Decks; das Wrack → die Wracks*.
- **S5: Maskulina and Neutra with er-plural** (always with Umlaut where possible, U2): *der Geist → die Geister; der Wald → die Wälder; der Wurm → die Würmer; der Strauch → die Sträucher; das Kind → die Kinder; das Feld → die Felder; das Loch → die Löcher; das Haus → die Häuser; der Reichtum → die Reichtümer*.
  - S5 has few members, but they are mostly basic vocabulary and frequent in texts: about **20 % of the Neutra in the basic vocabulary**.
  - The er-plural is **no longer productive** in the standard language.
  - In the centre and south it is sometimes extended to other words, which is **non-standard**: *in den Heftern* (standard: *Heften*), *die Better* (standard: *Betten*), *die Beiner* (standard: *Beine*).

#### Umlaut in the plural: U1–U4 (↑282)

**Plurals without Umlaut are the normal case.** One only has to know when Umlaut is required (U1–U3) or likely (U4):

- **U1**: **Feminina with e-plural or zero plural always have Umlaut**: *die Wand → die Wände; die Gans → die Gänse; die Stadt → die Städte; die Kunst → die Künste*; zero plural with e-deletion: *die Tochter → die Töchter; die Mutter → die Mütter*.
  - So there are **no Feminina with a plain e-plural**. The only exception: **feminine -nis and -sal derivations** follow the neuter ones and have an **e-plural without Umlaut**: *die Erkenntnis → die Erkenntnisse* (like *das Geheimnis → die Geheimnisse*); *die Trübsal → die Trübsale* (like *das Schicksal → die Schicksale*).
- **U2**: **-er plurals always have Umlaut** if the stem has an umlautable vowel: *das Fass → die Fässer; das Buch → die Bücher; das Horn → die Hörner; das Haus → die Häuser; der Wurm → die Würmer; der Wald → die Wälder*. With no umlautable vowel: *das Kind → die Kinder; das Bild → die Bilder; das Brett → die Bretter; der Geist → die Geister*.
- **U3**: **Neutra with e-plural or zero plural never have Umlaut**: *das Brot → die Brote; das Moos → die Moose; das Gesuch → die Gesuche; das Ruder → die Ruder; das Wappen → die Wappen*. With an umlaut already in the Singular nothing changes: *das Öl → die Öle; das Gefühl → die Gefühle; das Gerät → die Geräte; das Übel → die Übel*. **Only three exceptions**: ***das Floß → die Flöße; das Kloster → die Klöster; das Wasser → die Wässer*** (Sortenplural only; ↑266, 345).
- **U4**: **Maskulina** with an umlautable stem vowel and an **e-plural or zero plural** (G1, G3) **often** have Umlaut: about **50 %** in the basic vocabulary. It must be learned per word (variation: ↑345). Tendency: **monosyllables denoting living beings** prefer Umlaut: *der Koch → die Köche; der Wolf → die Wölfe; der Storch → die Störche; der Fuchs → die Füchse; der Bock → die Böcke; der Frosch → die Frösche; der Floh → die Flöhe; der Gaul → die Gäule*; but *der Hund → die Hunde; der Lachs → die Lachse; der Barsch → die Barsche*.

Duden table for U4 (↑282):

| | e-Plural (G1) | endungsloser Plural (G1 und G3) |
|---|---|---|
| **ohne Umlaut** | der Tag → die Tag**e**<br>der Huf → die Huf**e** | der Balken → die Balken<br>der Stapel → die Stapel |
| **mit Umlaut** | der Betrag → die Beträg**e**<br>der Hof → die Höf**e** | der Garten → die Gärten<br>der Nagel → die Nägel |

**All other plurals (-en, -n, -s, foreign plurals) are formed without Umlaut** (↑282). *der Garten → die Gärten* is not a counterexample: *-en* belongs to the stem, so this is a zero plural with Umlaut.

*(Not from Duden: the umlautable vowels are a, o, u, au, which become ä, ö, ü, äu. Umlaut affects the stressed stem vowel of the head, e.g. Bahn**hof** → Bahn**höfe**, never a schwa syllable.)*

#### Compounds and prefix formations (↑283)

**Compounds and prefix formations take the plural of their head (Grundwort)**: *der Bahnhof → die Bahnhöfe* (like *der Hof → die Höfe*); *die Haustür → die Haustüren; das Osterei → die Ostereier; die Unart → die Unarten; der Missgriff → die Missgriffe*. Exception: **Ge- formations** do not take the plural of their base but follow the general rules: *das Gehölz → die Gehölze* (G1, although *Holz → Hölzer*); *das Gerippe → die Gerippe* (Z1 exception, ↑280, although *Rippe → Rippen*). The *-mann → -leute* compounds (↑236, above) are lexical exceptions.

#### Plurals of loanwords (↑284–288)

- **Source-language plural kept**, mainly in technical and educated Latin words (↑284): *der Stimulus → die Stimuli; der Bonus → die Boni; das Genus → die Genera; das Tempus → die Tempora; der Kasus → die Kasus* (plural pronounced [ˈkaːzuːs]); *das Abstraktum → die Abstrakta; der Appendix → die Appendizes*.
- **German rules applied** (↑284): *das Ventil → die Ventile* (G1); *der Zirkus → die Zirkusse* (G1); *die Figur → die Figuren* (G2); *der Biologe → die Biologen* (Z1); *der Computer → die Computer* (G1/G3); *der Ajatollah → die Ajatollahs*.
- **Variation, both standard** (↑284): ***der Index → die Indexe / die Indizes; das Lexikon → die Lexiken / die Lexika; das Pronomen → die Pronomen / die Pronomina***.
- **Irregular single cases** (↑284): *der Charakter → die Charaktere* (e-plural with stress shift, against G1/G3); *das Klima → die Klimate* (stem change); *das Prozedere → die Prozedere* (zero, against Z1); *der Konsul → die Konsuln* (short -n after a full vowel).

**Z1 reinterpreted: replace the (pseudo-)inflectional ending with -en** (↑285). Instead of "-e + n", the *-e* can be seen as an inflectional ending replaced by *-en*: *die Seit-e → die Seit-en*, cf. *Täsch-chen, Aug-apfel*. This also explains loanword plurals:

> **Z1 (revised)**: Nouns whose Singular has a (possibly only apparent) inflectional ending replace it in the Plural by **-en**.

| Singular ending | Example |
|---|---|
| -e | die Seit-e → die Seit-**en**; der Zeug-e → die Zeug-**en**; das Aug-e → die Aug-**en** |
| -a | die Firm-a → die Firm-**en**; die Vill-a → die Vill-**en**; das Prism-a → die Prism-**en** |
| -o | das Risik-o → die Risik-**en**; das Kont-o → die Kont-**en** |
| -us | der Zykl-us → die Zykl-**en**; der Rhythm-us → die Rhythm-**en**; der Radi-us → die Radi-**en** |
| -os | der Myth-os → die Myth-**en** |
| -is | die Prax-is → die Prax-**en** |
| -um | das Stadi-um → die Stadi-**en**; das Muse-um → die Muse-**en**; das Gremi-um → die Gremi-**en** |
| -on | das Stadi-on → die Stadi-**en** |

"Possibly only apparent" covers words that have no morpheme boundary at that point in the source language (*das Interess-e → die Interess-en; das Prism-a → die Prism-en*).

**Competing plurals for -a and -o nouns** (↑285). These can also be read as unanalysed (ending-less) words, so Z2 gives an s-plural:

| | source-language plural | German n-plural (Z1) | s-plural (Z2) |
|---|---|---|---|
| das Konto | die Kont**i** (ital.) | die Kont**en** (**heute vorherrschend**) | die Konto**s** (mostly in computing) |
| das Thema | die Thema**ta** (altgriech.) | die Them**en** (**heute vorherrschend**) | die Thema**s** |

The n-plural seems to be winning in the long run because it fits the preferred trochaic plural shape (↑285). **Not standard, though frequent: foreign plural + s**: *\*Kontis, \*Thematas, \*Antibiotikas, \*Visas* (↑285). (Correct: *Konti/Konten/Kontos; Themata/Themen/Themas; Antibiotika; Visa*.)

**-us / -os no longer felt as an ending → G1 e-plural with doubled s** (↑286), like *das Geheimnis → die Geheimnisse*: *der Zirkus → die Zirkusse; der Sozius → die Soziusse; das Rhinozeros → die Rhinozerosse; der Korpus* ('massives Möbelstück') → *die Korpusse* (but technical *das Korpus* 'Datensammlung' → *die Korpora*); *der Globus → die Globusse* (but still mostly ***die Globen***).

**Mischplurale** (↑287): *-en* has often replaced a foreign plural (*-i, -ae, -a*), also with Singulars that have no ending in German: *die Figur → die Figur-en* (Latin *figurae*). Some n-plurals keep source-language stem extensions or stress shifts (lexical, group S3):
- *das Prinzip → die Prinzipi-en*
- *die ˈSpirans → die Spiˈrant-en*
- *das ˈStimulans → die Stimuˈlanti-en*
- *der ˈAtlas → die Atˈlanten* (less often *die Atlasse*, G1)
- *der ˈEmbryo → die Embryˈonen* (also *die ˈEmbryos*, Z2)

**Loanwords in -or** (↑288):
- If the **syllable before -or is stressed** in the Singular: Mischplural **-en with stress shift**: *der ˈAutor → die Auˈtoren; der Diˈrektor → die Direkˈtoren; der Akkumuˈlator → die Akkumulaˈtoren*. For their Singular case forms see ↑329 (Substantiv II).
- If **-or itself is stressed**: **e-plural**: *der Maˈjor → die Maˈjore; der Teˈnor* ('Sänger') *→ die Teˈnöre* (**with Umlaut!**).
- **Variation**: ***der ˈMonitor → die ˈMonitore / die Moniˈtoren; der ˈMotor / der Moˈtor → die Moˈtoren / die Moˈtore***.

#### The s-plural (↑289)

Three partly overlapping groups:

1. **Regular after a final full vowel** (Z2, Z3; competition with the n-plural ↑285): *das Piano → die Pianos; das Sofa → die Sofas; das Büro → die Büros; das Komitee → die Komitees*.
2. **Established in loans from English, French and Spanish**, but with source-language spelling and pronunciation details usually ignored. It also occurs in some native words and in loans from languages without an s-plural. This is mainly lexical knowledge:
   - *die Bar → die Bars; der Schal → die Schals; der Hit → die Hits; der Job → die Jobs*
   - ***das Pony → die Ponys*** (not English *-ies*); *das Finish → die Finishs* (not English *-es*)
   - *das Hotel → die Hotels; das Brikett → die Briketts* (or G1 ***die Brikette***)
   - ***das Niveau → die Niveaus*** (not French *-x*); ***das Journal → die Journals*** (not *journaux*)
   - *die Hazienda → die Haziendas; der Sombrero → die Sombreros*
   - *das Wrack → die Wracks* (less often G1 *die Wracke*); *der Treff → die Treffs*
   - *der/das Joghurt → die Joghurts* (also zero: *die Joghurt*)
3. **Makeshift plural** (Behelfsplural) for not yet or weakly lexicalized items, where marking is often dropped altogether (↑296): Kurzwörter *der Prof → die Profs; die GmbH → die GmbH(s)*; letters *drei F(s)*; quotations *viele Wenn(s) und Aber(s)*; colour words *das Grün → die Grün(s), das Weiß → die Weiß*; names *die deutschen Gretchen(s)*; product names *zwei Dells, zwei Sharan(s)*.

**The s-plural is excluded:**
- **after a final s-sound** in loanwords. English *-es* is practically never adopted, so the core rules apply: G1 *der Boss → die Bosse; der Mix → die Mixe; das Fax → die Faxe*; G2 *die Miss → die Missen; die Hostess → die Hostessen; die Box → die Boxen*. Variation: ***der Bypass → die Bypässe*** (G1 + U4; less often *die Bypasses*); ***das Interface → die Interface*** (still mostly *die Interfaces*);
- **almost entirely for Maskulina in -er** (G1/G3): *der Jogger → die Jogger; der Printer → die Printer; der Computer → die Computer; der Bulldozer → die Bulldozer; der Discounter → die Discounter*.

#### Abbreviations, Kurzwörter, single letters (↑290)

- **Schreibabkürzungen**: plural endings are written only occasionally:
  - *Abb., Stk., Bsp.* stand for Singular or Plural;
  - with ending: *Nr. → Nrn.; Bd. → Bde.*;
  - by doubling the (last) letter: *Hg. → Hgg.* (also invariable *Hrsg.*); *Ms. → Mss.*
- **Kurzwörter**: the **s-plural dominates**, especially when they end in a full vowel in speech: *die Lok → die Loks; der Treff → die Treffs; das Tief → die Tiefs; der Akku → die Akkus; der/die Studi → die Studis*.
- **Initialkurzwörter and single letters**: the plural -s is often omitted, at least in writing: *das AKW → die AKW(s); das EKG → die EKG(s); die drei T*. It is most likely to appear with **Feminina**, where the article does not distinguish Singular and Plural: ***die GmbHs, die AGs***. Both *die zwei Fs* and *die drei T* occur.

#### Quotation nouns and colour words (↑291)

- **Zitatsubstantivierungen** are rarely pluralized. If they are, they take **-s or zero**; the s-variants are more northern: ***viele Wenns und Abers / viele Wenn und Aber***, both cited without restriction.
- **Ending-less substantivized colour adjectives**: the plural -s is considered **colloquial**, and it is **always absent after s-sounds**: *das Grün → die Grün(s); das Blau → die Blau(s); das Schwarz → die Schwarz; das Weiß → die Weiß* (*die Rots, die Blaus*, A. Macke).
- **Adjectivally inflected** substantivizations (*die Grünen, die Roten*) belong to the Adjektiv section (↑472–475, 492, 1527).

#### Plurals of Eigennamen (↑292–295)

A plural of a singular Eigenname always shifts it towards an Appellativ (↑292).

- **First names** ('people called …') have two standard options. The **ordinary rules G1–G3/Z4** dominate in traditional literary language, the **s-plural** in colloquial language (↑293):
  - *die Adelheiden (G2) / Adelheids; zwei Susannen (G2/G3) / Susannes; die Heinriche (G1) / Heinrichs; unsere beiden Rudolfe (G1) / Rudolfs*
  - *die drei Peter (G1/G3) / Peters; die Hänsel / Hänsels; die Jürgen / Jürgens; die Fritzchen / Fritzchens; die Mäxlein (Z4) / Mäxleins*
  - **Female names in -er and -el**: zero or -s, **hardly -n**: *die beiden Esther / Esthers (\*Esthern); die deutschen Gretchen / Gretchens*.
  - **Names ending in a full vowel**: **only -s** (Z2): *die Annas, die Marias, die Uschis, die Kittys, die Lilos, die Hugos, die Ottos, die Willis, die Johnnys, die Mischas*.
  - **Names ending in full vowel + s**: often zero: *die beiden Agnes; drei Tobiasse (G1) / Tobias*.
- **Family names** ('members of the family …') normally take **-s** (↑294): *die Rothschilds, die Buddenbrooks, die Mecklenburgs; Meiers besuchen Müllers*.
  - After a **final s-sound**: today mostly zero, regionally **-ens**: *(Familie) Jacobs → die Jacobs; Weiß → die Weiß / Weißens; Schulz → die Schulz / Schulzens; Schulze → die Schulzes / Schulzens*.
  - Zero also occurs elsewhere, especially for names in *-e, -el, -er, -en*: *die Goethes / Goethe; die beiden Schlegels / Schlegel; die Grimms / Grimm*.
- **Geographic names** (different bearers of the same name): with or without -s: *beider Amerika(s), die zwei Frankfurt(s), die beiden Korea(s)*; but only *das Königreich beider Sizilien* (↑295).

#### Variation (Schwankungsfälle) and plurals that differ in meaning (↑296)

Many nouns, native and foreign, have **two (or more) standard plurals**. The full list is the ↑345 table (Substantiv II). Examples given in ↑296:

- *das Scheusal → die Scheusale / die Scheusäler*
- *der Bogen → die Bogen / die Bögen*
- *der General → die Generale / die Generäle*
- *der Test → die Tests / die Teste*
- *das Konto → die Konti / die Kontos / die Konten*

**Regional tendencies**: the north uses the plural -s more, the south less than the standard language. Typical case, masculines in -el, where the standard form is G1/G3 zero:
- standard ***die Onkel***;
- northern ***die Onkels*** (s-plural);
- southern ***die Onkeln*** (n-plural, cf. S2).

**Non-standard zero plurals of words ending in a full vowel** (against Z2): *mit zwei \*Kamera, von drei \*Auto, zwei \*Konto*.

**Different plurals for different meanings are not variation** (↑296): ***die Bank → die Bänke*** ('Sitzgelegenheiten') vs. ***die Bank → die Banken*** ('Finanzinstitute'). More pairs in ↑345.

#### Ersatzplurale (summary)

Where a noun has no (usual) plural, or the plural is replaced by another word, the Duden mentions:
- **-leute** for *-mann* compounds (*Bergleute, Fachleute, Zimmerleute*; ↑236);
- **-sorten / -arten** and *Sorte/Art + noun* for mass nouns (*Fleischsorten, Mehlarten, zwei Sorten Fleisch*; ↑265);
- **related nouns with plural** for abstracts (*Ratschläge, Streitigkeiten, Altersstufen, Hassgefühle, Regungen der Scham*; ↑262);
- **Stück + mass noun** for countable quantities (*zwei Stück Obst*; ↑259).

#### Decision procedure for the plural (derived from the Duden's rule ordering)

The Duden says S-cases are lexical, Z-rules override G-rules, and Umlaut is decided separately (↑279–282). A dictionary plural (3rd Kennform, ↑344) should always win. For unknown words the following order follows:

```
plural(noun, genus):
  0. lexicon entry (incl. S1–S5, foreign plurals, -mann→-leute, ↑345 variants) → return all listed forms
     Pluraletantum → no singular; uncountable → no plural (except Sorten-/Portionen-/Abundanz reading)
  1. compound or prefix formation (not Ge-)        → plural of the head (↑283)
  2. diminutive -chen / -lein                     → zero (Z4, G3)
  3. ends in unstressed -e:
        Ge-…-e formation (Getriebe, Gebirge), Käse → zero
        otherwise                                 → +n (Z1)             [all genders]
  4. ends in unstressed full vowel (-a,-o,-i,-u,…) → +s (Z2)
        (lexical -a/-o/-us/-um/-on/-os/-is → stem + en, Z1 revised: Firmen, Risiken, Museen)
  5. loanword ending in stressed full vowel        → +s (Z3)
        Femininum in stressed -ee/-ie             → +n (Alleen, Galerien)
        native/old word                           → mostly other plurals, lexical (Rehe, Seen, Knie, Pfauen, Dateien)
  6. Femininum:   unstressed -el/-er → +n (G3); else +en (G2)
                  -nis → -nisse (↑282)          [(not from Duden): -in → -innen]
  7. Mask./Neutr.: unstressed -el/-en/-er → zero (G3); else +e (G1)
                  -nis → -nisse, -us/-os → -usse/-osse (↑286)
                  loanword ending in s-sound → never -s (↑289)
                  Maskulinum in -er          → never -s (↑289)
  Umlaut:  -er plural → always if umlautable (U2)
           Fem. -e / zero plural → always (U1), except -nis, -sal
           Neutr. -e / zero → never (U3), except Floß, Kloster, Wasser(Sorten)
           Mask. -e / zero → lexical, ~50 % (U4); tendency: animate monosyllables
           -en, -n, -s, foreign plurals → never (↑282)
```

### Interactions with case inflection (pointers to Substantiv II)

- **Dativ-Plural-n**: added to plurals in unstressed -e, -el, -er (↑279, 341). Not added to singular-form measure nouns (*mit drei Gramm*) and optional for -el/-er measure nouns (*mit 3 Liter(n)*) (↑270, 342). Time expressions take it (*nach acht Monaten*).
- **Weak masculines** (*der Fürst, der Prinz, der Zeuge, der Rabe*) have the same -(e)n in the plural (S2, Z1). Their Singular forms are in ↑329–340; special cases with Genitiv in *-ens*: *der Buchstabe* (↑340), *der Haufe/Haufen* (↑337).
- **Mixed nouns** (strong Singular + -(e)n plural: *der Staat, das Ohr, das Bett, der Muskel, der Vetter*) are classified in ↑343. Case and number inflection are largely independent and both are steered mainly by Genus (↑343).
- **-or nouns with Mischplural** (*der Autor → die Autoren*): for their Singular case forms the Duden refers to ↑329 (↑288).
- **Kennformen** (Nom. Sg., Gen. Sg., Nom. Pl.) as given in dictionaries determine the full paradigm (↑344).

### Notes for the analyzer

**(a) Information needed to determine the form**

- **Genus of the noun**: lexical. No complete rule system exists (↑234), so it must come from a lexicon. Fallbacks for unknown words:
  - compound head / prefix base (↑252); Ge- collective → Neutrum;
  - suffix table (↑252–253); semantic rules for persons and animals (↑236–239) and for names (↑241–251);
  - Kurzwort → gender of the full form (↑243); quoted words and letters → Neutrum (↑242).
- **Person reference**: diminutive person nouns are Neutrum (*das Mädchen*). Substantivized adjectives choose Maskulinum or Femininum by the referent's sex (↑236, 238).
- **Plural form**: lexical (3rd Kennform, ↑344); fallback via the decision procedure above. Store **all** standard variants (↑284, 296, 345).
- **Countability and reading**: is the noun used as mass, sort, portion or count noun (↑258–268)? This decides whether a Plural is possible at all (*zwei Kaffee* vs. *zwei Kaffees*; *Wasser* vs. *Wässer*).
- **Measure construction context**: a masculine or neuter measure, quantity or currency noun after a number stays Singular (↑270, 273). Feminine -en plurals are never dropped (↑271, 274).
- **Proper-name status**: first names, family names and place names pluralize differently (↑292–295).
- **Variety** (standard vs. regional/colloquial) for the many regionally marked forms.

**(b) Syncretisms and ambiguities**

- **Plural neutralizes Genus**: Artikelwörter and Adjektive are identical for all genders in the plural (↑233). The gender of a plural noun phrase cannot be read off its determiners, and it is irrelevant for their form. Pluraliatantum have no Genus at all.
- **Zero plurals** (M/N in -el/-en/-er, -chen, -lein, Ge-…-e, *Käse, Kasus, Prozedere, Pronomen*; Fem. *Töchter, Mütter* only with Umlaut) make the noun form identical in Singular and Plural. Number shows only on the Artikelwort and the Dativ-Plural-n.
  - Cross-cell identities: *der Balken* = Nom. Sg. and Gen. Pl.; *die Muster* (Nom./Akk. Pl.) vs. *das Muster*.
  - Zero plurals of nouns in *-en* take no Dativ-Plural-n (↑341), so *den Balken* can be Akk. Sg. or Dat. Pl.
- **Feminine Artikel *die*** is the same in Nom./Akk. Singular and Plural. With an unmarked plural (*die GmbH, die AKW*) number is ambiguous; this is why -s is preferred with feminine initialisms (↑290).
- **Measure nouns in -el/-er** (*drei Liter, zehn Meter*): Singular form or zero plural cannot be decided (↑270, 342).
- **Invariant currencies and measures** (*zehn Euro, drei Prozent*): Singular form with plural meaning (↑270, 273).
- **Firm names**: gender visible only in anaphora, and both Neutrum and Femininum are correct (↑251).
- **Festbezeichnungen**: *Weihnachten* can be Neutrum Singular (*dieses Weihnachten*) or Plural (*diese Weihnachten, Frohe Weihnachten*) (↑277).
- **Same spelling, different gender/plural by meaning** (*die Bank → Bänke/Banken*; *der/das/die Band*): the lemma alone does not fix the form; the sense does (↑296, 345).

**(c) Several correct forms (an exercise must accept all)**

- Gender variants:
  - *der/die Abscheu; das/die Versäumnis; der/die Wulst; das/der Zepter; der/das Virus* (allgemeinsprachlich); *die/das Cola, die/das Soda* (north/south);
  - *der Irak / (das) Irak; das Kosovo / der Kosovo; der/die Peloponnes*;
  - firm names Neutrum/Femininum; ship names *der/die »Pfeil«*; aircraft *die/der Airbus*;
  - regional: *der/die Dispens* (österr.), *der/das Raster* (fachspr.), *das/die Foto* (schweiz.) (↑233, 243–251, 252, 256–257).
- Nominative variants: *der Haufe / der Haufen* (↑257).
- Plural variants (all standard unless noted):
  - *Indexe/Indizes; Lexiken/Lexika; Pronomen/Pronomina; Konti/Konten/Kontos; Themata/Themen/Themas*
  - *Atlanten/Atlasse; Embryonen/Embryos; Monitore/Monitoren; Motoren/Motore; Globen/Globusse; Brikette/Briketts; Wracks/Wracke*
  - *Joghurts/Joghurt; Bypässe/(Bypasses); Interfaces/Interface; Risiken/(Risikos)*
  - *Scheusale/Scheusäler; Bogen/Bögen; Generale/Generäle; Tests/Teste; Milche/Milchen*
  - *Bergleute/Bergmänner; Fuhrleute/Fuhrmänner*
  - (↑236, 265, 280, 284–289, 296)
- Measure and portion contexts:
  - *zwei Kaffee / zwei Kaffees; fünf Bier / fünf Biere(n); ein paar Pfund / Pfunde; einige Prozent / Prozente*
  - *drei Fass / Fässer Bier; zwei Glas / Gläser Punsch; zwei Blatt / Blätter Papier*
  - *in Euro / in Euros; Dollar / Dollars; Cent / Cents; 1000 Peso / Pesos; 1000 Lei / Leu*
  - *mit 3 Liter / Litern* (↑264, 270, 273, 275)
- Abbreviations and quotations: *die AKW / AKWs; die GmbH / GmbHs; viele Wenn und Aber / Wenns und Abers; die Grün / Grüns* (colloquial -s) (↑290–291).
- Names:
  - *die Heinriche / Heinrichs; die Susannen / Susannes; die Esther / Esthers; die Goethes / Goethe*
  - *die Schulz / Schulzens* (regional); *Tobiasse / Tobias; beider Amerika / Amerikas* (↑293–295)
- Festbezeichnungen: *Ostern / an Ostern / zu Ostern; dieses Weihnachten / diese Weihnachten / an diesen Weihnachten* (↑277).
- Klasse C nouns predicated of institutions: *als Eigentümerin / als Eigentümer* (↑237).

**(d) Good distractors (wrong in the standard language)**

- **Wrong plural rule for the class**:
  - **G2 on an S1 feminine** (*\*Handen* for *Hände*), **G1 on an S2 noun** (*\*Staate* for *Staaten*), **G1 on an S5 noun**, **s on a G-rule noun**: the Duden presents S1/S2 as inversions of G1/G2 (↑281).
  - **The other umlaut option**:
    - umlautless e-plural for Feminina (*\*Wande, \*Kunste*) does not exist (U1);
    - Umlaut on neuter e-/zero plurals (*\*Bröte*) does not exist except *Flöße, Klöster, Wässer* (U3);
    - Umlaut with -en/-s plurals does not exist (↑282).
    - Caution: for masculines (U4) and ↑345 nouns, check that the other option is not itself a standard variant (*Bogen/Bögen, Generale/Generäle*).
  - **-n/-s on masculine/neuter -el/-er/-en nouns**: *\*Computers, \*Joggers* (↑289); northern *Onkels*, southern *Onkeln* (non-standard, ↑296); *\*Esthern* (↑293).
  - **Regional er-plurals**: *\*Better, \*Beiner, \*Heftern* (↑281).
  - **Zero plural of vowel-final words**: *\*zwei Kamera, \*drei Auto, \*zwei Konto* (↑296).
  - **Foreign plural + s**: *\*Kontis, \*Thematas, \*Antibiotikas, \*Visas* (↑285).
  - **Source-language plural spelling instead of the German s-plural**: *Ponies, Niveaux, Journaux* (German: *Ponys, Niveaus, Journals*, ↑289).
  - **English -es plural**, "practically never adopted" (↑289): *Bosses, Boxes, Finishes* (German: *Bosse, Boxen, Finishs*). Exception to watch: *Bypasses* is a rarer but attested variant of *Bypässe*.
  - **Regional s-plural** *Bestecks* (standard *Bestecke*, ↑281).
- **Measure constructions**:
  - plural of masculine/neuter measure nouns: *\*80 Pfunde Lebendgewicht, \*hundert Gramme Mehl, \*drei Prozente Wachstum* (↑270);
  - Dativ-n on singular forms: *\*mit drei Grammen, \*mit 3 Prozenten* (↑270);
  - dropped feminine -en: *\*fünf Flasche Wein, \*drei Stunde Fahrt* (↑271);
  - singular time expressions: *\*14 Jahr alt* (↑270).
- **Gender distractors**:
  - the gender the suffix table predicts, applied to its listed exceptions: *\*der Reisig* (correct: *das*), *\*der Reling* (*die*), *\*die Genie* (*das*), *\*die Sellerie* (*der*), *\*das Pudding* (*der*), *\*das Firma* (*die*), *\*das Reichtum, \*das Irrtum* (*der*); and *-nis/-sal/-tum* words with the wrong one of their two genders (↑252–253);
  - natural sex instead of Genus for diminutives: *\*die Mädchen* (Sg.), *\*der Bübchen* (↑236);
  - the full form's gender for Kurzwort exceptions: *\*der Kino, \*die Foto* (Germany), *\*der Taxi* (↑243);
  - Neutrum for article-taking country names (*\*das Schweiz, \*das Türkei*), or Femininum for articleless ones with a secondary article (*\*die heutige Frankreich*) (↑244);
  - masculine Festbezeichnungen *\*nächsten Pfingsten* (north, non-standard, ↑277).
- **Ersatzplural confusions**: for *Hauptmann, Landsmann, Zimmermann* the Duden gives only *-leute*. Newer *-mann* compounds take only *-männer* (*Milchmänner, Schutzmänner*). *Fachleute* vs. *Fachmänner* differ in meaning (↑236).

## Substantiv II: Kasusflexion

This section covers how a noun marks case (Kasus) in the Singular and Plural, which inflection pattern (Flexionsklasse) a noun follows, and the many places where the expected case ending is missing or varies. Plural formation (the plural suffixes, Umlaut, rules G1–G3, S1–S5, Z1–Z3) and gender assignment are in **Substantiv I**. This section only uses them where a case form depends on them. Sources: Duden §1.5–1.7 (↑297–345) and, from the Kongruenz chapter (Der Satz → Kongruenz), §2.4 "Unterlassung der Kasusflexion bei Substantiven" and §2.5 "Besondere Regeln für den Genitiv" (↑1530–1539).

Conventions used here: **bold** marks the *case* ending only. Plural suffixes are not bolded. Parentheses mark an optional segment, e.g. `dem Raum(**e**)` = *dem Raum* or *dem Raume*. `*` marks a form the Duden calls not standard; `?` marks a doubtful form (Duden's own marks).

### Overview

- Case is a feature of the whole Nominalphrase, not just of the noun (↑1228). In German, noun, Artikelwort and Adjektiv inflect *together*, and the Artikelwort and the strongly inflected Adjektiv usually show case more clearly than the noun itself (↑297; details of Wortgruppenflexion ↑1517–1533, covered in the section on Wortgruppenflexion).
- The noun has only **four case endings** in total (↑298):
  1. the **Genitiv-s**: *-es/-s* in Flexionsklasse II (↑301–314), *-s* in III (↑320–327);
  2. the **Dativ-e** in II, in today's German almost only in fixed phrases (↑317–319);
  3. the **Dativ-Plural-n** in V (↑341–342);
  4. the "**Nicht-Nominativ-Endung**" *-en/-n* in IV (↑328–340).
  Special case: Genitiv Singular in *-ens* (↑323, ↑337–340).
- Nominativ and Akkusativ differ at most in the Singular of the Maskulinum (and in the 1st/2nd person Personalpronomen). Everywhere else they are identical (↑298, ↑199).

### The five Flexionsklassen (↑298)

The Duden numbers the case patterns I–V. ("Flexionsklasse" = Deklinationsart = Paradigma = Formenreihe.) This is the Duden's own table, with columns = classes. Classes I–IV are Singular patterns, V is the Plural pattern.

| | I endungslos | II stark | III stark (Eigennamendeklination) | IV schwach | V (Plural) |
|---|---|---|---|---|---|
| Nominativ | die Zahl | der Raum | Anna | der Prinz | die Leute |
| Akkusativ | die Zahl | den Raum | Anna | den Prinz**en** | die Leute |
| Dativ | der Zahl | dem Raum(**e**) | Anna | dem Prinz**en** | den Leute**n** |
| Genitiv | der Zahl | des Raum**(e)s** | Anna**s** | des Prinz**en** | der Leute |

| | I | II | III | IV | V |
|---|---|---|---|---|---|
| Nominativ | die Ersparnis | der Kreis | Iris | der Zeuge | die Trümmer |
| Akkusativ | die Ersparnis | den Kreis | Iris | den Zeuge**n** | die Trümmer |
| Dativ | der Ersparnis | dem Kreis(**e**) | Iris | dem Zeuge**n** | den Trümmer**n** |
| Genitiv | der Ersparnis | des Kreis**es** | Iris**’** | des Zeuge**n** | der Trümmer |

| | I | II | III | IV | V |
|---|---|---|---|---|---|
| Nominativ | die Regel | das Segel | Basel | der Quotient | die Sachen |
| Akkusativ | die Regel | das Segel | Basel | den Quotient**en** | die Sachen |
| Dativ | der Regel | dem Segel | Basel | dem Quotient**en** | den Sachen |
| Genitiv | der Regel | des Segel**s** | Basel**s** | des Quotient**en** | der Sachen |

Endings only:

| | I | II | III | IV | V |
|---|---|---|---|---|---|
| Nominativ | – | – | – | – | – |
| Akkusativ | – | – | – | **-en/-n** | – |
| Dativ | – | – / (**-e**) | – | **-en/-n** | **-n** (only if Nom. Pl. ends in unstressed *-e, -el, -er*) |
| Genitiv | – | **-es/-s** | **-s** (fused with a final s-sound, written *’*) | **-en/-n** | – |

**The Genitiv Singular predicts the rest of the Singular** (↑298). It is therefore the 2nd Kennform of the noun (↑344):
- Gen. Sg. endungslos → Akk. and Dat. Sg. endungslos.
- Gen. Sg. *-es/-s* → Akk. and Dat. Sg. endungslos (optional Dativ-e ↑317).
- Gen. Sg. *-en/-n* → Akk. and Dat. Sg. *-en/-n*.

#### Choosing the class: rules K1–K5 (↑299)

Classes I, II and V are the **Normalmuster**. Only gender and number decide between them:
- **K1**: Femininum + Singular → Flexionsklasse I (endungslos)
- **K2**: Maskulinum/Neutrum + Singular → Flexionsklasse II (stark)
- **K5**: Plural → Flexionsklasse V

Classes III and IV are **Sondermuster**. If their conditions hold, they override K1/K2/K5:
- **K3**: Eigenname + artikellos → Flexionsklasse III
- **K4**: Maskulinum + belebt + n-Plural → Flexionsklasse IV (schwach)

Mixtures of II and IV (*der Name, des Namens*; *das Herz, des Herzens*) are lexical exceptions (↑337–340).

Decision order as code:

```
if number == Plural:                         -> V   (K5)
elif proper_name and no Artikelwort:         -> III (K3)   # any gender: Annas, Iris'
elif lexeme in MIXED_II_IV:                  -> mixed (↑337–340): Name, Glaube, Buchstabe, Herz ...
elif gender == Mask and lexeme is weak:      -> IV  (K4 + lexical lists/exceptions, ↑329–334)
elif gender == Fem:                          -> I   (K1)
else:                                        -> II  (K2)   # Mask/Neutr
```

"lexeme is weak" cannot be computed from K4 alone. K4 has exceptions (*Autor*, *Vetter*, *Konsul*), and some inanimate nouns are weak (*Quotient*, *Automat*). See the Flexionsklasse IV section below.

#### Terminology: stark, schwach, gemischt (↑343)

Traditionally both Singular case inflection and plural formation are called *stark* or *schwach*: the ending *-en/-n* is "schwach", anything else (including no ending) is "stark". Combining the two gives the traditional **noun class** (Substantivklasse):

| Kasusflexion im Singular | Pluralbildung | Substantivklasse | Examples (↑343) |
|---|---|---|---|
| stark/endungslos | stark/endungslos | **stark** | der Tag, des Tages, die Tage; die Kraft, die Kräfte; das Auto, die Autos |
| stark/endungslos | schwach (*-en/-n*) | **gemischt** | der Staat, des Staates, die Staaten; das Ohr, die Ohren; die Frau, die Frauen |
| schwach | schwach | **schwach** | der Zeuge, des Zeugen, die Zeugen; der Prinz, des Prinzen, die Prinzen |
| schwach | stark | does not occur | — |

- The Duden rejects calling Feminina with endungslos Singular and n-Plural "schwach", as some grammars do. Modern German has only *gemischte* and *starke* Feminina. Old weak Feminina survive only as relics: *aufseiten / auf Seiten* (= auf der Seite), *auf Erden* (= auf der Erde), poetic *in der Erden* (Schiller) (↑343).
- **Terminology clash:** the Duden's "gemischt" (stark Sg. + schwach Pl.) is not the same thing as its "Mischungen von starker und schwacher Kasusflexion" (*Name/Namens*, ↑337), which many textbooks also call "gemischte Deklination". Code should keep the two concepts apart.
- Case and number inflection are largely independent of each other. Gender controls both (↑299, ↑279). The only usable link between them is the weak Maskulina (↑329).

Frequencies (Mugdan 1977, from ↑343; % of dictionary entries / % of running text). They show which pattern to assume by default:

| Gen. Sg. | Nom. Pl. | Example | Wortschatz | Text |
|---|---|---|---|---|
| Mask./Neutr. *-es/-s* (K2) | *-e* | der Tag, des Tages, die Tage | 22.6 | 29.9 |
| *-es/-s* | – | der Balken, des Balkens, die Balken | 13.1 | 9.3 |
| *-es/-s* | *-er* | der Geist, des Geistes, die Geister | 2.3 | 3.1 |
| *-es/-s* | *-s* | der Uhu, des Uhus, die Uhus | 2.4 | 0.9 |
| *-es/-s* | *-en/-n* | der Staat, des Staates, die Staaten; das Album, die Alben | 0.8 | 4.9 |
| Mask. *-en/-n* (K4) | *-en/-n* | der Zeuge, des Zeugen, die Zeugen | 3.7 | 1.6 |
| Fem. – (K1) | *-e* | die Kraft, der Kraft, die Kräfte | 1.3 | 1.3 |
| – | – | die Tochter, die Töchter | 0.2 | 0.2 |
| – | *-s* | die Kamera, die Kameras | 0.2 | 0.02 |
| – | *-en/-n* | die Frau, die Frauen; die Feder, die Federn | 52.0 | 48.5 |

#### Kennformen and dictionary notation (↑344)

Dictionaries (including the Rechtschreibduden) give three Kennformen: (1) Nominativ Singular with article, (2) the ending of the Genitiv Singular, (3) the ending of the Nominativ Plural. If there is Umlaut or another stem change, the full plural form is written out. This format can be parsed directly:

- `Hund, der; -[e]s, -e` → Maskulinum; Gen. *des Hundes/des Hunds*, hence class II: Akk. *den Hund*, Dat. *dem Hund(e)*; Pl. *die Hunde*, Dat. Pl. *den Hunden*, Gen. Pl. *der Hunde*.
- `Hand, die; -, Hände` → Femininum; Gen. *der Hand* (class I); Pl. *die Hände*, Dat. Pl. *den Händen*.
- `Prinz, der; -en, -en` → Gen. *des Prinzen* (class IV), hence Akk./Dat. *den/dem Prinzen*; Pl. *die Prinzen* in all cases.
- `Trümmer (Plur.)` → Pluraletantum; *die Trümmer, die Trümmer, den Trümmern, der Trümmer*.

Full paradigms for these Kennformen examples (↑344):

| | der Hund Sg | Pl | die Hand Sg | Pl | der Prinz Sg | Pl | Trümmer Pl |
|---|---|---|---|---|---|---|---|
| Nominativ | der Hund | die Hunde | die Hand | die Hände | der Prinz | die Prinzen | die Trümmer |
| Akkusativ | den Hund | die Hunde | die Hand | die Hände | den Prinz**en** | die Prinzen | die Trümmer |
| Dativ | dem Hund(**e**) | den Hunde**n** | der Hand | den Hände**n** | dem Prinz**en** | den Prinzen | den Trümmer**n** |
| Genitiv | des Hund**(e)s** | der Hunde | der Hand | der Hände | des Prinz**en** | der Prinzen | der Trümmer |

More combinations of Singular class and plural type (from the examples in ↑343):

| | das Muster Sg | Pl | der Geist Sg | Pl | das Auto Sg | Pl | der Staat Sg | Pl |
|---|---|---|---|---|---|---|---|---|
| Nominativ | das Muster | die Muster | der Geist | die Geister | das Auto | die Autos | der Staat | die Staaten |
| Akkusativ | das Muster | die Muster | den Geist | die Geister | das Auto | die Autos | den Staat | die Staaten |
| Dativ | dem Muster | den Muster**n** | dem Geist(**e**) | den Geister**n** | dem Auto | den Autos | dem Staat(**e**) | den Staaten |
| Genitiv | des Muster**s** | der Muster | des Geist**es** | der Geister | des Auto**s** | der Autos | des Staat**es** | der Staaten |

(*Muster*: no Dativ-e and only *-s*, because the word ends in unstressed *-er* (↑306, ↑318). *Auto*: only *-s* after a full vowel (↑305). For *Geist*, *Staat* the Duden's table prints *-es*, but by ↑304 the short form is also possible: *des Tages/des Tags*.)

### Flexionsklasse II (stark): Maskulina and Neutra in the Singular

The Normalmuster for Maskulina and Neutra in the Singular (K2). Genitiv *-es* or *-s*, Dativ occasionally *-e* (↑300). Article-less proper names follow class III instead (↑320).

#### Genitiv: long *-es* vs. short *-s* (↑301–306)

The short ending *-s* is the normal case today. What has to be specified is when the long ending *-es* must or may appear (↑301). Two factors interact and may reinforce or oppose each other:
- **Faktor I, Lautform:** *-es* only occurs after certain sound shapes.
- **Faktor II, Stellung im Wortschatz:** *-es* occurs mainly with words of the core vocabulary (Grundwortschatz), not with Fremdwörter.

Decision table, keyed on how the Nominativ Singular ends:

| # | Nom. Sg. ends in | Genitiv | Status / examples |
|---|---|---|---|
| (i) | an **s-sound** (spelled *-s, -ss, -ß, -z, -tz, -x*), native Grundwortschatz word | **-es obligatory** | des Kreises, des Fasses, des Busses, des Geheimnisses, des Fußes, des Kreuzes, des Witzes, des Fuchses (↑302) |
| (i) | s-sound, **Fremdwort with stressed final syllable** | **-es** (Faktor I wins) | des Kompromisses, des Dispenses, des Reflexes, des Paradoxes, des Kommerzes (↑302) |
| (i) | s-sound, **Fremdwort with unstressed final syllable** | **zero ending** in written standard. With stronger integration also *-es*. A foreign plural signals weak integration, an e-plural strong integration. | only zero: des Stimulus (Pl. Stimuli), des Tempus, des Simplex, des Agens, des Zyklus, des Rhythmus. Both: des Atlas/Atlasses, des Bonus/Bonusses, des Index/Indexes, des Rhinozeros/Rhinozerosses. Only *-es*: des Omnibusses (↑302) |
| (ii) | **-sch, -tsch, -st** | *-es* predominates, *-s* also standard, especially with Fremdwörter | des Busches/Buschs, des Kitsches/Kitschs, des Zwistes/Zwists; Fremdwörter: des Finishs/Finishes, des Kontrasts/Kontrastes (↑303) |
| (iii) | **stressed vowel + consonant(s)** (native) | *-es* and *-s* both standard | monosyllabic: des Giftes/Gifts, Tages/Tags, Volkes/Volks, Knopfes/Knopfs, Werkes/Werks, Hemdes/Hemds; polysyllabic: des Erfolges/Erfolgs, Verzichtes/Verzichts, Bedarfes/Bedarfs (↑304) |
| (iii) | stressed vowel + **single consonant, Fremdwort** | practically *-s* only. Long forms are rare (low single-digit %) and usually not listed in dictionaries. | des Resultats (less often -es), Profits, Prinzips, Materials, Inventars, Atoms, Banketts (all: rarely -es), Motivs (less often -es); des Bordells, Reliefs (practically only -s); des Hits, Flops (only -s) (↑304) |
| (iii) | full vowel in the last syllable that does **not carry the main stress**, native word (mostly compounds) | tendency to *-s*, but *-es* is in no way unusual | des Vortrags/Vortrages, Unfalls/Unfalles, Urwalds/Urwaldes, Fahrrads/Fahrrades, Hauptbahnhofs/-hofes, Rechtschreibwörterbuchs/-buches (↑304) |
| (iii) | same, Fremdwort | mostly *-s* only | des Defizits (rarely -es), Festivals, Anoraks, Dativs, Monitors (only -s) (↑304) |
| (iv) | **stressed full vowel**, native word | *-s* normal; *-es* rare, most likely after a diphthong, even rarer after a long vowel; same in compounds | des Baus/Baues, des Heus/Heues; des Strohs/Strohes, des Rehs/Rehes; des Abbaus/Abbaues (↑305) |
| (iv) | any other vowel-final noun, **especially Fremdwörter** | **only -s** | des Zoos, Schahs, Büros, Tabus, Menüs, Komitees, Uhus, Opas, Kontos, Klimas, Kotaus, Akkus, Profis (↑305) |
| (v) | unstressed syllable with rhyme **-el, -en, -end, -em, -er** | **only -s** (long ending excluded) | des Segels, Balkens, Mädchens, Abends, Atems, Musters (↑306) |
| (v) | **-lein, -ling, -ing, -ig** | **only -s** | des Bächleins, Lehrlings, Campings, Essigs, Königs, Käfigs (↑306) |

Gradient within (iii): monosyllables take *-es* more than disyllables stressed on the first syllable; disyllables with final stress are in between. Corpus data (2007): *Triebes* 92 % / *Triebs* 8 %; *Betriebes* 50 / *Betriebs* 50; *Antriebes* 20 / *Antriebs* 80; *Wurfes* 83 / *Wurfs* 17; *Entwurfes* 30 / *Entwurfs* 70; *Vorwurfes* 13 / *Vorwurfs* 87 (↑304). Finer rules are hard to give. *Sturmes : Sturms* is about 1 : 2, *Lärmes : Lärms* more than 1 : 10. Faktor II does not always hold either: *Konfliktes* makes up a third of the occurrences, *Konzeptes/Konzepts* and *Infarktes/Infarkts* are about equal, and *Kultes* is twice as frequent as *Kults* (↑304). **For exercises: in category (iii), both forms are correct.**

Non-standard or deviant spellings and forms:
- Apostrophe or *-s* written after an unstressed s-final Fremdwort: *\*des Zirkus’*, *\*des Radius’*, *\*des Indexs* are not standard. The standard form is the zero form *des Zirkus, des Radius* (↑302).
- *\*des Seees*, *\*des Kniees* (long ending after spelled *-ee/-ie*) occur but are deviant spellings (↑305).
- *des Königes*, *des Käfiges*: occasional, archaizing (19th-century literary style) (↑306). Elsewhere the Duden lists *des König(e)s → dem König(e)* as the literary pattern (↑317).

Special cases:
- *Gott* as an article-less proper name: **only** *Gottes* (*Gottes Werke, vor dem Angesicht Gottes*). As an appellative with article: *des Gottes*, less often *des Gotts*; likewise *des Abgottes/Abgotts* (↑324).
- *Kredit*: *der Kre'dit* ›Darlehen‹ → *des Kredit(e)s*, but *das 'Kredit* ›Haben‹ → *des Kredits* (↑345). Stress decides, as in (iii).

#### Wegfall der Genitivendung (↑307–316)

After Artikelwörter with Genitiv-s (*des, dieses, eines, jedes*) the noun's Genitiv-s is often left out (Unterlassung der Kasusflexion). This belongs to the tendency towards **Monoflexion**: a feature is expressed only once in the phrase (↑307, ↑1517, ↑1534). In the standard language this is only **partly accepted**. Acceptance by noun type:

**1. Eigennamen with an article (↑308–310).** Proper names are of two kinds: names that always take an article (*fester Artikelgebrauch*: rivers, mountains, etc.) and names that take one only in certain constructions (*sekundärer Artikelgebrauch*: persons, cities, countries) (↑308; ↑396–400).

- Names with a fixed article follow the Normalmuster (↑309):
  - Feminina: endungslos. *die Mosel → der Mosel; der Unstrut, der Donau, der Weser*.
  - Maskulina/Neutra: mostly short *-s*. Zero forms are "no longer considered wrong", especially with foreign names. *des Neckars* (unusual: *des Neckares*; rarer: *des Neckar*); *des Tibers* (rarer: *des Tiber*).
  - Long *-es* as a variant with a few very familiar names: *des Rheines* (more frequent: *des Rheins*; not very usual: *des Rhein*); *des Niles* (more frequent: *des Nils*; rarer: *des Nil*). [The Duden prints "des Niles (häufiger: des Niles …)", apparently a misprint for *des Nils*.]
  - Foreign names: *des Mississippi(s)*, *des Jangtsekiang(s)*, *des Ob(s)*.
  - Polysyllabic names ending in an unstressed syllable with an s-sound: **only zero**. *des Amazonas, des Ganges* (nur so).
  - Transparent compounds inflect like appellatives (choice of *-es/-s*), but zero forms also occur: *des Vogtlandes / des Vogtlands / des Vogtland*; *des Feldberges / des Feldbergs / des Feldberg*.
- Names normally used without an article that get one in certain uses (*die kluge Anna, unser Norbert Flum, das alte Rom*) switch to the Normalmuster, with a strong tendency towards no ending at all (↑310, ↑322):
  - **Female personal names: always endungslos** (class I): *die Verehrung der heiligen Anna; die Politik der weitsichtigen Katharina; einer gewissen Maria Soundso*.
  - **Male personal names: today mostly endungslos; *-s* cannot be called wrong; *-es* is unusual.** *die Werke des jungen Dürer; die Rolle des Lohengrin; die Taten des grausamen Nero; die Streiche unseres Stefan; des kleinen Daniel / des kleinen Daniels; des kleinen Stefan / Stefans; »Die Leiden des jungen Werthers«* (Goethe removed the *-s* in the 2nd edition); *der Vortrag unseres Norbert Flum; das Schreiben eines gewissen Joachim Zehnder*.
  - **Geographical names: with or without ending.** *des alten Europa / Europas; des alten Rom / Roms*.
- A personal name that has become an appellative normally takes *-s*: *des Nestors, des Nimrods, des Fleißigen Lieschens, des Dobermanns*. Product names are an exception (see 2) (↑310).

**2. Eigennamenähnliche Appellative: with and without *-s* both standard (↑311).**
- Month names: *des Januar(s), des Juli(s), des November(s), des März / des Märzes*. Archaic weak form (class IV), today only a stylistic device: *des Märzen* (↑311). From ↑345: *des Mai / des Mai(e)s* (archaic *Maien*), *des März / des Märzes* (archaic *Märzen*).
- Weekdays: *des Dienstag(e)s / des Dienstag; des Mittwoch(e)s / des Mittwoch*.
- Art periods: *des Barock(s), des Jugendstil(s)*; *des Fin de Siècle* only endungslos.
- Product names (↑227): *des Aspirin(s), eines Macintosh(s)*. From personal names: *des Duden(s), des Baedeker(s), des Zeppelin(s), des Diesel(s), des Opel(s)*; *des Mercedes* only endungslos. Multi-part: *des Opel(s) Astra* or, like a compound, *des Opel Astras*; *des Dell 3007WFP* (probably only so).

**3. Ordinary appellatives (↑312–313).**
- (i) **Dropping the Genitiv-s is not standard.** Only forms with *-s* are correct: *\*des Betrieb, \*des Konzert, \*des Protest* → *des Betrieb(e)s, des Konzert(e)s, des Protest(e)s* (↑312).
- (ii) Nouns ending in *-en*: forms like *\*des Rahmen, \*des Namen* are non-standard. Either the *-s* was simply dropped, or the noun was confused with the weak pattern (where *des Boten, des Zeugen* are correct) (↑312; ↑337).
- (iii) Fusion of the stem's final s-sound with *-s*. Standard: Fremdwörter in unstressed *-us* (*des Zirkus, des Radius*; ↑302) and *des Fels* (↑339). **Not standard**: *\*des Kompass, \*des Geheimnis*, and with an apostrophe *\*des Kompass’, \*des Geheimnis’* (↑312).
- (iv) **Paarformeln** (fixed word pairs): often only the second noun gets *-s*, but both nouns may also be inflected. *ein Stück eigenen Grund und Bodens / des Grundes und Bodens; die Dichter des Sturm und Drangs / des Sturms und Drangs; seines Fleisch und Blutes; des Freund und Helfers* (↑313).
- (v) **Multi-part fixed expressions where the noun core comes first** (including determinative appositions ↑1563): *-s* may be dropped in the standard language. *des Vitamin(s) C, des Partizip(s) Perfekt, des Ligamentum(s) cruciatum anterius, eines neuen Auditorium(s) maximum*; *des Fin de Siècle* only zero (↑313).
- (vi) **Words with a quotation character** (from foreign languages or dialects): *-s* may be dropped. *des Aggiornamento(s), des Entrecote(s), des Prozedere(s), des Impeachment(s), des Schümli(s)* (↑313).

**4. Substantivierungen by conversion from uninflected words or pronoun forms (↑314).** Only the short *-s*, and partly no ending at all:
- Colour names: *des Grüns, des Rots, des Blaus, des Olivs, des Rosas*.
- Language names: *des Deutsch(s), des Englisch(s), des Sanskrit(s), des Hindi(s)*.
- Others: *des Wenn(s), des Gestern(s)*.
- Occasional and quotation substantivizations (↑1218): *des Hier und Jetzt; des Hiers; des Gesterns / des Gestern; des Heute; seines Gegenüber / meines Gegenübers; des Ich / des Ichs; des vertraulichen Dus / des vertraulichen Du*.
- Quoted single letters: *des langen i / des langen Is; eines U; eines Vs*.
- (Substantivized adjectives inflect like adjectives. They never take the s-Genitiv: *des Betriebs als \*Ganzes* is ungrammatical, use *als eines Ganzen* (↑1535). See the Adjektiv section.)

**5. Kurzwörter and abbreviations (↑315).**
- Clipped words (Kurzwörter) inflect like ordinary words: *des Treffs, des Ufos, des Profis*.
- Initialkurzwörter (letter abbreviations): the ending is mostly dropped. *des PC / des PCs* [pe:ˈtse:s], *des EKG / des EKGs*.
- Written abbreviations: no ending. *des 15. Jh.* (read: *des 15. Jahrhunderts*).
- But article-less abbreviated personal names follow class III: *M.s Komplize, Michael B.s Lieferwagen*.

**6. Apparent loss: there is no Genitiv at all (↑316).** Often caused by the Genitivregel (↑1534; below). Here the noun is in another case, so no Genitiv-s is expected:
- Dativ instead of Genitiv after prepositions: *mittels Draht, mangels Treibstoff, wegen Unfall*.
- Akkusativ instead of Genitiv with verbs: *mehr Licht bedürfen*.
- Nominativ in loose appositions (↑1553): *das Büro Dieter Menzels, Leiter der Finanzabteilung*.
- Nominativ in partitive attributes (↑1556): *zwei Teelöffel Zucker, eine Flasche Rotwein, zwei Meter Stoff*. This holds even when the measure noun itself is Genitiv (↑1560): *der Preis eines Pfundes Fleisch, die Wirkung eines Tropfens Öl*.

#### Das Dativ-e (↑317–319)

Nouns of class II can still take *-e* in the Dativ Singular. **The Dativ-e is always optional** (↑317). Whether it appears depends on:
- **Faktor I, Stellung im Wortschatz:** mainly core-vocabulary words (Ia) and fixed phrases (Ib).
- **Faktor II, Stilebene:** mainly in texts that imitate traditional literary language, which itself never used it strictly.
- **Faktor III, Lautform:** only nouns that can or must take the long Genitiv *-es* (↑301–306). *der Kreis → des Kreises → dem Kreis(e); der Wald → des Wald(e)s → im Wald(e); der Eingang → des Eingang(e)s → dem Eingang(e); der König → des König(e)s → dem König(e)*.
- **Faktor IV, Syntax:** only if a declined word (Artikel, Adjektiv) precedes the noun (↑319).

In today's standard language (outside literary style) only Faktor Ib matters. The Dativ-e is found almost only in **fixed phrases**, and there, against Faktor IV, also without an article (↑317):
- With article: *im Grunde genommen* (only with *-e*); *im Stande sein / imstande sein* (almost only with *-e*); *im Fall(e), dass …; im Sinn(e) von …; im Lauf(e) des Tages; im Schutz(e) der Nacht*.
- Without article: *zu Hause, nach Hause; bei Tage* (but the Paarformel *bei Tag und Nacht*); *bei Lichte besehen; zu Felde ziehen; zu Kreuze kriechen; zu Leibe rücken; zu Werke gehen; zu Rande / zurande kommen; zu Tage / zutage treten*. From ↑1532: *mir stehen die Haare zu Berge*.

Exclusions:
- Faktor III: no Dativ-e on nouns that, for phonological reasons, take only *-s*. *dem Engel, dem Bächlein, dem Feigling, dem Album, dem Autor* (↑318).
- Fremdwörter: rarer, especially those that almost only take *-s*. Attested: *mit dem Resultate*. But hardly: *mit einem großen ?Defizite; in unserem ?Biotope; in diesem ?Konflikte* (↑318).
- Faktor IV: without an Artikel or Adjektiv, outside fixed phrases, the noun takes no case ending (↑319, ↑1530, ↑1532). *eine Wand aus Holz (\*aus Holze); von Kopf bis Fuß (\*von Kopfe bis Fuße); von Hass (\*von Hasse) getrieben*.
- From the Kongruenz chapter (↑1532): *aus [Holz]* but *aus [hartem Holz] / aus [hartem Holze]*; *aus [[Graf Draculas] Schloss]* (a preceding Genitiv name does not license the ending), but *aus [[Graf Draculas] altem Schloss] / [… altem Schlosse]*.

Optional *-e* pairs attested: *in diesem Kreis(e)*, *aus dem Wald(e)*, *am Eingang(e) des Tales*, *vor dem König(e)* (↑318).

### Flexionsklasse III: article-less Eigennamen (↑320–327)

| | Anna | Iris | Basel | Karl |
|---|---|---|---|---|
| Nominativ | Anna | Iris | Basel | Karl |
| Akkusativ | Anna | Iris | Basel | Karl |
| Dativ | Anna | Iris | Basel | Karl |
| Genitiv | Anna**s** | Iris**’** | Basel**s** | Karl**s** |

Properties (↑320):
- Only for proper names (↑396) **in the Singular and without any Artikelwort**. Once an Artikelwort is added, the name switches pattern (↑310, ↑322; see above).
- Only the Genitiv has an ending; Dativ and Akkusativ are endungslos. In the Genitiv only the short **-s** occurs: *Karl → Karls; Jim Knopf → Jim Knopfs*. A name already ending in *-e* just adds *-s*: *Helenes, Udo Junges* (versus *Helens, Udo Jungs*) (↑323).
- Applies to personal names (*Sergios und Annas Meinung; Goethes Gedichte; die Niederlage Hannibals*), geographical names (*Lübecks …; der höchste Berg Australiens*) and company names (*Apples neueste Notebooks; IBMs Gewinn*), regardless of gender.
- Colloquially, some kinship terms are treated as article-less names: *Vaters Ratschläge, Mutters Ratschläge, Onkels Hund, Tantes Katze* (↑321, ↑397).
- **Multi-part names: only the core (the last name) gets *-s*.** *die Kantaten Johann Sebastian Bachs; Gemüsehändler Truongs frische Früchte; Monika von Aarburgs Wandarbeit; die Konversion Johann Friedrichs von Hannover; die Sommerresidenz Augusts des Starken*. Details, including titles and job titles and *Herr*, in ↑1566–1576 (↑321).
- **Names ending in an s-sound** (spelled *-s, -ss, -ß, -z, -tz, -x*): the ending fuses with the final sound. In written standard German this is shown by an **apostrophe**. Such forms are almost only used as prenominal Genitiv attributes: *Fritz’ Hut, Demosthenes’ Reden, Paracelsus’ Schriften, Perikles’ Tod, Horaz’ Satiren, Onassis’ Jachten* (↑323). Because this is felt to be unclear, alternatives are used (↑323):
  - (a) *von*-phrase, the most common: *der Hut von Fritz, die Schriften von Paracelsus*.
  - (b) Artikel + endungsloser Name, in the standard only usual with historical names: *die Reden des Demosthenes*.
  - (c) A different form of the name (historical names only; archaic): *Priams Feste* for *Priamos’ Feste*.
  - (d) The ending **-ens**, almost only with personal names whose Nominativ is monosyllabic or ends in a stressed syllable: *Marxens Werk, Horazens Dichtkunst, Lutzens Worte, Maxens Hände*.
  - (e) Dativ + possessive Artikelwort, spoken language only: *dem Fritz sein Hut*.
- Names ending in a **sch-sound do not fuse**: *Harnischs Handbuch, das Ausscheiden Androschs* (↑323).
- **Religious Latin/Greek case forms**, still in use: *Jesu, Christi, Mariä* (*der Missionsauftrag Jesu, Christi Himmelfahrt, Mariä Empfängnis*). Archaic: *für Jesum, in Christo* (↑324).
- *Gott* as an article-less name: only *Gottes* (↑324; see class II).
- **Paarformeln of names**: sometimes only the second name gets *-s*: *Hänsel und Gretels Heimwegspur; der Sündenfall Adam und Evas*. Both inflected is also found: *Hänsels und Gretels Eltern; Adams und Evas* (↑326).
- **Old Dativ/Akkusativ ending *-en/-n*** (older German, still regional): *mit Gellerten, gegen Menzeln, heim zu Muttern*. Not standard today. The Genitiv-s is the only case ending of class III (↑327).

#### Article-less names and the Genitivregel (↑325, ↑1538–1539)

Article-less proper names are **exempt from the Genitivregel**. They can be Genitiv with no adjectival word, as prenominal or postnominal Genitiv attributes and as Genitiv objects (↑325, ↑1538): *David Coulthards Situation; die Tempel Ägyptens; Das ist Karins Zimmer; Die Universität gedenkt Johann Friedrichs; Rom bemächtigte sich Ägyptens; Otto wohnt außerhalb Wiesbadens*.

Restrictions:
- **In appositions** to a Genitiv noun, the name always appears in the **Nominativ** (↑325, ↑1538; ↑1553): *seines ärgsten Konkurrenten, David Coulthard; das Zimmer der jüngsten Tochter, Karin; ihres Gründers, Johann Friedrich; außerhalb der Landeshauptstadt, Wiesbaden*.
- **After prepositions** the Genitiv of *personal* names has become rare; the Dativ (endungslos) is used. *wegen ?Annas* → *wegen Anna; wegen Frankreich und Deutschland; seitens Merkels / seitens Merkel; wegen ?Julias / wegen Julia*. When *wegen* is postposed, only the Genitiv is possible: *Annas wegen, Julias wegen* (↑325, ↑1538).
- **[[Genitiv name] + Genitiv noun] is avoided** when the whole phrase is a Genitiv attribute: *?der Vorschlag Ottos jüngsten Bruders* → *der Vorschlag von Ottos jüngstem Bruder* / *des jüngsten Bruders von Otto*; *?das Ansehen Deutschlands führender Politiker* → *von Deutschlands führenden Politikern*. With Genitiv objects and after prepositions the tendency is weaker: *gedachte Bürgermeister Epprechts verstorbenen Bruders*; *während Monikas letzten Auslandsaufenthalts / während Monikas letztem Auslandsaufenthalt* (↑1539).

### Flexionsklasse IV (schwach): the weak Maskulina (n-Deklination) (↑328–336)

Ending **-en or -n in every case except the Nominativ Singular** (↑328). Only part of the Maskulina follow this pattern today. Membership depends on formal and semantic features, usually several together. The rules (i)–(iv) below overlap. Rule (i) has the widest coverage; rule (ii) is the most reliable (↑328).

| | der Prinz Sg | Pl | der Zeuge Sg | Pl | der Herr Sg | Pl | der Bauer Sg | Pl |
|---|---|---|---|---|---|---|---|---|
| Nominativ | der Prinz | die Prinzen | der Zeuge | die Zeugen | der Herr | die Herren | der Bauer | die Bauern |
| Akkusativ | den Prinz**en** | die Prinzen | den Zeuge**n** | die Zeugen | den Herr**n** | die Herren | den Bauer**n** / den Bauer | die Bauern |
| Dativ | dem Prinz**en** | den Prinzen | dem Zeuge**n** | den Zeugen | dem Herr**n** | den Herren | dem Bauer**n** / dem Bauer | den Bauern |
| Genitiv | des Prinz**en** | der Prinzen | des Zeuge**n** | der Zeugen | des Herr**n** | der Herren | des Bauer**n** / (rarer) des Bauer**s** | der Bauern |

(↑329, ↑330, ↑345. The plural columns of *Herr* follow class V: *Herren* ends in *-en*, so there is no extra Dativ-Plural-n.)

**Choice between -en and -n:** the Singular ending is the same as the plural ending (↑329: the noun gets "*diese Endung*", i.e. its plural ending, also in Akk/Dat/Gen Sg). In the Duden's examples this is *-n* after *-e* and unstressed *-er/-ar* (*Zeugen, Bayern, Bauern, Nachbarn*) and *-en* otherwise (*Prinzen, Bären, Studenten*); this generalization is drawn from the examples, the plural rules themselves are in Substantiv I. The only exception is ***Herr***: plural *-en* (*die Herren*) but Singular *-n* (*des/dem/den Herrn*) (↑329).

#### Membership rules

**(i) Maskulinum + belebt + Plural in *-en/-n* → schwach** (Regel K4; ↑329). Living beings are persons or animals. The rule presupposes that the plural is known (plural: Substantiv I).
- *der Prinz → die Prinzen → des Prinzen; der Vagabund → des Vagabunden; der Bär → die Bären → des Bären*.
- Exceptions:
  - Nouns in **unstressed -er** do not consistently follow the rule: *der Bayer → des Bayern* (weak); *der Bauer → des Bauern / (rarer) des Bauers*, *dem/den Bauern / Bauer*; *der Vetter → die Vettern* but *des Vetters, dem/den Vetter* (strong in the Singular).
  - Nouns in **unstressed -or** (↑288) are **strong only** in the Singular, although their plural is *-en*: *der ˈAutor → die Auˈtoren → des ˈAutors, dem/den ˈAutor; der Diˈrektor → des Diˈrektors*. The same holds for things: *der Akkumuˈlator → des Akkumuˈlators*.
  - Individual cases, strong in the Singular: *der Konsul → die Konsuln → des Konsuls; der Dämon → die Dämonen → des Dämons*.
  - **Monosyllables** tend towards strong case inflection and, more hesitantly, towards an e-plural: *der Protz → des Protzen / des Protzes; die Protzen / Protze* (↑329, ↑345).

**(ii) Maskulinum + belebt + Nominativ Singular in -e → schwach** (↑330). These nouns always have an *-en* plural (Pluralregel Z1, ↑280). They are the **core** of the weak class and the only group that is truly stable (↑333): *der Zeuge → des Zeugen; der Pate, Psychologe, Pädagoge, Rabe, Löwe, Schimpanse → des Paten, …*. Inanimate Maskulina in *-e* (*Buchstabe, Haufe(n)*) are mixed; see below (↑337–340).

**(iii) Foreign word endings → schwach**, fairly consistently with **person nouns** (↑331). All are also covered by rule (i); those in *-loge, -agoge* also by rule (ii):

| Ending | Examples (Gen. Sg.) |
|---|---|
| -and | des Doktoranden, des Konfirmanden |
| -ant, -ent | des Demonstranten, des Musikanten; des Absolventen, des Studenten |
| -ist, -ast | des Artisten, des Touristen; des Fantasten, des Gymnasiasten |
| -at, -et, -it, -ot | des Kandidaten, des Soldaten; des Athleten, des Poeten, des Propheten; des Banditen, des Konvertiten; des Idioten, des Patrioten |
| -nom | des Agronomen, des Astronomen |
| -loge, -agoge | des Psychologen, des Biologen; des Pädagogen, des Demagogen |

Exception: *der Leutnant → des Leutnants*, because its plural is *die Leutnants* (↑331).

**(iv) The same foreign endings on thing nouns (Sachbezeichnungen)** (↑332): here there is a strong tendency to class II (stark) and, in parallel, to the e-plural.
- Still weak: *der Sextant → des Sextanten; der Quotient → des Quotienten; der Automat → des Automaten; der Planet → des Planeten*.
- Weak with an accepted strong variant: *der Magnet → des Magneten / des Magnets; der Stalaktit → des Stalaktiten / des Stalaktits*.
- Only strong: *der Apparat → des Apparat(e)s*.

#### Loss of -en through change of class (↑333–334)

There is a tendency to give up weak inflection and inflect these nouns like ordinary Maskulina (class II). In Dativ and Akkusativ this means **no ending**; in the Genitiv, *-s*. Only the *-e* nouns of rule (ii) are really stable (↑333).
- **Not standard** (standard is weak): *dem \*Elefant, des \*Helds, einen \*Held, dem \*Automat, des \*Automats, diesen \*Narr* → *dem Elefanten, des Helden, einen Helden, dem/des Automaten, diesen Narren* (↑333). From ↑1530: *Die Prinzessin küsste den \*Prinz* (standard: *den Prinzen*).
- **Accepted** in part (↑332, ↑345): *der Magnet → des Magnets / Magneten, dem Magneten / Magnet, den Magneten / Magnet* (plural *Magneten / Magnete*). From ↑1530: *mit einem Magnet* (next to *mit einem Magneten*).
- The **opposite tendency** (strong nouns inflected weak) exists with some person nouns, especially those in *-or*. **Not standard** (standard is strong): *des \*Zwergen, dem \*Zwergen, einen \*Zwergen; des \*Autoren, dem \*Autoren, einen \*Autoren* (↑334).
- *des Bär*, *dem/den Mensch* after an article are not discussed explicitly, but they are exactly this non-standard class change (*des Bären* and *des Menschen* are the only forms listed for the animate nouns, ↑329, ↑345). *Mensch* without an article falls under syntactic loss (below): *zwischen Bär und Mensch; eine Seele von Mensch*.

#### Syntactically conditioned loss of -en (↑335, ↑1530–1531)

This is a different phenomenon from class change (it is a case of *Unterlassung der Kasusflexion*). The governing tendency, from Formregel 3 of the Wortgruppenflexion (↑1518, ↑1530):

> **If neither an Artikel(wort) nor an Adjektiv precedes the noun, the noun tends to carry no case ending.**

The noun is then the *Hauptmerkmalträger* of the phrase. This is the case when it has no Artikelwort or Adjektiv, or when the preceding words cannot be Hauptmerkmalträger. Examples are a prenominal Genitiv (*Müllers*, *Barbaras*) or an uninflected adjective (*lila*): *[Barbaras lila Kleid]* (↑1531; ↑1518 Zuweisungsregeln A, B). Weak nouns already follow this rule widely. It is especially strong where *-en* could be misread as a plural (*Firma X sucht Laboranten* — one or several?) (↑335, ↑1531):

| no Artikel / Adjektiv → no ending | with Artikel / Adjektiv → ending |
|---|---|
| ohne [Dirigent] | ohne [eigenen Dirigenten] |
| mit [Müllers Assistent Stephan Suschke] | mit [seinem Assistenten Dr. Heinz Falk] |
| zwischen [Arzt] und [Patient] | zwischen [dem Arzt] und [seinem Patienten] |
| geben Sie [Name] und [Adresse] an | geben Sie [den Namen] und [die Adresse] an |
| mit [Herz] und [Verstand] | mit [dem Herzen] und [dem Verstand] |
| Herbert Zörbel, [Architekt des neuen Museums] | Herbert Zörbel, [dem Architekten des neuen Museums] |
| Als [Laborant] fiel ihm … auf | Als [erfahrenem Laboranten] fiel ihm … auf |

Typical contexts (↑335, ↑1531):
- Headlines: *Förderpreis für Student der Bauhaus-Universität; DAAD-Preis für Student aus China; Erzieherin für Prinz und Prinzessin*.
- Coordinations and contrasts: *Nutzen für Student und Unternehmen; zwischen Bär und Mensch; von Arzt zu Arzt, von Psychologe zu Beratungsstelle*.

Where both forms occur in the standard language:
- ***als*-phrases (Konjunktionalphrasen)** referring to a following Dativ or Akkusativ object: *-en* is still very frequent, but the uninflected form also occurs. *ihn als Helden / als Held; ihn als Zeugen / als Zeuge zulassen; als Präsidenten anerkannt; als Psychologen / als Psychologe*. If the *als*-phrase comes first, the uninflected form is preferred (*Als Doktorand ist ihm …; Als Psychologe interessieren mich …*), but with *Held, Zeuge* the inflected form is still frequent (*Als Zeugen präsentieren die Farmer …; Als Helden kann man …*). With an adjective, always inflected: *als »erfahrenen Diplomaten«* (↑1531; ↑335). For reference to Genitiv attributes see ↑1549.
- **Explicative *von*-attributes** (↑1280): if the head noun is Nominativ, no ending (*ein armer Teufel von Theaterintendant; eine Seele von Mensch*). If it is Akkusativ or Dativ, usage varies: *welche Art von Held; aus einer Seele von Mensch* vs. *einen Dummkopf von Polizisten; eine Art von Propheten; diesen Hohlkopf von Prinzen; deinem dummen Teufel von Neffen*; *mit diesem Dummkopf von Assistent(en)* (↑335, ↑1531).
- **Fixed phrases** keep *-en*: *per Eilboten / per Eilbote* (variable); *sich etwas zu Herzen nehmen* (only with ending); even with a Femininum, where the ending is otherwise dead: *auf Erden* (↑1531).
- ***Herr* is normally inflected even without an article** (↑335, ↑1531; details ↑1568–1573): *für Herrn Seddik, zwischen Herrn und Frau Heininger, ein Anruf für Herrn Müller, für Herrn Ministerpräsident(en) Meier*. Uninflected forms also occur: *zwischen Herr und Frau Dörr* (Fontane); *für Herr Faller*. *Freiherr* is mostly inflected too (*für Freiherrn von Knigge*; also *für Freiherr von Lepel*). Other compounds in *-herr* vary: *zwischen Bauherr / Bauherrn und Architektenteam; zwischen Grundherr / Grundherrn und …* (↑335).

**Zitatsubstantivierung** (↑336): a quoted noun keeps the form in which it is quoted and is not adapted to the sentence: *Dirigenten ist der Genitiv von Dirigent.*

### Mixed strong/weak inflection: Name, Glaube, Buchstabe, Herz (↑337–340)

A small group of nouns varies between class II and class IV. Paradigm (the parentheses in column IV are the Duden's) (↑337):

| | II (stark), Nom. in *-en* | IV (schwach), Nom. in *-e* |
|---|---|---|
| Nominativ | der Haufen | der Haufe |
| Akkusativ | den Haufen | den Haufe**n** |
| Dativ | dem Haufen | dem Haufe**n** |
| Genitiv | des Haufen**s** | (des Haufe**ns**) |

Inflected the same way: *der Gedanke(n), der Glaube(n), der Friede(n), der Name(n), der Same(n), der Funke(n), der Wille(n)*; derivatives *der Aberglaube(n), der Unwille(n)* (↑337).

- In Akkusativ and Dativ the two patterns cannot be told apart: *den/dem Namen*.
- The Genitiv *-ens* historically belongs to the *-en* Nominativ (*des Haufen-s*). It has been reanalysed as an ending *-ens* (*des Hauf-ens*), so it also appears on *Herz* (no *-en* Nominativ) and on article-less names (*Marxens*, ↑323). A pure class-IV Genitiv in *-en* would be *des \*Haufen*; it exists only for *Buchstabe* (*des Buchstaben*). This instability is probably why the Genitiv-s is dropped especially often with *Balken, Rahmen* (↑307, ↑312) (↑337).
- The class-IV pattern with Nominativ *-e* is the older one. Variants of the Nominativ Singular, with the Duden's highlighted (standard prevailing) form in bold (↑337):

| Nominativ auf -e | Nominativ auf -en | Genitiv (↑345) |
|---|---|---|
| **der Buchstabe** (nur so) | – | des Buchstabens (Buchstaben) |
| der Friede | **der Frieden** | des Friedens |
| **der Funke** | **der Funken** | des Funkens |
| **der Gedanke** | der Gedanken | des Gedankens |
| der Gefalle (veraltet) | **der Gefallen** | des Gefallens |
| **der Glaube** | der Glauben | des Glaubens |
| der Haufe | **der Haufen** | des Haufens |
| **der Name** | der Namen | des Namens |
| der Same (veraltend) | **der Samen** | des Samens |
| der Schade (veraltet) | **der Schaden** | des Schadens |
| **der Wille** | der Willen | des Willens |

Full paradigm of the core type:

| | der Name Sg | Pl | der Glaube Sg | der Funke Sg | Pl |
|---|---|---|---|---|---|
| Nominativ | der Name (also: der Namen) | die Namen | der Glaube (also: der Glauben) | der Funke / der Funken | die Funken |
| Akkusativ | den Name**n** | die Namen | den Glaube**n** | den Funke**n** | die Funken |
| Dativ | dem Name**n** | den Namen | dem Glaube**n** | dem Funke**n** | den Funken |
| Genitiv | des Name**ns** | der Namen | des Glaube**ns** | des Funke**ns** | der Funken |

(*Glaube, Wille, Friede* have no plural: "–" in ↑345.)

**Without Artikel or Adjektiv**, the *-e* form appears in Akkusativ/Dativ too, following the syntactic rule above. The *-en* forms that occur next to it may be either inflected forms or the *-en* Nominativ variant, so both are correct (↑338): *geben Sie Name / Namen und Adresse an; Buchstabe um Buchstabe / Buchstaben um Buchstaben; zwischen Glaube und Aberglaube / Glauben und Aberglauben; ohne Wille / Willen zum Kompromiss*.

**Variants used for meaning differences** (↑339, ↑345):

| Lemma, meaning | Gen. Sg. | Dat./Akk. Sg. | Nom. Pl. |
|---|---|---|---|
| der Fels ›Gestein‹ | des Fels / des Felses (↑312) | dem/den Fels | die Felsen |
| der Fels ›Felsblock‹ (gehoben) | des Felsen(s) (↑345: des Felsens) | dem/den Felsen | die Felsen |
| der Felsen ›Felsblock‹ | des Felsens | dem/den Felsen | die Felsen |
| der Drache ›Fabeltier‹ | des Drachen | dem/den Drachen | die Drachen |
| der Drachen ›Schimpfwort; Fluggerät‹ | des Drachens | dem/den Drachen | die Drachen |

Usage of *Drache/Drachen* is not stable. Deviations from the dictionary forms are not rare (↑339). Attested: *auf diesem Felsen, am Fuße des Felsen*.

**Einzelfälle** (↑340):

| | der Buchstabe | das Herz |
|---|---|---|
| Nominativ | der Buchstabe | das Herz |
| Akkusativ | den Buchstabe**n** | das Herz |
| Dativ | dem Buchstabe**n** | dem Herz**en** / dem Herz |
| Genitiv | des Buchstabe**n(s)** | des Herz**ens** / des Herz**es** |

- *Buchstabe*: Genitiv *des Buchstabens*, rarer *des Buchstaben* (↑345 gives *des Buchstabens (Buchstaben)*). Plural *die Buchstaben*.
- *Herz* is a Neutrum with partly weak forms:
  - In the **figurative sense** only *-ens / -en*: *Sache des Herzens; mit dem Herzen dabei; am Herzen liegen; vom Herzen gefallen*.
  - Without Artikel/Adjektiv the Dativ is mostly endungslos: *mit Herz und Seele; zwischen Herz und Verstand; in jedermanns Herz*. Fixed phrases are the exception: *zu Herzen gehen, von Herzen kommen*.
  - In the **medical sense** strong (class II) forms are frequent, even after Artikelwörter and Adjektive: *die Pumpfunktion des Herzes; des Kunstherzes; Eingriffe am Herz; mit dem Kunstherz*.

### Flexionsklasse V: the Plural and the Dativ-Plural-n (↑341–342)

In the Plural only the Dativ has its own ending. Rule (↑341):

> **The Dativ-Plural-n appears on nouns whose Nominativ Plural ends in unstressed -e, -el or -er.** All other plurals have one form for all four cases.

| Nom. Pl. | Dat. Pl. | |
|---|---|---|
| die Tag-e | den Tag-e-**n** | Nom. Pl. in *-e* |
| die Mäus-e | den Mäus-e-**n** | |
| die Gebirge | den Gebirge-**n** | |
| die Segel | den Segel-**n** | Nom. Pl. in *-el* |
| die Geist-er | den Geist-er-**n** | Nom. Pl. in *-er* |
| die Muster | den Muster-**n** | |
| die Gärten | den Gärten | Nom. Pl. in *-en*: no *-n* added |
| die Autos | den Autos | *-s* plural: no *-n* |
| die Visa | den Visa | foreign plural: no *-n* |

- **The Dativ-Plural-n is obligatory in the standard language even without an Artikel or Adjektiv** (↑342, ↑1533). Unlike *-en* and the Dativ-e, the plural *-n* has not given way to Formregel 3: *bei der Zubereitung von Fischen; Brunch mit Eiern, Pfannkuchen, …; [Kindern] schmeckt Grießbrei nicht; Eis mit [Früchten]; [Europas Wäldern] drohen neue Gefahren* (a prenominal Genitiv does not license dropping it).
- **Not standard:** *was uns als \*[Kinder] passiert; \*[Sachsens Wälder] droht Kahlschlag; Ofenschlupfer mit \*[Früchte] und Mandeln* (↑1533).
- **Measure and quantity nouns** in *-el, -er* (Maskulinum/Neutrum): it is unclear whether a Singular form (↑270) or an endungslos plural is meant, so the Dativ-Plural-n is **optional** (↑342): *mit zehn Liter / Litern Wasser; in drei Meter / Metern Höhe; in zwei Drittel / Dritteln der Proben*. Also in the Kongruenz chapter: *in dreißig Meter / Metern Höhe* (↑1533).
- **The counted/measured noun in a measure construction** (partitive Apposition, ↑1557, ↑1559–1560) can also drop the Dativ-Plural-n (↑342, ↑1533):
  - *mit einem Dutzend Bücher / Büchern; mit einer Schachtel Streichhölzer / Streichhölzern; mit einem Korb Äpfel / Äpfeln*.
  - Extended use: *mit einem Korb frische Früchte / frischen Früchten*, or Genitiv *frischer Früchte*.
- **Individual cases** (↑1533):
  - *aus aller Herren Länder(n)*: the form without *-n* is by far the more common one.
  - After the preposition ***ab*** the uninflected form is accepted: *ab drei Monate / ab drei Monaten*, but with an article only *ab den nächsten drei Monaten*. For *unter, über, bis zu* see ↑922.

### Summary: Unterlassung der Kasusflexion (Kongruenz chapter, ↑1530)

The Kongruenz chapter (§2.4) names three possible reasons when a noun lacks an expected case ending:

| Reason | Accepted example | Not accepted example |
|---|---|---|
| Lexical: change of Flexionsklasse, e.g. weak → strong (↑333) | mit einem Magnet (neben: Magneten) | Die Prinzessin küsste den \*Prinz (statt: Prinzen) |
| Syntactic: Monoflexion (case shown only once in the NP; ↑1517, ↑307–314) | aus der Blütezeit des Barock (neben: Barocks) | die Höhe des \*Pfosten (statt: Pfostens) |
| Syntactic: noun is Hauptmerkmalträger (no Artikel/Adjektiv before it; ↑1518 Formregel 3) | betrachteten den Feuerwehrmann als Held (neben: als Helden) | Dieses Essen schmeckt \*Kinder (statt: Kindern) |

Status of Formregel 3 by ending (↑1531–1533):
- (i) weak *-en/-n*: usually dropped. Exceptions: *als*-phrases, fixed phrases, *Herr*, variable *von*-explicatives.
- (ii) Dativ-e: dropped, except in fixed phrases.
- (iii) Dativ-Plural-n: **not** dropped, except in measure constructions, *ab*, and *aller Herren Länder*.
- Genitiv-s: governed by the Genitivregel (↑1534).

### Genitivregel (Kongruenz chapter, ↑1534–1537)

The "Sichtbarkeitsbedingung" requires a Genitiv phrase to contain at least one word form ending in *-s/-es* or *-r*. The ending *-en* alone is not clear enough. Together with Formregel 3 this gives (↑1534):

> **Genitivregel:** A Nominalphrase can be in the Genitiv only if it contains (i) at least one adjectivally inflected word **and** (ii) at least one word with an s- or r-ending.

"Adjectivally inflected" includes most Artikelwörter (↑354–355, ↑489). The two conditions may be met by different words. If the rule cannot be met, a competing construction must be used instead (*von* + Dativ, etc.):
- *\*innerhalb [Städte]* → *innerhalb [von Städten]*, *innerhalb [größerer Städte]* (✓: *größerer* is adjectival with r-ending), *innerhalb [von größeren Städten]*.
- *\*Der Konsum [Wassers]* (only condition ii is met) → *der Konsum [von Wasser]*, *der Konsum [frischen Wassers]* (✓: *frischen* is adjectival, *Wassers* has the s-ending), *[von frischem Wasser]*.
- **Weak nouns:** *die Pflicht [jedes Schülers]* and the newer *[jeden Schülers]* are both correct, because *Schülers* has the s-ending. The variant *jeden Schülers* is already almost half as frequent, and in fixed phrases even more frequent: *Menschen jedes/jeden Alters; bar allen Verstandes* (almost only so). But *\*die Pflicht [jeden Studenten]* is impossible (only n-endings), so only *[jedes Studenten]* is correct. *dieses/diesen Monats, meines/meinen Alters* also occur, but the *-en* forms are not yet generally accepted in the standard (↑1534; ↑356, ↑370, ↑379).
- Fixed attributive phrases keep the Genitiv without an adjectival word: *Studierende [beiderlei Geschlechts]* (↑1534; ↑418).
- Adjectivally inflected pronouns hardly use the s-Genitiv any more, but the r-Genitiv is used, especially in the Plural: *\*der Beitrag jedes, der hier teilnimmt*, *?der Beitrag jeder, die …*, but *der Beitrag aller, die hier teilnehmen*; *\*der Schatz, welches sich die Räuber bemächtigt haben*, but *die Prinzessin / die Schätze, welcher sich …*. **Adjectives, including substantivized ones, no longer have an s-Genitiv:** *des Betriebs als \*Ganzes / \*Ganzen* → *als eines Ganzen*. Likewise *des Staates als eines solchen*. With Feminina: *die Erneuerung der Kirche als ganzer* (↑1535).
- Competing constructions, which the analyzer must recognize as "not Genitiv" (↑1536):
  - possessive Dativ (colloquial): *dem Großvater sein Haus*
  - *von*-phrase: *die Fugen von Johann Sebastian Bach*
  - *mit*-phrase instead of a Genitivus qualitatis: *ein Mensch mit gutem Willen*
  - explicative Apposition: *das Rätsel Urknall*; *ein Hüne von Mann*
  - partitive Apposition with case agreement: *zehn Millionen begeisterte Zuschauer* (vs. Genitiv *begeisterter Zuschauer*; or *von begeisterten Zuschauern*, *eine Anzahl an schnellen Rechnern*)
  - other verb or case: *ich bedarf deinen Rat / ich brauche deinen Rat*
  - *am Abend* for *des Abends*. *abends, anfangs, samstags* are adverbs, not Genitive forms.
  - Dativ after prepositions: *während drei Monaten* (vs. *während dreier Monate*); *angesichts von großen Widerständen*
  - loose Apposition in the Nominativ: *Dieter Pellers, Technischer Direktor unserer Firma* (vs. Genitiv *Technischen Direktors*; ↑1550–1555)
  - close Apposition: *eines Glases Wasser* (vs. *?eines Glas Wassers, ?eines Glases Wassers*; ↑1560)
- After prepositions of literary style, **article-less s-Genitive** are still common: *wegen Todesfalls / wegen Todesfall; wegen Sturms / wegen Sturm*. But **mostly endungslos**: *abzüglich Rabatt, mittels Leim, einschließlich Zubehör* (↑1537). Proper names: ↑1538 (see class III above).

### Varianz und Differenz: case-relevant doubt cases (↑345)

The Duden's list of Zweifelsfälle (↑345) gives gender, Genitiv Singular and Nominativ Plural. Notation in that list: **slash** = both forms are standard and of equal status, even if their frequencies differ; **parentheses** = clearly rarer, often regional. Below are only the entries that matter for **case** inflection. The gender and plural entries belong to Substantiv I.

**Strong vs. weak (class II/IV) variation, and homonyms that differ in class:**

| Lemma (meaning) | Genus | Gen. Sg. | Nom. Pl. |
|---|---|---|---|
| Ahn | der | des Ahn(e)s / Ahnen | die Ahnen |
| Bär ›Raubtier‹ | der | des Bären | die Bären |
| Bär ›Maschinenhammer‹ | der | des Bärs | die Bären (fachspr. auch: Bäre) |
| Bauer ›Landwirt‹ | der | des Bauern / Bauers | die Bauern |
| Bauer ›Käfig‹ | das (der) | des Bauers | die Bauer |
| Fatzke | der | des Fatzken / Fatzkes | die Fatzken / Fatzkes |
| Fex | der | des Fexes (Fexen) | die Fexe (Fexen) |
| Fratz | der | des Fratzes (Fratzen) | die Fratze (Fratzen) |
| Gevatter | der | des Gevatters (veraltet: des Gevattern) | die Gevattern |
| Greif | der | des Greifs / Greifen | die Greife / Greifen |
| Hahn ›Absperrvorrichtung‹ | der | des Hahns (schweiz. auch: des Hahnen) | die Hähne / Hahnen |
| Hahn ›Vogel‹ | der | des Hahns | die Hähne |
| Hanswurst | der | des Hanswurst(e)s (des Hanswursten) | die Hanswurste (…würste) |
| Lump ›schlechter Mensch‹ | der | des Lumpen (des Lump(e)s) | die Lumpen (Lumpe) |
| Lumpen ›Lappen‹ | der | des Lumpens | die Lumpen |
| Magnet (↑333) | der | des Magnets / Magneten | die Magneten / Magnete |
| Mensch ›Person‹ | der | des Menschen | die Menschen |
| Mensch ›Schimpfwort für Frauen‹ | das | des Mensch(e)s | die Menscher |
| Nachbar | der | des Nachbarn (Nachbars) | die Nachbarn |
| Oberst | der | des Obersten / Obersts | die Obersten / Oberste |
| Pfau | der | des Pfau(e)s (reg. auch: des Pfauen) | die Pfaue / Pfauen |
| Prahlhans | der | des Prahlhanses (veraltet: des Prahlhansen) | die Prahlhänse |
| Protz (↑329) | der | des Protzes / Protzen | die Protze / Protzen |
| Steinmetz | der | des Steinmetzen / Steinmetzes | die Steinmetzen / Steinmetze |
| Tor ›törichter Mensch‹ | der | des Toren | die Toren |
| Tor ›große Tür‹ | das | des Tor(e)s | die Tore |
| Typ ›Mann‹ (ugs.) | der | des Typs / Typen | die Typen |
| Typ ›Urbild, Gattung‹ | der | des Typs | die Typen |
| Typus | der | des Typus | die Typen |
| Zeh (Nebenform von Zehe) | der | des Zeh(e)s / Zehen(s) | die Zehen |

**Masculine weak noun vs. feminine or neuter homonym** (same Nominativ, different case paradigm; all masculine ones are class IV):
*der Erbe* ›Erbender‹ – des Erben | *das Erbe* ›Geerbtes‹ – des Erbes. *der Heide* ›Nichtchrist‹ – des Heiden | *die Heide* – der Heide. *der Kunde* ›Käufer‹ – des Kunden | *die Kunde* – der Kunde. *der Oblate* – des Oblaten | *die Oblate* – der Oblate. *der Pantomime* ›Darsteller‹ – des Pantomimen | *die Pantomime* – der Pantomime. *der Junge* ›Knabe‹ – des Jungen (Pl. die Jungen, ugs. auch: Jungs, Jungens) | *das Junge* ›junges Tier‹ – des Jungen. *der Taube* ›Gehörloser‹ – des Tauben | *die Taube* – der Taube. *der Weise* ›weiser Mensch‹ – des Weisen | *die Weise* – der Weise. (*das Junge, der Taube, der Weise* are substantivized adjectives with adjectival inflection; see Adjektiv.) *der Drache* – des Drachen | *der Drachen* – des Drachens.

**Mixed *-ns* nouns (↑337):** *Buchstabe* – des Buchstabens (Buchstaben); *Friede/Frieden, Funke/Funken, Gedanke/Gedanken, Glaube (Glauben), Haufen (Haufe), Name (Namen), Same/Samen, Schaden (veraltet: Schade), Wille (Willen), Gefallen (veraltet: Gefalle)* – all Genitiv in *-ns*. *Fels* ›Felsblock‹ – des Felsens; *Fels* ›Gestein‹ – des Felses; *Felsen* – des Felsens.

**Doublets with Nominativ *-e* (mostly feminine) vs. masculine *-en*** (each lemma has its own regular paradigm, so the Genitiv depends on which lemma is used): *Backe* (die) / *Backen* (der, südd./österr./schweiz.) – des Backens; *Hacke / Hacken* – des Hackens; *Karre / Karren* – des Karrens; *Knolle / Knollen* – des Knollens; *Possen* – des Possens; *Scherbe / Scherben* – des Scherbens; *Socke / Socken* – des Sockens; *Stapfe / Stapfen, Tapfe / Tapfen*; *Stolle / Stollen*; *Streife / Streifen*; *Strieme / Striemen*; *Zacke / Zacken*; *Zinke / Zinken*; *Sparre / Sparren*; *Reif / Reifen*. The masculine *-en* forms are strong (class II, Gen. *-s*).

**Genitiv with or without *-es* for s-final words** (see ↑302):
- Zero or *-es*, both standard: *Atlas* – des Atlasses / Atlas; *Index* – des Index / Indexes; *Kaktus* – des Kaktus / Kaktusses.
- Zero, rarer *-es*: *Korpus* ›Möbelstück‹ – des Korpus (Korpusses).
- Zero only: *Globus* – des Globus (Pl. Globusse / Globen); *Korpus* ›Textsammlung‹ – des Korpus; *Rebus* – des Rebus; *Virus* – des Virus; *Typus* – des Typus.
- *-es* only: *Abszess, Erlass, Kompromiss, Nachlass* – des …sses; *Keks* – des Kekses; *Sims* – des Simses; *Harz* ›Holzabsonderung‹ – des Harzes; *Harz* ›Gebirge‹ – des Harzes (rarer: des Harz).

**Months and epochs** (↑311): *Mai* – des Mai / Mai(e)s (veraltet: Maien); *März* – des März / Märzes (veraltet: Märzen); *Barock* (das/der) – des Barocks / Barock.

**Stress-dependent Genitiv:** *der Kreˈdit* – des Kredit(e)s vs. *das ˈKredit* – des Kredits.

**Gender doubt cases, where the Genitiv form follows the gender chosen** (feminine → class I, no ending; masculine/neuter → class II). Each pair is standard as listed in ↑345 (slash = equal, parentheses = rarer):
- Slash (equal): *des Abscheus / der Abscheu; des Elastiks / der Elastik; der Furore / des Furores; des Gabardines / der Gabardine; der Geschwulst / des Geschwulst(e)s; des Gischt(e)s / der Gischt; des Halfters / der Halfter* (›Pistolentasche‹); *des Klunkers / der Klunker; des Manipels / der Manipel* (kath.); *des Salbeis / der Salbei; des Selleries / der Sellerie; der Soda / des Sodas; des Spachtels / der Spachtel; des Spatels / der Spatel; des Wulst(e)s / der Wulst; des Zigarillos / der Zigarillo*.
- Parentheses (rarer): *des Dispenses (der Dispens); der Drangsal (des Drangsals); des Dschungels (der Dschungel); des Halfters (der Halfter)* (›Zaum‹); *der Haspel (des Haspels); des Joghurts (der Joghurt); des Klafters (der Klafter); der Krem (des Krems); des Partikels (der Partikel)* (Physik); *des Quaders (der Quader); der Schorle (des Schorles); der Semmel* (reg.: *des Semmels*); *des Versäumnisses* (veraltet: *der Versäumnis*).

### Notes for the analyzer

**(a) Information needed to determine a noun's case form**
- Lexical:
  - gender (incl. meaning-dependent gender of homonyms, ↑345);
  - the Kennformen (Gen. Sg. ending, Nom. Pl.; ↑344);
  - membership in the weak class (rules ↑329–332 plus exception lists: *-or* nouns, *Vetter, Konsul, Dämon, Leutnant*; inanimate weak nouns *Quotient, Automat, Planet …*);
  - membership in the mixed *-ns* group (*Name, Glaube, Buchstabe, Herz …*);
  - whether the noun is a proper name, and whether it has a fixed article (rivers) or a secondary one (persons, cities);
  - whether it is a Fremdwort, Kurzwort, Initialkurzwort, substantivized uninflected word, or quotation.
- Phonological (for *-es/-s* and the Dativ-e): the final sound of the Nom. Sg. (s-sound, *-sch/-st*, vowel, diphthong, unstressed *-el/-en/-er/-em/-end*, *-lein/-ling/-ing/-ig*), the stress position, and the number of syllables (↑302–306).
- Plural form: decides K4 (n-plural → weak), the *-en* vs. *-n* choice, and the Dativ-Plural-n (Nom. Pl. in unstressed *-e/-el/-er*).
- Syntactic:
  - whether an **inflected** Artikelwort or Adjektiv precedes the noun. A prenominal Genitiv (*Müllers*, *Graf Draculas*) or an uninflected adjective does **not** count (↑1531–1532).
  - whether the noun is in an apposition (Nominativ for Genitiv, ↑316, ↑1538), an *als*-phrase, a *von*-explicative, a measure construction, a Paarformel, after a preposition (Dativ for Genitiv), or in a fixed phrase (*zu Hause, im Grunde, zu Herzen, auf Erden*).
  - whether the Genitivregel can be satisfied (↑1534).

**(b) Syncretisms and ambiguities (form alone does not reveal the case)**
- Class I (Feminina Sg): all four cases identical, so the case comes only from the Artikelwort/Adjektiv. Class III: Nom = Akk = Dat.
- Class II: Nom = Akk = Dat (unless a Dativ-e is present). Only the Genitiv is distinct.
- Class IV: Akk = Dat = Gen Sg, and these are usually identical to **all plural forms** (*Prinzen, Zeugen, Studenten*). Singular/plural is ambiguous without a determiner (*Firma X sucht Laboranten*, ↑1531). The uninflected form (*Student*) can be any Singular case when there is no Artikel. *Herr* is the exception: *Herrn* (Sg) ≠ *Herren* (Pl).
- Mixed: *Namen, Glauben, Funken* = Akk/Dat Sg, a variant Nom Sg, and all plural cases (*Namen, Funken*).
- Strong nouns with *-s* plural: *Autos* = Gen Sg or any plural case. Strong nouns with zero plural (*Muster, Balken, Segel*): Nom/Akk/Dat Sg = Nom/Akk/Gen Pl.
- Plural: Nom = Akk = Gen always. The Dativ is distinct only where the Dativ-Plural-n applies; plurals in *-en/-n/-s* or foreign plurals are identical in all four cases.
- Measure nouns: *zehn Liter, drei Meter, zwei Drittel* in a Dativ context may be read as Singular or endungslos plural (↑342).
- Nominativ vs. Akkusativ differ on the noun only in weak and mixed Maskulina (*der Prinz / den Prinzen; der Name / den Namen*) (↑298).
- Things that look like a Genitiv but are not: *wegen Unfall* (Dativ), *mehr Licht bedürfen* (Akk), *zwei Teelöffel Zucker* (partitive Apposition), *Dieter Menzels, Leiter der Finanzabteilung* (Nominativ apposition), *abends / samstags* (adverbs).

**(c) Cases where more than one form is correct (accept all of them)**
- Genitiv *-es / -s*: s-final Fremdwort with unstressed final syllable plus integration (*Atlas / Atlasses, Index / Indexes, Bonus / Bonusses, Kaktus / Kaktusses*); *-sch / -tsch / -st* (*Buschs / Busches, Kontrasts / Kontrastes*); stressed vowel + consonant (*Tags / Tages, Erfolgs / Erfolges, Betriebs / Betriebes*); compounds and non-final stress (*Vortrags / Vortrages, Fahrrads / Fahrrades*); diphthongs and long vowels (*Baus / Baues, Heus / Heues, Strohs / Strohes, Rehs / Rehes*).
- Genitiv with or without *-s*:
  - names with a fixed article (*des Neckars / Neckar, des Mississippi / Mississippis*);
  - male personal names and geographical names with a secondary article (*des jungen Dürer / Dürers, des alten Rom / Roms*);
  - months, weekdays, epochs, product names (*des Januar(s), des Dienstag(s), des Barock(s), des Duden(s), des Opel(s) Astra*);
  - Initialkurzwörter (*des PC(s)*);
  - noun-first multi-part expressions (*des Vitamin(s) C*);
  - quotation words (*des Prozedere(s)*);
  - converted forms (*des Deutsch(s), des Wenn(s), des Ich(s), des Gestern(s)*).
- Paarformeln: *des Sturm und Drangs / des Sturms und Drangs; Hänsel und Gretels / Hänsels und Gretels*.
- Dativ-e: optional wherever a long Genitiv is possible **and** an inflected word precedes (*dem Kreis / Kreise, im Wald / Walde*). In fixed phrases it is required or near-required (*im Grunde, nach Hause, zu Hause*) or optional (*im Fall(e), im Lauf(e)*).
- Weak/strong doubles: *Magnet(en), Bauer(n) / Bauers, Steinmetz(en/es), Protz(en/es), Greif(s/en), Oberst(en/s), Ahn(e)s / Ahnen, Fatzke(n/s), Typ(s/en)* ›Mann‹, *Zeh(e)s / Zehen(s)*; less common variants in parentheses in ↑345 (*Nachbars, Lump(e)s, Pfauen*).
- Mixed nouns: Nom. Sg. *Funke / Funken* (both prevailing), *Name / Namen, Glaube / Glauben, Friede / Frieden*, etc.; *des Buchstabens / Buchstaben*; *dem Herzen / Herz, des Herzens / Herzes* (by meaning); *des Fels / Felses*.
- Weak noun without Artikel/Adjektiv: *als Held / Helden, als Zeuge / Zeugen; per Eilbote / Eilboten; von Assistent / Assistenten* (non-Nominativ head); *Name / Namen und Adresse*.
- *Herr* without an article: *Herrn* is the normal form, *Herr* also attested; *Ministerpräsident(en)* after *Herrn*.
- Dativ-Plural-n: measure nouns (*Meter(n), Liter(n), Drittel(n)*); the counted noun in measure constructions (*einem Korb Äpfel / Äpfeln, einem Dutzend Bücher / Büchern*); *ab drei Monate(n)*; *aller Herren Länder(n)*.
- Genitiv article: *jedes / jeden Schülers* (only with an s-noun).
- Article-less s-Genitiv after a preposition: *wegen Sturms / Sturm*; personal names after a preposition: *seitens Merkels / Merkel*.

**(d) Typical wrong forms that make good distractors (grounded in the Duden's starred and discussed forms)**
- Strong forms of weak nouns (↑333, ↑1530): *den \*Prinz, dem \*Elefant, des \*Helds, einen \*Held, dem/des \*Automat(s), diesen \*Narr*; by the same pattern *des \*Bär, dem \*Mensch* (after an article).
- Weak forms of strong nouns (↑329, ↑334): *des \*Zwergen, dem \*Zwergen, des \*Autoren, dem \*Autoren, einen \*Autoren*. By analogy (derived): *\*des Direktoren, \*des Vettern, \*des Konsuln*.
- Missing Genitiv-s on ordinary appellatives (↑312, ↑1530): *des \*Betrieb, des \*Konzert, des \*Protest, des \*Pfosten, des \*Rahmen, des \*Namen* (for *Namens*), *des \*Kompass, des \*Geheimnis*. Apostrophe forms *\*des Kompass’, \*des Zirkus’*; *\*des Indexs*.
- Wrong long ending: *-es* after unstressed *-el/-en/-er/-em/-end*, *-lein/-ling/-ing* or a vowel-final Fremdwort (e.g. *\*des Musteres, \*des Büroes* — derived from the "only *-s*" rules ↑304–306); *\*des Seees*; archaizing *des Königes* (not current standard).
- Weak-class Genitiv *-en* instead of *-ens* (or *-s*) on mixed nouns: *des \*Namen, des \*Glauben*; conversely *-ns* on purely weak nouns (derived, e.g. *\*des Zeugens*).
- Dativ-e in the wrong place (↑318–319, ↑1532): *\*aus Holze, \*von Kopfe bis Fuße, \*von Hasse*; on short-*s* nouns (*\*dem Engele, \*dem Autore* — derived from ↑318); on Fremdwörter (*?mit einem großen Defizite*); after a prenominal Genitiv (*aus Graf Draculas \*Schlosse*).
- Missing Dativ-Plural-n (↑1533): *\*Kinder schmeckt …, mit \*Früchte, \*Sachsens Wälder droht*. Conversely *-n* added to plurals in *-en/-s* or foreign plurals is impossible.
- Genitiv phrases violating the Genitivregel (↑1534): *\*innerhalb Städte, \*der Konsum Wassers, \*die Pflicht jeden Studenten*; s-Genitiv of adjectives/pronouns (*\*als Ganzes, \*welches*).
- Proper names:
  - *-s* on female names after an article (*der klugen \*Annas*);
  - *-es* on article-less names (*\*Karles*; only *Karls*);
  - *-s* added to an s-final name without an apostrophe (*\*Fritzs*; derived) vs. correct *Fritz’*;
  - Genitiv name in an apposition (*der Tochter, \*Karins*; correct: *Karin*);
  - archaic or regional Dat/Akk *-en* (*Menzeln, zu Muttern*);
  - *Herrn* (Sg) vs. *Herren* (Pl) confusion (derived from ↑329).
- Uninflected weak noun **after** an article or adjective is wrong (*mit dem \*Patient, einem \*Assistent*). Without an article it is right, so do not mark *ohne Dirigent* as an error.

## Artikelwörter und Pronomen I: general patterns, personal, reflexive, possessive, demonstrative

This section covers the general part of the Duden chapter on Artikelwörter and Pronomen (terminology, agreement, the two declension patterns that all other Artikelwörter and Pronomen build on) and four subclasses: Personalpronomen, Reflexivpronomen, possessive and demonstrative Artikelwörter/Pronomen (↑346–382). The definite and indefinite article, interrogatives, relatives and indefinites (including *solcher*) are in part II.

### Overview and terminology

#### What Artikelwörter and Pronomen are

Artikelwörter and Pronomen are one lexical word class with these properties (↑346):

- They inflect for **Kasus**. Mostly the case shows in an ending (*er* / *ihn* / *ihm* / *seiner*), but not always: *etwas* is the same in Nominativ, Akkusativ and Dativ.
- They carry **Numerus**, which the form does not always show: *Sie kommt* (Singular Femininum) vs *Sie kommen* (Plural).
- Most inflect for **Genus**. Unlike nouns they have no fixed gender: the gender comes from the noun they refer to (*er/sie/es*, *der/die/das*). Exceptions with an inherent gender: *jemand* (Maskulinum) and *nichts* (Neutrum) (↑346, ↑238).
- Personal pronouns and possessives also carry **Person** (↑351).

The class is closed: no new members are coined (↑346).

#### Artikelwort vs Pronomen

The Duden uses the pair term *Artikelwort und Pronomen* for the **lexical** word class. For the **syntactic** use it distinguishes (↑347):

- **Artikelwort** (determiner, *Begleiter*): the word stands in a noun phrase together with a noun: *dieses Buch*, *mein Heft*.
- **Pronomen** (in the narrow sense, *Stellvertreter*): the word stands alone in place of a whole noun phrase: *Dies ist ein guter Einfall*, *Das ist meins!*

Subclass names follow the same logic: *demonstratives Artikelwort* vs *Demonstrativpronomen*, *possessives Artikelwort* vs *Possessivpronomen*. For the lexical subclass alone the Duden says *Demonstrativ*, *Possessiv*, *Interrogativ* (↑347).

For inflection the distinction matters in three places:

- the **ein/kein/mein** type has ending-less forms only when an inflected word follows (*mein Messer* vs *meins*) (↑355, ↑370);
- **der/die/das** has long forms (*dessen, deren, derer, denen*) only when no inflected word in the same case follows (↑374);
- the **Genitiv on -es** of most Artikelwörter can hardly stand without a following inflected word (↑356).

#### The subclasses

| Unterart | Important forms | Use |
|---|---|---|
| Personalpronomen | *ich, mich, mir, meiner; wir, uns, unser; du, dich, dir, deiner; ihr, euch, euer; er, sie, es, ihn, seiner; sie, ihnen, ihrer* | Pronoun only. Also polite *Sie*, impersonal *es*. |
| Reflexivpronomen | *mich, mir – uns; dich, dir – euch; sich; einander* | Reflexive (and reflexively used personal pronouns); reciprocal *einander*. |
| Possessiv | *mein – unser; dein – euer; sein – ihr* | Possessive Artikelwort (*eurer Wohnung*); elliptic/pronominal (*Das ist meins!*); possessive adjective after an article, also nominalized (*das Ihre, den Seinigen*). |
| Demonstrativ | *der, die, das* (long forms *denen, dessen, deren, derer*); *dieser – jener; derjenige; derselbe* | Demonstrative Artikelwort (*an jener Kreuzung*) and Demonstrativpronomen (*Mit dem rede ich nicht mehr!*). |
| definiter Artikel | *der, die, das* | Artikelwort only (part II). |
| Relativ | *der, die, das; welcher; wer, was* | Mostly pronoun (part II). |
| Interrogativ | *wer, was; welcher; was für (einer)* | Artikelwort and pronoun (part II). |
| Indefinitum | *man, jemand, niemand, nichts, etwas, jeder, alle, kein, manche, solche, einige …* | Artikelwort and pronoun (part II). |
| indefiniter Artikel | *ein, eine* | Artikelwort only (part II). |

(↑350)

The same form can belong to several subclasses, and the form alone does not tell which (↑350):

- *der, die, das*: definite article, demonstrative or relative.
- *mir, mich, uns, dir, dich, euch*: personal or reflexive.
- *wer, was, welcher*: interrogative or relative; colloquially also indefinite (*Da kommt wer* = jemand).
- *ein*: indefinite article, Zahladjektiv (*einen Monat lang*) or Indefinitum (*einer*).
- The possessive stems overlap with the Genitiv of the personal pronoun (↑350, ↑363): *Anna hat sich **seiner** angenommen* (Genitiv of *er*) vs *Er bleibt bei **seiner** Meinung* (possessive Artikelwort, Dativ Femininum). Likewise *Erbarme dich **unser*** (Genitiv of *wir*) vs ***unser** Problem* (possessive).

The Duden suggests a substitution test to decide the subclass: replace the word by another and see which subclass both belong to. In *ein Vorschlag, der mich überzeugt*, *der* can be replaced by *welcher*. The subclass that contains both *der* and *welcher* is the relative, so both are relative pronouns here (↑350).

### Agreement: where case, number, gender and person come from

#### The two agreement rules

(↑351)

1. **An Artikelwort agrees with its noun** in Kasus, Numerus and Genus: *Sie studiert **den** Fahrplan* (Fahrplan → Akkusativ Singular Maskulinum). Details: ↑1518–1529, covered in the Adjektiv/Kongruenz part.
2. **A pronoun with an antecedent (Bezugswort) takes Person, Numerus and Genus from the antecedent.** Its **Kasus** comes from its own function in its own clause. *Dort stehen Anna und Otto. **Sie** studiert den Fahrplan* (Anna → sie, feminine). *Lies das Buch, **es** wird dir gefallen* (das Buch → es). The "Bezugswort" is really a noun phrase whose head is a noun, a nominalization or a pronoun.

#### Gender without an antecedent: semantic rules

When a pronoun has no antecedent, semantic rules choose the gender (↑351):

| Reference | Genus | Example |
|---|---|---|
| Specifically male, or generic (sex-neutral or sex-indifferent) person | Maskulinum | *Auf unserem Planeten kennt **jeder jeden** über sechs Ecken.* |
| Specifically female person | Femininum | *Die große Angst … kennt **jede** hier im Forum.* |
| Sex-neutral, made explicit | Pair form, masculine + feminine | ***jeder und jede*** |
| Sex-neutral, a kind of collective term | Neutrum | *Den Lunch bringt **jedes** selber mit.* |
| No natural sex | Neutrum | *gegen **alles und jedes*** |

Some generic pronouns have **Maskulinum as a fixed inherent feature**. The main case is *man*: an anaphoric possessive follows that feature even when only women are meant: *Man sieht hier vor lauter Rauch **seine**/\*ihre eigene Hand nicht mehr* (↑351; also ↑238).

Grammatical and semantic rules can conflict. In attested usage the semantic rule sometimes wins (↑351, details ↑1588–1600):

- *Ich warte auf **mein Mädchen**, doch **sie** ist nicht mehr da.* (Neutrum noun, feminine pronoun)
- *Hier ist **jemand, die** weiß, worüber **sie** schreibt.* (inherently masculine *jemand*, feminine relative and personal pronoun)

#### Neutrum forms with special reference

The Neutrum forms (*es, das, dies, was, welches, alles, beides*) do not need a neuter antecedent (↑352):

- They can refer to parts of a sentence or whole clauses: *niemand glaubt **es** mir*; *Susanne will als Reiseleiterin arbeiten, und Anita will **das** auch.*
- They can refer to predicatives and adverbials, especially in copula sentences with *sein*: *Ist er klug? – Ja, er ist **es**.* *Ist hier jemand Berliner? – Der Trainer ist **es**.* *Was willst du werden? – Schauspielerin!*
- **As subject of a copula sentence they combine with a predicative of any gender and number.** The finite verb then agrees with the predicative: ***Das** ist meine Chefin.* ***Es/Das/Dies** sind meine Kinder.* *Dies hier ist der Stall, jenes dort die Scheune.* ***Welches** sind die schönsten Bilder?* Forms that agree in gender and number are also possible: *das/es* (or: ***sie***) *ist eine tüchtige Frau*; ***welcher** ist der größte Tisch?*; *beides/**beide** sind Studentinnen.*
- *alles/alle* and *beides/beide* can stand apart from the subject in copula sentences: *Sie sind **beide** unverzichtbar. Sie sind **alle** drei ordentliche Menschen geworden.*

#### No gender in the Plural

Plural Artikelwörter and Pronomen have no gender distinction: *der Löffel / die Gabel / das Messer → **die** Löffel / Gabeln / Messer → **Sie** liegen auf dem Tisch.* Plural pronouns can therefore be used gender-neutrally (*alle*) (↑353).

### Position of Artikelwörter and their effect on adjectives

The Artikelwort occupies the first position in the noun phrase: Artikelwort – attributive adjectives – noun – other attributes (*[das fast zweihundert Jahre alte Buch aus der Bibliothek]*). In ellipsis the noun can be missing: *Ich nehme [das neue Buch], nicht [das alte]* (↑348).

Normally **only one Artikelwort** fills that position: *\*das dieses alte Buch*, *\*ein welches alte Buch*. Some combinations are possible. **In them the Artikelwörter do not affect each other's inflection**; in particular, no weak forms appear (as adjectives would show after an inflected Artikelwort) (↑348):

| Combination | Examples |
|---|---|
| Coordination (possessives and demonstratives only) | *[mein**e** und dein**e** alten Bücher]*, *[dies**e** und jen**e** Einwände]* |
| *all* + demonstrative + possessive, or any part of it | *[all**e** dies**e** mein**e** Bücher]*, *[all**e** sein**e** Sachen]*, *[dies**er** sein größter Erfolg]*, *[all dies**e** Überlegungen]* |
| *all* + definite article | *[all die guten Sachen]*, *[all das viele Geld]* |
| Ending-less *manch, solch, welch* + indefinite article | *[manch ein ahnungsloser Tourist]*, *[solch ein Unterschied]*, *[welch ein Unterschied]!* |
| *ein jeder*, *ein solcher* | *[Ein jedes Tierchen]*, *[ein solches Buch]* (↑422, ↑432) |

**Effect on a following adjective** (↑348, details ↑488–491, ↑1518). These are combinations of Artikelwort + adjective, not of two Artikelwörter:

- After an Artikelwort **with** an ending, the adjective is **weak**: *dies-es alt-**e** Buch; d-as alt-**e** Buch; kein-e besser-**en** Vorschläge.*
- After an **ending-less** Artikelwort, the adjective is **strong**: *ein alt-**es** Buch; sein alt-**es** Buch; kein besser-**er** Vorschlag.*
- The same holds for Zahladjektive such as *andere, ganz*: *d-as ander-**e** Buch* vs *ein ander-**es** Buch*; *d-as ganz-**e** Buch* vs *ein ganz-**es** Buch.*

### The two declension patterns of Artikelwörter and Pronomen

Artikelwörter and Pronomen follow two declension patterns (↑354):

- The dominant **adjectival** pattern (*adjektivische Flexion*), named for its similarity to the strong adjective declension (↑488–491). It has three variants.
- The **substantival** pattern (*substantivische Flexion*): Genitiv *-s* only.

#### Adjectival pattern, prototype *dieser*

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | dies**er** (Löffel) | dies**e** (Gabel) | dies**es** (Messer) | dies**e** (Sachen) |
| Akkusativ | dies**en** (Löffel) | dies**e** (Gabel) | dies**es** (Messer) | dies**e** (Sachen) |
| Dativ | dies**em** (Löffel) | dies**er** (Gabel) | dies**em** (Messer) | dies**en** (Sachen) |
| Genitiv | dies**es** (Löffels) | dies**er** (Gabel) | dies**es** (Messers) | dies**er** (Sachen) |

(↑355, ↑379)

Ending-only version:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | -er | -e | -es | -e |
| Akkusativ | -en | -e | -es | -e |
| Dativ | -em | -er | -em | -en |
| Genitiv | -es | -er | -es | -er |

The 16 cells use only **five endings**: *-e, -er, -en, -em, -es*. Arranged by case (Nominativ, Akkusativ, Genitiv, Dativ) and by gender/number (Maskulinum, Neutrum, Femininum, Plural), they form connected **syncretism fields** (↑355):

- **-e**: Nominativ/Akkusativ Femininum and Plural. The ending is not specified for Nominativ vs Akkusativ, nor for Femininum vs Plural. The ambiguity rarely matters, because the noun or the verb disambiguates: *diese Gabel* vs *diese Gabel**n***; *Manche kenn**t** das* vs *Manche kenn**en** das* (↑355, ↑1517).
- **-es**: Nominativ/Akkusativ Neutrum, plus Genitiv Maskulinum/Neutrum.
- **-er**: Nominativ Maskulinum; Genitiv Femininum and Plural; Dativ Femininum.
- **-em**: Dativ Maskulinum/Neutrum.
- **-en**: Akkusativ Maskulinum; Dativ Plural.

Other ambiguities remain, for example *diesen Löffel* (Akkusativ Singular Maskulinum) vs *diesen Sachen* (Dativ Plural) (↑355).

**Who follows this pattern:** *dieser* and *jener* exactly (↑379). The mostly monosyllabic *der/die/das*, whose stem is a bare *d-* (↑355, ↑374), follows it largely. The 3rd-person personal pronouns (except the Genitiv) are close to it, but monosyllabic (↑363). Other members (*jeder, welcher, mancher, alle* …) are treated in part II.

#### Variant with Genitiv Maskulinum/Neutrum on *-en* (*mancher*)

A slightly different pattern arises when the Genitiv Maskulinum/Neutrum is built with *-en*. The *s*-form is also possible here (↑355, ↑356):

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | manch**er** (Löffel) | manch**e** (Gabel) | manch**es** (Messer) | manch**e** (Sachen) |
| Akkusativ | manch**en** (Löffel) | manch**e** (Gabel) | manch**es** (Messer) | manch**e** (Sachen) |
| Dativ | manch**em** (Löffel) | manch**er** (Gabel) | manch**em** (Messer) | manch**en** (Sachen) |
| Genitiv | manch**en** / manch**es** (Löffels) | manch**er** (Gabel) | manch**en** / manch**es** (Messers) | manch**er** (Sachen) |

In the Duden's syncretism diagram the *-en* Genitiv groups with the Akkusativ Maskulinum (*manchen*), and the *-es* Genitiv groups with the Nominativ/Akkusativ Neutrum (*dieses*). Whether this reflects a deeper system is unclear. For *der/die/das* and the *ein/kein/mein* type, the Genitiv is a third form distinct from both (*den Löffel / des Löffels*, *einen Löffel / eines Löffels*). The Duden therefore keeps the two Genitiv variants apart from the other cells (↑355). Which words may use *-en* is governed by ↑356 (see "Genitiv Singular Maskulinum/Neutrum: *-es* vs *-en*" below).

#### Variant with ending-less forms (*ein, kein, mein*)

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | kein (Löffel) | kein**e** (Gabel) | kein (Messer) | kein**e** (Sachen) |
| Akkusativ | kein**en** (Löffel) | kein**e** (Gabel) | kein (Messer) | kein**e** (Sachen) |
| Dativ | kein**em** (Löffel) | kein**er** (Gabel) | kein**em** (Messer) | kein**en** (Sachen) |
| Genitiv | kein**es** (Löffels) | kein**er** (Gabel) | kein**es** (Messers) | kein**er** (Sachen) |

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | – | -e | – | -e |
| Akkusativ | -en | -e | – | -e |
| Dativ | -em | -er | -em | -en |
| Genitiv | -es | -er | -es | -er |

(↑355, ↑369)

This is the *dieser* pattern with **zero endings in the Nominativ Singular Maskulinum and the Nominativ/Akkusativ Singular Neutrum**. It applies to the indefinite article *ein* (no Plural), to *kein*, and to all possessive Artikelwörter (*mein, dein, sein, ihr, unser, euer*) (↑355, ↑369).

**Endings appear when no inflected word follows immediately** (↑355, ↑370; explanation ↑1518–1524):

- Pronominal or elliptic use takes the *dieser* endings in those three cells: *Das ist nicht dein Messer, sondern **meins**/\*mein.* *Laub war **keins** mehr vorhanden. Milchschorf war **keiner** mehr vorhanden.*
- If an **inflected adjective** follows, the zero form stays: *Das ist nicht sein altes Buch, sondern **sein** neues.*
- **Coordination before the noun** also keeps the zero form: ***mein** oder dein Vorschlag*, ***mein** und Annas Vorschlag* (↑355, ↑371).

**Short *-s*:** in the Nominativ/Akkusativ Singular Neutrum, forms in *…ein* can shorten the ending *-es* to *-s*: *Von all den Büchern war nur **eines/eins** wirklich brauchbar*; ***meines/meins***, ***deines/deins***. **Not in the Genitiv:** *Nach Aussage **eines**/\*eins der Zeugen* (↑355; ↑447).

#### Genitiv Singular Maskulinum/Neutrum: *-es* vs *-en*

*-en* has been spreading at the expense of *-es* since Early New High German (it started with the strong adjective, ↑488–491) and the process is not finished (↑356). The Duden's rules:

| Word | Standard Genitiv M/N | *-en* form |
|---|---|---|
| *der/die/das* | only *des* | — |
| *dieser, jener* | only *dieses, jenes* | Found in fixed phrases when the noun has Genitiv *-s* (*am Ersten **diesen** Monats*). "Standardsprachlich noch nicht allgemein anerkannt." |
| *ein, kein*, possessives (*mein, unser* …) | only *eines, keines, meines* … | Same: *Bei Menschen **meinen** Alters*, *keinen Blickes*, *Jugendliche **unseren** Alters*. Not yet generally accepted. *\*meinen Bruders* is non-standard. |
| All other Artikelwörter/Pronomen (e.g. *jeder, welcher, mancher*) | Variation within the standard: *-es* or *-en* | ***Only if the following noun has Genitiv -s.*** Otherwise only *-es*: *gleich welches/welchen Alters*; *jedes/jeden Schülers*; but only ***jedes** Studenten*, since *Studenten* has no *-s*. |

(↑356, ↑370, ↑379, ↑1534–1535)

Examples of the standard *s*-form with nouns that have no Genitiv *-s* (weak nouns): *des Prinzen, dieses Prinzen, eines Prinzen* (↑356).

#### The Genitiv on *-es* without a following word

The Genitiv form in *-es* can today **mostly not stand without a following inflected word in the same case** (↑356):

- *\*der Einsatz jedes* → *der Einsatz eines jeden*. Here the *s*-form *eines* stands before the *n*-form *jeden*.
- *\*der Verbrauch alles* → *der Verbrauch von allem*.
- Relic: *Wes Brot ich ess, des Lied ich sing* (proverb).
- **Long forms instead:** *der/die/das* and *wer/was* use the forms ***dessen*** and ***wessen***, strengthened with *-en*: *Wessen Brot ich esse, dessen Lied ich singe.*
- With ***ein*** the standalone Genitiv is still normal: *von den Erfahrungen **eines** der führenden Anbieter*; *mit dem Kauf **eines** der folgenden Produkte.*

#### Substantival pattern (*jedermann*)

| | Form |
|---|---|
| Nominativ | jedermann |
| Akkusativ | jedermann |
| Dativ | jedermann |
| Genitiv | jedermann**s** |

(↑357)

Only the Genitiv has a case form (*-s*). All other forms have no ending. **Many of these words have no Genitiv at all**, so a construction without a Genitiv must be used instead: *Der Kauf so \*etwas/\*etwessen …* → *Der Kauf **von so etwas** …* (↑357).

Members: *jedermann, etwas, nichts, genug; ein bisschen, ein wenig, ein paar; derlei, vielerlei, mancherlei, dreierlei* and other words in *-erlei* (↑357, ↑418). See part II for *viel, mehr, wenig, weniger* (↑434) and *jemand, niemand* (↑424).

### Personalpronomen

#### Paradigm

| | 1. Sg | 2. Sg | 3. Sg Mask. | 3. Sg Fem. | 3. Sg Neutr. | 1. Pl | 2. Pl | 3. Pl | Höflichkeitsform |
|---|---|---|---|---|---|---|---|---|---|
| Nominativ | ich | du | er | sie | es | wir | ihr | sie | Sie |
| Akkusativ | mich | dich | ihn | sie | es | uns | euch | sie | Sie |
| Dativ | mir | dir | ihm | ihr | ihm | uns | euch | ihnen | Ihnen |
| Genitiv | meiner | deiner | seiner | ihrer | seiner | unser / unserer | euer / eurer | ihrer | Ihrer |

(↑362, ↑363)

The Duden's table orders the 3rd person Maskulinum – Neutrum – Femininum. The Genitiv variants *unserer, eurer* are from ↑363. The polite *Sie* has the forms of the 3rd person Plural (↑361). The capitalized forms are taken from the Duden's examples (*Kennen Sie sie noch?*, *Wir wollen Ihnen …*, *Ihrer aller Unterstützung*); the capitalization rule itself is orthography *(not from Duden grammar)*.

The Duden lists them as whole forms, without a stem/ending split; treat them as whole forms. Features that drive the choice (↑362):

- Person: 1, 2, 3.
- Numerus: Singular, Plural.
- Genus: only in the 3rd person Singular.
- Kasus.

#### Observations on the case forms

(↑363)

- **Resemblance to the adjectival pattern:** apart from the Genitiv, the 3rd-person forms are close to the adjectival pronoun pattern, but monosyllabic: *er* ~ *dies-er*, *ihn* ~ *-en*, *ihm* ~ *-em*, *es* ~ *-es*, *sie* ~ *-e*, *ihr* (Dativ Femininum) ~ *-er*, *ihnen* ~ *-en*.
- **Shared forms for two cases:**
  - 1st and 2nd person Plural: Akkusativ = Dativ (*uns, euch*).
  - 3rd person except the Singular Maskulinum: Nominativ = Akkusativ (*sie, es, sie*).
  - Only the 1st/2nd person Singular and the 3rd person Singular Maskulinum distinguish all three of Nominativ, Akkusativ and Dativ (from the table in ↑362).

#### Pronouns after prepositions: Präpositionaladverbien

(↑363, ↑364, ↑858–863)

- **Akkusativ *es*** is avoided after prepositions in the standard language. For things, a Präpositionaladverb with *da-, dar-, dr-* is used instead: *weil ich mich schon immer sehr für es interessiert habe* → usually *… sehr **dafür** interessiert habe.*
- **Preposition + *es*** does occur:
  - when no matching Präpositionaladverb exists: *ohne es*: *ich kann **ohne es** nicht leben*;
  - for persons, institutions or animals: *dass eine Welt … **auf es** wartet* (a child); ***an es** gedacht*; *niemand sich **für es** interessiert* (a parliament); *mich **um es** gekümmert* (a gosling).
- **Other 3rd-person Akkusativ and Dativ forms** after prepositions are also often replaced by Präpositionaladverbien, **except when they refer to persons**: *Die Liste habe ich noch, aber nicht mehr **daran** gedacht.* *Kaufen Sie sich einen Computer, um **damit** im Internet zu surfen?*
- **Possible reason:** in Northern German at least, the pronoun after a preposition tends to carry the main stress, and stressed pronouns are restricted to persons (↑364).
- **Same rule for demonstratives:** *Ich habe **mit dem** / **damit** nichts zu tun. **An das** / **daran** hatte Christine nicht mehr gedacht* (↑377).

How the adverbs are formed (outside this chapter; *not from Duden*): *da-* before a consonant (*damit, dafür*), *dar-* before a vowel (*daran, darauf, darüber*). Details at ↑858–863.

#### Genitiv forms

(↑363)

- **Use.** The Genitiv forms serve:
  - as Genitiv objects of verbs and adjectives: *Wir bedurften **ihrer** noch. Die Kolleginnen waren **seiner** überdrüssig.*
  - after prepositions that govern the Genitiv: ***Statt seiner** kam Monika.*
- **Not before nouns.** A possessive Artikelwort is used there: *ihre Freundin, meine Meinung*.
  - Exception, with the Genitiv *aller*: ***unser aller** Gesundheit; **euer aller** Unterstützung; **Ihrer aller** Unterstützung.*
- **1st/2nd person Plural *unser/unserer*, *euer/eurer*.** Some grammars accept only *unser, euer*, which already end in *-er* like the related possessives. That restriction goes back to late-19th-century language purists. The forms with an extra *-er* have long appeared in standard texts and **can no longer be called wrong**. Both are correct:
  - *der sich sofort **unser** annahm* / *dass die Jugendgruppe sich **unserer** annahm*;
  - *der sich **euer** annimmt* / *keiner, der sich **eurer** annimmt*.
- **Archaic short forms.** Earlier German also had forms without *-er* next to *meiner, deiner, seiner, ihrer*: *Vergiss **mein** nicht! Ewig werde **dein** gedacht.* Archaic only.
- **Fused with postposed *wegen, willen, halben*.** Older Genitiv forms fused with these, with a linking *-t-*:
  - *meinetwegen, um deinetwillen, seinethalben, ihrethalben*;
  - *unseretwegen* (also *unsertwegen, unsretwegen*);
  - *um euretwillen* (also *euertwillen*).
  - Compare the demonstrative *dessentwegen, um derentwillen* (↑376).
- **Colloquial *wegen* + Dativ.** Colloquially, a preposed *wegen* takes the Dativ: *wegen mir, wegen ihm, wegen uns*. Standard: *meinetwegen* etc.

#### Use of the persons (form-relevant points)

- **Dativus ethicus.** Dativ forms of the 1st person (less often the 2nd) can come close to modal particles. These Dative are not objects and cannot be replaced by other pronouns or nouns: *Das war **mir** vielleicht ein komischer Traum! Du bist **mir** ein Schlingel! Mach **uns** keine Dummheiten!* (↑359, ↑1253)
- ***wir* can refer to one speaker:**
  - Pluralis Majestatis: *der **Uns** zugesandten Akten*;
  - Pluralis Modestiae;
  - the inclusive *wir* addressed to dependents: *Und jetzt nehmen **wir** noch diese drei Tabletten.*

  Grammatically these remain 1st person Plural (↑359).
- **Generic *du*** means roughly *man*, but the forms stay 2nd person: *In Köln kannst **du dich** prima amüsieren* (↑359).
- **Anonymous Plural *sie*** without an antecedent (*die Leute*, the state): *Jetzt wollen **sie** mir auch noch das Land wegnehmen!* (↑360)
- ***es*** refers to predicatives and statements (*du bist **es** immer noch*; *niemand glaubt **es** mir*) and is a subject in copula sentences (***Es** war meine Schwester*) (↑360, ↑352). It is also:
  - an impersonal subject (*Es regnet*) or object (*Nimmst du **es** mit mir auf?*);
  - a correlate of a subject or object clause (*Ich sehe **es** genau, dass …*);
  - a Vorfeld placeholder (***Es** kam fast eine richtige Festivalatmosphäre auf*) (↑360, ↑1259–1263).

  In all of these it is formally Nominativ or Akkusativ Neutrum Singular.

#### Höflichkeitsform *Sie*

(↑361)

- **Grammar.** Polite *Sie* addresses one or more persons. **Grammatically it is 3rd person Plural, even for one addressee**, as the finite verb shows: *Kennen **Sie** dieses Zitat? Bitte treten **Sie** ein paar Schritte zurück!*
- **Reflexive and possessive:**
  - reflexive *sich*: *Bitte setzen **Sie sich**!* (↑350);
  - possessive *Ihr-*: *das **Ihre**, ein **Ihriger** Brief* (↑371).
- **Historical forms.** Address with the 2nd Plural (*Ich danke **Euch**. **Ihr**, Baron, habt …*) and the 3rd Singular (*Reiche **Er** mir den Stock*) are historical.
- **Verb without the pronoun.** The 3rd Plural verb also occurs without *Sie*: *was wünschen die Dame?* (↑361, ↑1601).
- ***ihr* for single *Sie*-addressees.** It is occasionally, and regionally, used for a group whose members one addresses individually with *Sie* (↑359).

#### Stressed and unstressed pronouns

German has no formal difference between stressed and unstressed personal pronouns in the standard language (regional varieties partly differ). Their use differs, which matters when choosing between a personal and a demonstrative pronoun (↑364):

- **Stressed personal pronouns refer only to persons** (or living beings). The same holds for pronouns with focus particles (*selbst er*, *auch sie*), coordinated pronouns (*sowohl er als auch sie*), stressed pronouns in noun-phrase positions, and deictic pronouns (*Kennst du ihn dort drüben?*). For things a demonstrative is used: *doch selbst ?er → **dieser** zerbrach*; *Auch ?sie → **diese** war leer.*
- **Unstressed pronouns** have no such restriction (*Nimm ihn bitte mit* for a hammer). They take special positions (Wackernagel position, ↑1356–1360): *Ich will **sie** den Gästen noch vorstellen* rather than *?Ich will den Gästen sie noch vorstellen.*
- ***es* is only ever unstressed** in the standard language. It is therefore excluded wherever stress is required, even for persons and animals (*Nur ?es ist tagsüber aktiv*), and as an object it cannot stand in the Vorfeld (*?Es lässt der Hund in Ruhe* → *Der Hund lässt **es** in Ruhe*).
- ***es* can be shortened to *'s*.** Occasionally in traditional literary language (*es missts und gehts kein Wandrer aus*, Schiller), otherwise colloquial: *Jens nimmts gelassen. Jetzt gehts los.*

### Reflexivpronomen and *einander*

#### Function

A reflexive pronoun refers to a phrase **within the same simple clause or Teilsatz** (↑365):

- *Oskar bemerkte, dass Otto **sich** sehr bewunderte*: *sich* = Otto only.
- With the personal pronoun the reference is the opposite: *dass Otto **ihn** sehr bewunderte*: *ihn* = Oskar or a third person, never Otto.
- Inside a noun phrase, a reflexive can refer to a possessive attribute: *[Annas Wut auf **sich** selbst]*.

#### Forms

**Only the 3rd person has a distinct reflexive form, *sich***. It has no number or gender distinction and serves both Akkusativ and Dativ contexts. Every other cell uses the personal pronoun ("reflexively used personal pronoun") (↑366):

| | 1. Sg | 2. Sg | 3. Sg (M/F/N) | 1. Pl | 2. Pl | 3. Pl / *Sie* |
|---|---|---|---|---|---|---|
| Nominativ (with *selbst*) | ich selbst | du selbst | er / sie / es selbst | wir selbst | ihr selbst | sie / Sie selbst |
| Akkusativ | mich | dich | **sich** | uns | euch | **sich** |
| Dativ | mir | dir | **sich** | uns | euch | **sich** |
| Genitiv (with *selbst*) | meiner selbst | deiner selbst | seiner / ihrer selbst | unser(er) selbst | euer / eurer selbst | ihrer / Ihrer selbst |

(↑366, ↑367. The 2nd person and Plural Nominativ/Genitiv cells are filled in from the rule "the other forms are those of the personal pronoun". The Duden's examples show only *er selbst, seiner selbst, ihrer selbst, ich selbst, meiner selbst*.)

Examples:

- Akkusativ: *Der Schauspieler / die Schauspielerin / das Kind betrachtet **sich** im Spiegel. Sie betrachten **sich**.*
- Dativ: *Das Mädchen / der Junge hat **sich** ein Eis gekauft.*
- 1st person: *Ich wasche **mich**. Ich wasche **mir** den Rücken. Ich kaufte **mir** ein Eis* (↑350, ↑366).

*sich* was originally only an Akkusativ form (compare *mich/mir*, *dich/dir*). Since Middle High German it has also been used for the Dativ (↑367).

#### *selbst/selber*

- *selbst* and *selber* are **particles, not pronouns**, and never inflect (↑381, ↑873).
- They can reinforce a reflexive: *Der Psychologe beobachtete sich **selbst** genau*.
- **Not with inherently reflexive verbs:** *\*Die Ärztin beeilte sich **selbst**.* (↑366, ↑547–559)
- **Required with Nominativ and Genitiv reflexive uses**, and needed to make some constructions acceptable (see the table below): *Otto war nicht mehr **er selbst**. Die Akademie gedachte **ihrer selbst**.*

#### Choosing reflexive vs personal pronoun

1. **Obligatory reflexives.** Some verbs and adjectival expressions require a reflexive (*sich begeben, sich etwas vornehmen*; *sich keiner Schuld bewusst sein, sich im Klaren sein*). Its person and number follow the subject: *Ich begebe **mich**, wir müssen **uns** … im Klaren sein* (↑367, ↑547–559).
2. **Case hierarchy.** The antecedent must not be more "marked" (*auffälliger*) in case than the reflexive itself. Markedness increases in this order: **Nominativ → Akkusativ → Dativ → Genitiv → Präpositionalphrase (PP)** (↑367). Attested antecedent → reflexive relations:

| Antecedent → reflexive | Example |
|---|---|
| Nominativ (subject) → Nominativ (predicative) | *Otto war nicht mehr **er selbst**.* |
| Nominativ → Akkusativ | *Ich sah **mich** im Spiegel.* |
| Nominativ → Dativ | *Ich half **mir** selbst.* |
| Nominativ → Genitiv | *Die Akademie gedachte **ihrer selbst**.* |
| Nominativ → PP | *Otto sprach **mit sich** selbst.* |
| Akkusativ → Akkusativ | *Ich sah den Polizisten **sich** umdrehen.* |
| Akkusativ → Dativ | *Wir sollten diese Schläger **sich selbst** ausliefern.* |
| Akkusativ → PP | *Ich klärte Anna **über sich selbst** auf.* |
| Dativ → PP | *Die Ärztin verhalf der Patientin **zu sich selbst** zurück.* |
| Genitiv (attribute) → PP (attribute) | *Annas Stolz **auf sich** selbst war groß.* |
| PP with *von* (for a Genitiv attribute) → PP | *Der Stolz von Anna **auf sich selbst** war groß.* |
| PP with *von* (passive agent) → PP | *Der Brief wurde von Peter **an sich selbst** adressiert.* |

   Nominativ → Akkusativ and Nominativ → Dativ are by far the most frequent. Some rows are acceptable only with *selbst*. **Not acceptable:** Dativ → Nominativ (*\*Diesem Psychiater fiel er selbst am wenigsten auf*), Dativ → Akkusativ (*\*… diesem Kerl sich selbst lieber ersparen*), PP object → PP object (*\*Ich redete mit Maria über sich*) (↑367).

3. **Implicit antecedent.** In imperative, infinitive and participle constructions the reflexive refers to an implicit subject. Its form follows the subject the construction would have as a finite clause (↑367):
   - *Dreh **dich** um!* (→ du); *Wascht **euch** die Hände!* (→ ihr)
   - *Es war unmöglich, **sich** einen Überblick zu verschaffen* (→ man)
   - *mit der **sich** immer weiter ausbreitenden Krankheit*
4. **Variation.** Sometimes usage varies between personal and reflexive pronoun, and both are correct (↑367):
   - *Moritz erwartete mich bei **sich/ihm** im Büro.*
   - Akkusativ mit Infinitiv, referring to the subject *Anna*: unstressed *Anna sah die Hunde auf **sie/sich** zurennen* (both). Stressed: only *ausgerechnet auf **sie***, not *\*ausgerechnet auf sich*. Referring to *die Hunde*: only *auf **sich***.
5. **Regional *sich selbst sein*.** In Upper German (southern Germany, Austria, Switzerland) the Akkusativ *sich* also appears in predicative constructions with *sein*, where the standard has the Nominativ: *mehr sich selbst sein*. The 1st/2nd person Akkusativ forms sometimes follow suit: *mich selbst sein, dich selbst sein*. **Outside those regions this is felt to be wrong**; the Nominativ of the personal pronoun is used: *Er war nicht mehr **er selbst**. Ich war nicht mehr **ich selbst**. … als würdest du ganz **du selbst** sein* (↑367).

#### The reciprocal pronoun *einander*

(↑366, ↑367)

- **Form and use.** *einander* has **one invariable form for all persons** and stands in Akkusativ and Dativ contexts:
  - Akkusativ: *Wir begrüßten **einander**.*
  - Dativ: *Ihr könnt **einander** gratulieren.*
- **Alternatives for reciprocity:** *sich* alone, *sich gegenseitig*, or *einander*: *Die Kinder zogen sich / sich gegenseitig / einander an den Haaren.*
- ***sich einander*** for one and the same Satzglied is **not standard**: *\*Männer vertrauen sich einander … an* → *vertrauen sich …* or *vertrauen einander …*. Correct when the two fill different Satzglieder: *Sie wandten **sich** (Akkusativ) **einander** (Dativ) zu.*
- ***einander gegenseitig*** is felt by many to be pleonastic. Preferred: *beeinflussen sich gegenseitig* or *beeinflussen einander*.
- **With prepositions** *einander* fuses into adverbs: *nebeneinander, durcheinander, aneinander, aufeinander, miteinander*.
- **Reference.** *einander* refers preferably to the nearest preceding possible antecedent: *Die Gastgeber stellten die Gäste **einander** vor*. With transitive verbs + preposition, the Akkusativ object dominates: *verbanden die Seile **miteinander*** (the ropes).

### Possessive Artikelwörter and Pronomen

#### Two feature sources: stem and ending

A possessive has a **double nature** (↑368, ↑369):

- **The stem is pronominal.** It encodes the possessor: person, number and, in the 3rd person Singular, gender. Each personal pronoun has a matching possessive.
- **The ending is that of an Artikelwort.** It agrees with the following noun in Kasus, Numerus and Genus, and the possessive occupies the Artikelwort position before attributive adjectives (*mein silberner Löffel*).

| Possessor | Personal pronoun | Possessive stem |
|---|---|---|
| 1. Sg | ich | mein- |
| 2. Sg | du | dein- |
| 3. Sg Maskulinum | er | sein- |
| 3. Sg Femininum | sie | ihr- |
| 3. Sg Neutrum | es | sein- |
| 1. Pl | wir | unser- |
| 2. Pl | ihr | euer- / eur- |
| 3. Pl | sie | ihr- |
| Höflichkeitsform | Sie | Ihr- (from the examples *das Ihre, ein Ihriger Brief*, ↑371) |

(↑368)

**Choosing the stem** follows the rules for pronoun agreement (↑351):

- Take person, number and gender from the possessor's antecedent: *Otto … **seinen** Ausweis*; *Ich … **meinen** Ausweis*.
- Possessor *man* → *sein* (fixed masculine: *seine/\*ihre eigene Hand*).
- Possessor *jemand* → normally *sein* (inherently Maskulinum, ↑346). With female referents, feminine agreement of following pronouns is attested (*hier ist jemand, die weiß, worüber sie schreibt*, ↑351), so *ihr* cannot be ruled out there.

Examples of stem + agreeing ending: *Dort liegen **mein** Löffel und **meine** Gabel. Ich nehme **meinen** Löffel und **meine** Gabel. Ich greife nach **meinem** Löffel und **meiner** Gabel* (↑368).

**A possessive replaces the definite article.** It marks the noun phrase as definite, so it cannot combine with the article: *das Buch von Otto → sein Buch*, not *\*das sein Buch*. For an indefinite reading a paraphrase is needed: *eines von seinen Büchern, eines seiner Bücher* (↑368).

#### Inflection as Artikelwort

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | mein (Löffel) | mein**e** (Gabel) | mein (Messer) | mein**e** (Sachen) |
| Akkusativ | mein**en** (Löffel) | mein**e** (Gabel) | mein (Messer) | mein**e** (Sachen) |
| Dativ | mein**em** (Löffel) | mein**er** (Gabel) | mein**em** (Messer) | mein**en** (Sachen) |
| Genitiv | mein**es** (Löffels) | mein**er** (Gabel) | mein**es** (Messers) | mein**er** (Sachen) |

(↑369)

All possessives inflect exactly like *mein*. This is the adjectival pattern in its ending-less variant: zero ending in the Nominativ Singular Maskulinum and the Nominativ/Akkusativ Singular Neutrum (↑355, ↑369). For *unser* and *euer* see the e-elision rules below.

#### Forms without a following inflected word (elliptic / pronominal)

If **no word in the same case follows** the possessive, it takes the full *dieser* endings in the otherwise ending-less cells as well (↑370). The noun has been omitted to avoid repetition (ellipsis, ↑1417, ↑1521–1522):

- *Das ist nicht dein Löffel, sondern **meiner**.*
- *Mein Freund und **deiner** kennen sich.*
- *… und **unseres**, dass uns die Zeit davonrennt.*

Two exceptions keep the zero form:

- before an inflected adjective: *nicht sein altes Buch, sondern **sein** neues*;
- in coordination before the noun: ***Mein** oder dein Vorschlag wird sich durchsetzen.*

Resulting paradigm for the elliptic/pronominal possessive *(compiled from ↑355 and ↑370)*:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | mein**er** | mein**e** | mein**es** / mein**s** | mein**e** |
| Akkusativ | mein**en** | mein**e** | mein**es** / mein**s** | mein**e** |
| Dativ | mein**em** | mein**er** | mein**em** | mein**en** |
| Genitiv | (mein**es**) | (mein**er**) | (mein**es**) | (mein**er**) |

- **Short *-s*.** The Nominativ/Akkusativ Neutrum can shorten *-es* to *-s* for forms in *…ein*: *Mein Glas ist noch halb voll, aber **deines/deins** schon halb leer* (↑370, ↑355). The Duden states the shortening only for forms in *…ein* (*mein, dein, sein, kein, ein*). It says nothing about *unsers, euers/eurs, ihrs*.
- **Genitiv in brackets.** The Genitiv cells are bracketed because the Genitiv in *-es* can mostly no longer stand without a following inflected word (↑356).
- **Alternatives with the definite article.** Instead of the ending-ful Artikelwort, a definite article + possessive adjective can be used: *Das ist nicht dein Löffel, sondern **meiner** / **der meine** / **der meinige*** (↑370; see "Possessive adjectives" below).

The Duden's own classification is not uniform here. The overview table labels *Das ist meins!* a Possessivpronomen (↑350). ↑371 analyses *meines/meins* as an Artikelwort in elliptic use and says that possessive pronouns in the narrow sense "do not seem to occur in German". The forms are the same either way.

#### *unser* and *euer*: e-elision

*unser* and *euer* follow the same rules as adjectives in *-er* (↑370, ↑493):

- Before the endings ***-e, -es, -er*** the stem's *-e-* can be dropped: *unsere/unsre Mutter; unseres/unsres Nachbarn; unserer/unsrer Eltern.*
- Before ***-em, -en*** either the stem's *-e-* or the ending's *-e-* can be dropped: *unserem/unsrem/unserm Vater; eueren/euren/euern Haushalt.* (Only one of the two can go.)
- **Standard preference:** for *unser* the unelided forms predominate (*unsere, unserem*); for *euer* the forms with the stem *-e-* dropped predominate (*eure, eurem*).

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | unser | unser**e** / unsr**e** | unser | unser**e** / unsr**e** |
| Akkusativ | unser**en** / unsr**en** / unser**n** | unser**e** / unsr**e** | unser | unser**e** / unsr**e** |
| Dativ | unser**em** / unsr**em** / unser**m** | unser**er** / unsr**er** | unser**em** / unsr**em** / unser**m** | unser**en** / unsr**en** / unser**n** |
| Genitiv | unser**es** / unsr**es** | unser**er** / unsr**er** | unser**es** / unsr**es** | unser**er** / unsr**er** |

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | euer | eur**e** / euer**e** | euer | eur**e** / euer**e** |
| Akkusativ | eur**en** / euer**en** / euer**n** | eur**e** / euer**e** | euer | eur**e** / euer**e** |
| Dativ | eur**em** / euer**em** / euer**m** | eur**er** / euer**er** | eur**em** / euer**em** / euer**m** | eur**en** / euer**en** / euer**n** |
| Genitiv | eur**es** / euer**es** | eur**er** / euer**er** | eur**es** / euer**es** | eur**er** / euer**er** |

(Tables compiled from the rule in ↑370. In each cell, the form that predominates in the standard is listed first.)

The same alternation applies to the elliptic forms (*unseres/unsres*, *eurer*) and to the possessive adjectives (*die unseren / die unsrigen*, ↑371).

#### Genitiv Maskulinum/Neutrum

**Standard: only *-es***. *-en* is spreading, especially in fixed phrases (↑370, ↑356, ↑1534):

- *\*Die Launen **meinen** Bruders* → standard ***meines** Bruders*.
- *Jugendliche **unseren** Alters* is attested but "standardsprachlich noch nicht allgemein anerkannt" (↑356).

#### Combinations with *all, alle, dieser, jener*

When *all, alle, dieser, jener* combine with a possessive Artikelwort, **they do not affect its inflection** (↑370, ↑348). The possessive keeps its own endings, and the following adjective is strong or weak according to the possessive:

- *dieser **mein** ganz**er** Besitz* (ending-less *mein* → strong *ganzer*);
- *all **meines** Besitzes*; *mit aller **meiner** Kunst*;
- *diesem **ihrem** eigentlich**en** Leben*; *diese **seine** Worte*.

#### Coordination

Possessives can be coordinated with each other and with Genitiv attributes: *in meiner oder deiner Wohnung; in deiner oder Sabines Wohnung* (↑371, ↑1274). Before the noun, the first conjunct stays ending-less where the cell has a zero ending: *mein oder dein Vorschlag* (↑370).

#### Possessive adjectives: *der meine, der meinige*

In elliptic use the possessive also appears **after the definite article or another Artikelwort**. It is then a possessive adjective and **inflects exactly like an ordinary attributive adjective** (weak after *der*; ↑488–491), sometimes with the derivational suffix *-ig* (↑371):

- *Das ist nicht mein Buch, sondern **meines/meins*** (Artikelwort) / ***das meine** / **das meinige*** (article + possessive adjective).
- *Die Bäume im Nachbargarten blühen schon, **unsere** / **die unseren** / **die unsrigen** sind noch nicht so weit.*
- *… hätte er **den seinen** garantiert noch gehabt.*
- *aber **die deinigen** tue mit Fleiß.*

Nominalized possessive adjectives are capitalized in the Duden's examples:

- *das **Ihre** beigetragen; das **Ihrige** dazu getan; die **Seinen**; die **Seinigen**; das **Unsrige**; Ewig der **Deine**!* (↑350, ↑371)

Status of other uses (↑370, ↑371):

| Construction | Status | Example |
|---|---|---|
| *-ig* form before a noun, mostly with an indefinite noun phrase (strong ending after *ein*) | Formerly Upper German; today at most in consciously literary style | *ein unsrig**er** Sprachbildner; ein Ihrig**er** Brief; lauter meinig**e** Verwandte; der meinige Freund* |
| Predicative possessive | Dated or elevated (*veraltend/gehoben*) | *Aber der Stoff ist doch **mein**. Du bist **unser**.* |
| ↳ standard alternative | Standard | *Der Stoff **gehört** doch **mir**.* |
| ↳ regional alternative | Central and Upper German, mostly spoken | *Der Stoff **ist** doch **mir**.* |
| Postposed possessive, always ending-less | Earlier German; today only consciously archaizing | *Vater **unser**; in die Hände **dein**; Schöne Schwester **mein*** |

### Demonstrative Artikelwörter and Pronomen

#### Inventory

German demonstratives: ***der/die/das; dieser; jener; derjenige; derselbe*** (↑372).

- **Demonstrative adjectives** come close to them: *folgender, obiger, ersterer, letzterer, besagter, fraglicher, selbiger*. Some are already used without the definite article: *Zudem enthält **besagter** Artikel …* next to *Der **besagte** Artikel …*; *Nicht **Ersterer** ist mein Ahnherr, sondern **Letzterer**!* next to *der erstere … der letztere* (↑372, ↑378). They inflect like adjectives: strong without an article, weak after one (see the Adjektiv section).
- ***solche*** is treated under the indefinites (↑432, part II).
- ***selbst/selber*** are particles, not pronouns, and invariable (↑381).

#### *der/die/das* as demonstrative

**Function.** *der/die/das* is a demonstrative when it points (ana- or katadeictically; the Duden's examples mark it as stressed, *ˈdem, ˈden, ˈdie*): *Mit **dem** Kerl will ich nichts mehr zu tun haben. Wir wählen nicht einfach **die** (= diejenige) Firma, die …*. With a purely phoric function it is the definite article (↑373, ↑383–400). Used alone it is a Demonstrativpronomen: ***Das** haben wir vorausgesehen.*

Often either a personal or a demonstrative pronoun can be used (↑373):

- *Ich weiß **es** nicht. / **Das** weiß ich nicht.*
- *Ich habe **ihr** nichts gesagt. / **Der** habe ich nichts gesagt.*
- *ich habe **sie** nie gesehen / **die** habe ich nie gesehen.*

**Forms.** The stem is a bare *d-*, so most forms are monosyllabic (*d-er, d-as, d-em*). There are also disyllabic **long forms** (*Langformen*) (↑374).

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| **Artikelwort** (followed by an inflected word in the same case) | | | | |
| Nominativ | d**er** Löffel | d**ie** Gabel | d**as** Messer | d**ie** Sachen |
| Akkusativ | d**en** Löffel | d**ie** Gabel | d**as** Messer | d**ie** Sachen |
| Dativ | d**em** Löffel | d**er** Gabel | d**em** Messer | d**en** Sachen |
| Genitiv | d**es** Löffels | d**er** Gabel | d**es** Messers | d**er** Sachen |
| **Pronoun / elliptic** (no inflected word in the same case follows) | | | | |
| Nominativ | d**er** | d**ie** | d**as** | d**ie** |
| Akkusativ | d**en** | d**ie** | d**as** | d**ie** |
| Dativ | d**em** | d**er** | d**em** | d**enen** (long) |
| Genitiv | d**essen** (long) | d**erer**, d**eren** (long) | d**essen** (long) | d**erer**, d**eren** (long) |

(↑374; long forms marked *(long)*.)

**Rule for the long forms:** they are used **when no further inflected word in the same case follows** (↑374), that is:

- (a) in pronominal use: *Mit den Leuten rede ich nicht mehr → Mit **denen** rede ich nicht mehr.*
- (b) in elliptic use as an Artikelwort, with the noun omitted: *nicht mit den Vertretern der Firma X, sondern mit **denen** der Firma Y.* What follows (*der Firma Y*) is not in the same case.

In the other cells pronoun and article are identical: *Mit **dem** rede ich nicht mehr!*, *Der habe ich nichts gesagt.*

The same contrast holds for *wer/was* (*wessen*) and for the relative pronoun (*dessen, deren, denen*; ↑356, ↑375, ↑402).

#### The Genitiv forms *dessen, deren, derer*

These rules (↑375, ↑376) also cover the relative pronoun, because demonstrative and relative behave alike here (↑402).

##### *dessen/deren* before a noun (prenominal Genitiv attribute)

Like a possessive, *dessen* and *deren* can stand before a noun (↑375):

- Demonstrative: *Peter begrüßte seine Schwester und **deren**/ihren Mann.*
- Relative: *bei ihrer Freundin, **deren** Mann früh gestorben war; der Betrieb, **dessen** Chef …*

Rules:

- **Choice of form:** *dessen* if the possessor is Maskulinum/Neutrum Singular, *deren* if it is Femininum Singular or Plural.
- **No agreement with the following noun.** Unlike possessives, *dessen/deren* keep their own Genitiv case. They are not inflected for the case, number or gender of the noun they precede.
- **A following adjective is strong.** *dessen/deren* do not trigger weak inflection; only strong forms are correct (↑375, ↑1526):
  - *mit Gabriela und deren best**er** Freundin* (not *deren \*besten*, not *\*derer \*besten*)
  - *mit Klaus und dessen neu**em** Freund* (not *dessen \*neuen*, not *\*dessem \*neuen*)
  - *nach Margot und deren klein**em** Kind* (not *deren \*kleinen*, not *\*derem \*kleinen*)
  - *alle diejenigen, deren Liebst**e** sehr krank sind* (not *deren \*Liebsten*)
  - relative: *dessen neuest**e** Sendungen; in dessen oberst**em** Stockwerk* (not *\*dessem \*obersten*); *von dessen Geliebt**er** Nacktfotos* (not *dessen \*Geliebten*)
- **Alternation with the possessive.** In demonstrative use, *dessen/deren* and the possessive are usually interchangeable. **Both are standard**, and each has its own adjective inflection: *von Paul und **dessen** größer**em** / **seinem** größer**en** Bruder*; *die Stadt und **deren** zahlreich**e** / **ihre** zahlreich**en** Hochhäuser* (↑375).
- **Reference differs.** Demonstrative *dessen/deren* **cannot refer to the subject**: *Otto fand **dessen** Schlüssel* = someone else's key; *Otto fand **seinen** Schlüssel* = his own or someone else's. This is used for disambiguation: *Grete verabschiedete sich von Regine und **deren** Mann* (Regine's) vs *ihrem Mann* (ambiguous) (↑375).
- **Partitive *deren* before numerals** (Plural only): *oben nur noch **deren** zwei; es hat **deren** viele.* Colloquially *zwei davon*, or the bare numeral (↑375).

##### *derer* vs *deren* elsewhere

*dessen, deren, derer* also occur as Genitiv objects, after prepositions and (demonstrative only) as postposed Genitiv attributes. A 19th-century purists' rule allowed *derer* only as a forward-pointing (katadeictic) demonstrative. **It never took hold.** In anaphoric use *derer* is actually the more frequent form, partly at a ratio of 10:1 (↑376).

Current distribution (↑376):

| Position | Form |
|---|---|
| **Prenominal**: before a noun or numeral; as a partitive attribute preceding its head, even when separated from it; before a postposed preposition | **only *deren*** |
| **Katadeictic** (pointing forward, typically to a following relative clause) | **only *derer*** |
| Everything else (anaphoric Genitiv object, after a preposition; also relative pronoun as Genitiv object or after a preposition) | ***derer* or *deren*** |

Examples:

- **Postposed Genitiv attribute, katadeictic:** *Der Verlust all **dessen**, was …; auf Kosten **derer**, die schon jetzt Not leiden.*
- **Genitiv object:**
  - anaphoric: *damit sich Angreifer **dessen** nicht bemächtigen können; wo immer er **derer** habhaft werden konnte / wo er **deren** habhaft werden kann*;
  - katadeictic: *entsinne mich **dessen**, was …; bemächtigte sich **derer**, die am alten Staat hingen*;
  - relative: *dessen er sich … entsinnen wird; Zaubersprüche, **derer** er sich nicht mehr entsinnen konnte; Heimatstadt, **deren** er sich noch gut entsinnen konnte*.
- **After prepositions:**
  - anaphoric: *innerhalb **dessen**; außerhalb **derer***;
  - katadeictic: *außerhalb **dessen**, was …; inmitten **derer**, die …*;
  - relative: *außerhalb dessen; innerhalb **derer**; inmitten **derer**; innerhalb **deren***.
- **Separated partitive attribute** (elevated literary language): only *deren*: *1864 gibt es **deren** nur noch zwei; es waren **deren** nicht viel; es gibt **deren** noch einige.*
- **Before a postposed preposition** (rare): only *deren*: ***deren** ungeachtet.*

Caveat: katadeictic *derer* is first read as a Plural. For a feminine Singular the Duden recommends a noun instead: *Er erinnerte sich **derer** nicht mehr, die ihn angesprochen hatte* → better *der Frau …, die …* (↑376).

##### Compounds with *wegen, willen, halben*

These have fused into adverbs with a linking *-t-* (↑376): ***dessentwegen**, **derentwegen**, um **derentwillen**, **derenthalben***. Compare *meinetwegen, um ihretwillen* (↑363).

**Colloquially**, a preposed *wegen* + Dativ is used instead: *wegen **denen**; das Tier, wegen **dem** ich gekommen war; die Erkrankung, wegen **der** Sie …* (↑376).

#### Other points on *der/die/das*

(↑377)

- ***der/die/das* + *hier/dort/da*** does the work of *dieser/jener*: *Das hier gefällt mir besser als das dort.*
- **Reinforcement with *eben, genau*:** *in **ebendem** Moment* (written as one word); *Genau das …*.
- **Replacing impersonal *es*** by *das* adds intensity: ***Das** blitzt und donnert ja unheimlich!*
- **Reference to persons** with demonstrative *der/die/das* is often felt to be pejorative (*Den habe ich in Berlin getroffen*). This does not apply to *das* as the subject of a copula sentence (*Das ist meine Mutter*) or as a predicative (*der dritte wird **das** bald auch sein*).
- **Doubling** names something deliberately left unspecified: *Ich bin **der und der**. Ich habe **die und die** getroffen.* Contrasting pairs express vagueness: *dies und das*.
- **For things,** preposition + demonstrative is often replaced by a Präpositionaladverb: *mit dem / damit; an das / daran* (↑858–863).

#### *dieser* and *jener*

**Meaning.** *dieser* points to what is nearer, *jener* to what is farther. The contrast is fading: *der/die/das* or neutral *dieser* + *hier/da/dort* replace it, and *jener* is rare in colloquial speech. Traditionally, in text reference *dieser* = the last mentioned and *jener* = the first mentioned. Because readers often no longer decode this, *ersterer/letzterer* are used instead (↑378).

**Forms.** *dieser* and *jener* inflect identically, following the *dieser* pattern (see the table under "Adjectival pattern, prototype *dieser*"): *jen**er**, jen**e**, jen**es**; jen**en**, jen**em**, jen**er*** (↑379, ↑355).

- **No difference between Artikelwort and pronoun use** (↑379).
- **Short form *dies*** for the Neutrum Nominativ/Akkusativ *dieses*. Today it is used mainly as a pronoun: ***Dies** ist ein gutes Zeichen; erkennen Sie **dies** an den …*. It also occurs as an Artikelwort: *Wie sollen wir denn **dies** merkwürdige Wort verstehen?* (in this example the adjective is weak) (↑379).
- **Reinforcement:** *dieses Buch hier, jenes Buch dort, aus **ebendiesem** Grund* (↑379).
- **After *all, alle*,** *dieser/jener* keep their normal endings: ***all diese** fremdartigen Ausdrücke; wegen **aller dieser** Gründe; **alles jenes*** (↑379, ↑348).
- **Neutrum forms** refer to persons, predicatives and whole clauses: ***Dies** ist Johanna. … ihre jüngere Schwester will **dies** auch werden* (↑379, ↑352).
- **Genitiv Maskulinum/Neutrum:** standard *dieses*. *diesen* occurs when the noun has Genitiv *-s*: *am Ersten **dieses/diesen** Monats; eine Waffe **dieses/diesen** Kalibers*. Per ↑356 the *n*-form is not yet generally accepted in the standard (↑379, ↑356, ↑1534).
- ***jener* for *derjenige*** before a restrictive relative clause is standard today: *just **jene** drei Regierungsvertreter, die …; dass **jene**, die das Festival realisieren, …* (↑380).

#### *derjenige*

**Structure.** *derjenige* is syntactically *der/die/das* + an adjectival part *-jenige*, written as one word because there is only one main stress, on *der/die/das*. **Each part inflects separately: *der/die/das* like the definite article, *-jenige* like a weak adjective** (↑380, ↑488–491, ↑1518–1519). The Duden gives *derjenige → denjenigen, demjenigen …; diejenige → derjenigen …*. Full paradigm *(derived from that rule; weak adjective endings per the Adjektiv section)*:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | d**er**jenig**e** | d**ie**jenig**e** | d**as**jenig**e** | d**ie**jenig**en** |
| Akkusativ | d**en**jenig**en** | d**ie**jenig**e** | d**as**jenig**e** | d**ie**jenig**en** |
| Dativ | d**em**jenig**en** | d**er**jenig**en** | d**em**jenig**en** | d**en**jenig**en** |
| Genitiv | d**es**jenig**en** | d**er**jenig**en** | d**es**jenig**en** | d**er**jenig**en** |

The first part takes the **article** forms, never the pronominal long forms, although *derjenige* is often used as a pronoun: *denjenigen* (Dativ Plural), *desjenigen*, *derjenigen*.

**Use.** *derjenige* is both Artikelwort and pronoun. It points forward to an attribute, typically a restrictive relative clause or a PP: ***Derjenige** mit dem roten Hemd …; **Derjenige** Schüler, der …; **Diejenige**, die das getan hat, …* (↑380).

- Plain *der/die/das* can do the same job. *derjenige* is heavier but more emphatic, and it marks the relative clause as restrictive (*diejenigen Bücher, die beschädigt waren*).
- Pronominal *derjenige* + relative clause can often be replaced by a free relative with *wer*: *Derjenige, der … → Wer …*.
- *derjenige, welcher* survives only as a jocular colloquial ellipsis (*Ah, du bist derjenige, welcher!*).

#### *derselbe*

**Structure.** *derselbe* is *der/die/das* + the adjectival part *selbe*. **Each part inflects separately: *der/die/das* like the article, *-selbe* like a weak adjective** (↑381): *derselbe → denselben, demselben …; dieselbe → derselben …*. Full paradigm *(derived as for derjenige)*:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | d**er**selb**e** | d**ie**selb**e** | d**as**selb**e** | d**ie**selb**en** |
| Akkusativ | d**en**selb**en** | d**ie**selb**e** | d**as**selb**e** | d**ie**selb**en** |
| Dativ | d**em**selb**en** | d**er**selb**en** | d**em**selb**en** | d**en**selb**en** |
| Genitiv | d**es**selb**en** | d**er**selb**en** | d**es**selb**en** | d**er**selb**en** |

Variants and special uses (↑381):

- **Contraction with prepositions.** The first part can fuse with a preposition by the same rules as the simple article (↑924–929). The two parts are then written separately: *in **demselben** Haus* / ***im selben** Haus*; ***zur selben** Zeit*; ***ans selbe** gedacht* next to *an **dasselbe** gedacht*. The bond between the parts is looser than in *derjenige*, so separately written forms are often seen.
- ***ein und derselbe*** (Singular only, reinforcing). *ein* is mostly **not inflected**: *die Wiederholung **ein und derselben** Tätigkeit in **ein und derselben** Weise*. Inflected *einer und derselben* also occurs (*nicht in **einer und derselben** Batterie*) (↑381, ↑447).
- **Reinforcement with *eben*:** ***ebendasselbe*** (one word).
- ***derselbige*** is obsolete and sounds archaic-comic: *um **dasselbige** Tischchen*.
- **Article-less *selb-* and *selbig-*** occur occasionally. They then take **strong adjective endings**: *bei selb**em** Wärmeempfinden; in selb**er** Nacht; unter selb**en** Bedingungen; Selbig**er** Fall …*. Dialectal *sell-* means *jener* (*In sellem kalde Winder*, Palatinate).
- ***derselbe* vs *der gleiche*:** a meaning choice, not a form choice. *derselbe* stresses identity of the individual, *der gleiche* identity of kind; often interchangeable (*Alle sagen das Gleiche / dasselbe*) (↑382).
- **Anaphoric *derselbe*** for a just-mentioned noun is archaic and heavy: *wurden **dieselben** (today: sie, diese) auf Horden gelagert* (↑382).

#### *solcher*, *selbst/selber*

- ***solcher***: the Duden treats it under the indefinites (↑432; part II). From this part: *solch* + indefinite article does not influence the article's inflection (*solch ein Unterschied*), and *ein solcher* is a possible combination (*ein solches Buch*) (↑348).
- ***selbst/selber***: invariable particles (↑381, ↑873); see the *selbst/selber* subsection under Reflexivpronomen.

### Notes for the analyzer

#### (a) Information needed to determine the form

1. **Syntactic use: Artikelwort or pronoun/elliptic.** Concretely: does an inflected word in the same case follow immediately (a noun or an inflected adjective)?
   - It decides zero vs full ending for the *ein/kein/mein* type: *mein* vs *meiner/meins*, but *sein neues* (↑355, ↑370).
   - It decides short vs long form for *der/die/das*: *den/denen, des/dessen, der/deren/derer* (↑374).
   - It decides whether a Genitiv in *-es* can stand at all (↑356).
2. **For an Artikelwort:** Kasus, Numerus, Genus of the head noun (↑351). For a possessive, additionally **person, number and (3rd Sg) gender of the possessor** for the stem (↑368).
3. **For a pronoun:** person, number and gender of the antecedent; without one, the semantic rules (generic → Maskulinum, *man* → fixed Maskulinum, etc.). **Kasus comes from the pronoun's own function** (↑351).
4. **Reflexive vs personal pronoun (3rd person only, since 1st/2nd forms coincide):**
   - Is the antecedent in the same Teilsatz?
   - Is the antecedent not more marked in case than the reflexive (Nom < Akk < Dat < Gen < PP)?
   - In imperative, infinitive and participle constructions the antecedent is the implicit subject (↑365, ↑367).
5. **Akkusativ vs Dativ** for *mich/mir, dich/dir* (and *ihn/ihm, sie/ihr, sie/ihnen*): the verb's or preposition's case government. Note that reflexive verbs differ: *ich wasche mich* vs *ich wasche mir den Rücken* (↑366).
6. **For *derer/deren*:** position. Prenominal → *deren*; katadeictic → *derer*; otherwise free (↑376).
7. **For *dessen/deren* + noun:** gender/number of the **possessor**, not of the following noun. The following adjective is strong (↑375).
8. **For the Genitiv Maskulinum/Neutrum:** which Artikelwort class (*der*, *dieser/jener*, ein-type vs others) and whether the noun has Genitiv *-s* (↑356).
9. **After prepositions:** whether the referent is a thing (Präpositionaladverb preferred) or a person (↑363, ↑377).

#### (b) Syncretisms and ambiguities (form → several analyses)

- ***dieser* pattern:**
  - *-e*: Nominativ/Akkusativ Femininum and Plural.
  - *-er*: Nominativ Maskulinum, Dativ Femininum, Genitiv Femininum, Genitiv Plural.
  - *-en*: Akkusativ Maskulinum, Dativ Plural, and Genitiv Maskulinum/Neutrum for *mancher*-type words.
  - *-em*: Dativ Maskulinum/Neutrum.
  - *-es*: Nominativ/Akkusativ Neutrum, Genitiv Maskulinum/Neutrum (↑355).
- **ein-type zero form:** Nominativ Maskulinum or Nominativ/Akkusativ Neutrum (*mein, kein, unser*).
- ***der***: Nominativ Maskulinum (article/pronoun), Dativ Femininum (article and pronoun), Genitiv Femininum, Genitiv Plural (article only). *den*: Akkusativ Maskulinum or Dativ Plural (article only; the pronoun's Dativ Plural is *denen*). *das, die*: Nominativ = Akkusativ. Also class ambiguity (definite article / demonstrative / relative) (↑350, ↑374).
- ***deren/derer***: Genitiv Femininum Singular or Genitiv Plural. *dessen*: Genitiv Maskulinum or Neutrum (↑374).
- **Personal pronoun:**
  - *sie*: Nominativ/Akkusativ Femininum Singular, Nominativ/Akkusativ Plural, and (capitalized) polite *Sie*. Sentence-initially, *Sie* can be any of these.
  - *ihr*: Dativ Femininum Singular, Nominativ 2nd Plural, and the possessive stem *ihr* (Nominativ Maskulinum / Nominativ/Akkusativ Neutrum).
  - *ihm*: Dativ Maskulinum or Neutrum. *es*: Nominativ or Akkusativ. *seiner*: Genitiv Maskulinum or Neutrum.
  - *ihrer*: Genitiv Femininum or Plural (and polite *Ihrer*).
  - *uns, euch*: Akkusativ or Dativ, personal or reflexive (↑363, ↑366).
- **Personal Genitiv vs possessive:**
  - *meiner, deiner, seiner, ihrer*: personal Genitiv, or possessive Dativ/Genitiv Femininum, Genitiv Plural, or elliptic Nominativ Maskulinum (*sondern meiner*).
  - *unser, euer*: personal Genitiv or ending-less possessive (↑350, ↑363).
- ***sich***: Akkusativ or Dativ, any gender, Singular or Plural, 3rd person or polite *Sie* (↑366). ***einander***: Akkusativ or Dativ, any person (↑366).
- **Neutral *das/es/dies/welches*** as copula subject does not reflect the gender or number of the predicative (*Das sind meine Kinder*), so gender agreement cannot be checked there (↑352).
- **Dativus ethicus** (*Du bist mir ein Schlingel*): a Dativ with no governing verb or preposition (↑359).

#### (c) Several correct forms (all must be accepted)

- **Elliptic Neutrum:** *meines/meins, deines/deins, seines/seins, keines/keins, eines/eins* (Nominativ/Akkusativ only; ↑355, ↑370).
- **Elliptic possessive:** *meiner / der meine / der meinige* (also *die unseren / die unsrigen / unsere*) (↑370, ↑371).
- ***unser/euer* e-elision:**
  - *unsere/unsre*;
  - *unseren/unsren/unsern*; *unserem/unsrem/unserm*;
  - *unseres/unsres*; *unserer/unsrer*;
  - the same for *euer* (*eure/euere, euren/eueren/euern* …) (↑370).
- **Personal Genitiv:** *unser/unserer*, *euer/eurer* (↑363).
- ***-wegen/-willen* compounds:** *unseretwegen/unsertwegen/unsretwegen*; *um euretwillen/euertwillen* (↑363).
- ***derer/deren***: interchangeable except in prenominal (*deren* only) and katadeictic (*derer* only) positions (↑376).
- ***dessen/deren* vs possessive:** *deren/ihren Mann*; *dessen größerem / seinem größeren Bruder*. Both are correct; note the different adjective ending (↑375).
- ***dieses/dies*** (Nominativ/Akkusativ Neutrum), especially as a pronoun (↑379).
- **Copula subjects:**
  - *das/es/dies/sie ist meine Chefin*;
  - *Es/Das/Dies/Sie sind meine Kinder*;
  - *Welches/Welcher ist der größte Tisch?*;
  - *beides/beide* (↑352).
- **Personal vs demonstrative pronoun:** *Ich habe ihr / Der habe ich nichts gesagt* (↑373).
- ***sich/ihm*** in PPs (*bei sich/ihm im Büro*); *auf sie/sich* in Akkusativ mit Infinitiv when unstressed (↑367).
- **Reciprocity:** *sich / sich gegenseitig / einander* (↑366).
- ***derselbe* forms:** *in demselben / im selben*; *an dasselbe / ans selbe* (↑381); *ein und derselben / einer und derselben* (↑381).
- ***derjenige, der … / jener, der …*** (↑380).
- **Genitiv Maskulinum/Neutrum of *jeder, welcher, mancher* etc.** when the noun has *-s*: *jedes/jeden Schülers, welches/welchen Alters* (↑356).
- **Prepositional phrase:** *mit ihm / damit*, *für es / dafür*. For things the Präpositionaladverb is preferred (*für es* is avoided); for persons the pronoun is required (↑363).

#### (d) Typical wrong forms (good distractors)

- **Ending-less forms in pronominal use:** *\*mein, \*kein, \*dein* instead of *meins/meiner, keins/keiner, deins/deiner* (*sondern \*mein*) (↑355).
- **Short *-s* in the Genitiv:** *Aussage \*eins der Zeugen* → *eines* (↑355).
- ***-en* Genitiv on ein-type words and on *dieser/jener/der*:** *\*meinen Bruders, \*keinen Blickes*. Treat *diesen Monats, meinen Alters* with care: the Duden calls them not yet generally accepted rather than simply wrong, so do not mark them as definitely wrong unless the exercise targets the standard (↑356, ↑370).
- ***-en* Genitiv before a noun without *-s***, e.g. *\*jeden Studenten* (Genitiv) → only *jedes Studenten* (↑356).
- **Standalone *-es* Genitiv:** *der Einsatz \*jedes* → *eines jeden* (↑356).
- **Short article form instead of the long pronoun form:** *Mit \*den rede ich nicht mehr* → *denen*; *ich entsinne mich \*des, was …* → *dessen*. Derived as the converse of ↑374; pronominal *des* survives only in relics (↑356).
- **Long form as an article before a noun of the same case:** *mit \*denen Leuten* → *den Leuten* (converse of ↑374).
- **Agreement errors after *dessen/deren*:** *\*dessem, \*derem* (*\*dessem neuen*), and weak adjectives after them (*deren \*besten Freundin, dessen \*neuen Freund*) (↑375).
- ***derer* in prenominal position** (*\*derer besten Freundin*, *mit Regine und \*derer Mann*), and *deren* in katadeictic position (*auf Kosten \*deren, die …*) (↑375, ↑376).
- **Akkusativ/Dativ confusions:** *mich/mir, dich/dir, ihn/ihm, sie/ihr, sie/ihnen* (*Ich wasche mich* / *Ich wasche mir den Rücken*) (↑362, ↑366).
- **Personal for reflexive in the 3rd person,** and vice versa, where binding is unambiguous: *Otto bewunderte \*ihn* (meaning himself) → *sich* (↑365).
- ***sich einander*** for one Satzglied (↑366).
- **Akkusativ reflexive in predicatives:** *\*sich selbst sein, \*mich selbst sein* outside Upper German → *er selbst, ich selbst* (↑367).
- **Feminine possessive with *man*:** *\*ihre eigene Hand* → *seine* (↑351).
- **Wrong possessor stem:** *sein* vs *ihr* confusion (Femininum Singular or Plural possessor → *ihr*; Maskulinum/Neutrum → *sein*) (↑368).
- **Article + possessive Artikelwort:** *\*das sein Buch* (↑368).
- ***derjenige/derselbe* with long or strong forms:** *\*denenjenigen, \*dessenselben, \*demjenige, \*denselbe*. These are derived from ↑380–381 (article + weak adjective), not cited by the Duden.
- **Double e-elision in *unser/euer*:** *\*unsrn, \*unsrm* (only one *e* may be dropped, ↑370). This is derived from the rule, not cited.
- **Colloquial *wegen* + Dativ** (*wegen mir, wegen dem*) is colloquial, not wrong as such. Do not use it as a "wrong" distractor where colloquial forms are accepted. The standard equivalents are *meinetwegen, dessentwegen* (↑363, ↑376).

## Artikelwörter und Pronomen II: definite article, relative, interrogative, indefinites, indefinite article

This section covers §2.7–2.11 of the Artikelwörter/Pronomen chapter (↑383–455): the definite article *der/die/das*, the relatives, the interrogatives, the Indefinita, and the indefinite article *ein*. It relies on the general inflection patterns set out in Part I (§2.2), which are only referred to here:

- **dieser pattern** (adjektivische Flexion of Artikelwörter/Pronomen, ↑355), including the Genitiv Singular Maskulinum/Neutrum variant in *-en* (↑356);
- **ein/kein/mein pattern** (the same endings, but endungslos in Nominativ Singular Maskulinum and Nominativ/Akkusativ Singular Neutrum when an inflected word follows, ↑355);
- **substantivische Flexion** (no endings except, where it exists, a Genitiv in *-s*; prototype *jedermann*, ↑357);
- the long forms *dessen, deren, derer, denen* of demonstrative *der/die/das* and the *deren/derer* rules (↑374–376);
- the Artikelwort/Pronomen distinction and the permitted combinations of Artikelwörter (↑348, 350).

How a following adjective inflects (strong/weak) after each of these words is governed by the Wortgruppenflexion rules in the Kongruenz chapter (↑1518–1529, written up in the Adjektiv section). Where the Duden makes a word-specific statement, it is repeated below with its Randnummer.

Three passages from outside this chapter are written up here because the chapter hands them off and no other section covers them: preposition–article fusion (chapter "Die Präposition", ↑924–929), adjectives after *jemand/niemand/wer* (chapter "Kongruenz", ↑1586) and the gender/number of relative pronouns (chapter "Kongruenz", ↑1588–1600). They are marked where they are used.

### Abbreviations used in this section

| Label | Meaning |
|---|---|
| **D-pattern** | dieser pattern (↑355). Endings: see the table in [Indefinita: the dieser-type words](#the-dieser-type-indefinites). |
| **D-pattern with -en-Genitiv** | as D-pattern, but Genitiv Singular Maskulinum/Neutrum is *-es* or *-en*; *-en* only if the noun carries Genitiv *-(e)s* (↑356) |
| **E-pattern** | ein/kein pattern as Artikelwort (endungslos in Nom. Sg. Mask. and Nom./Akk. Sg. Neutr., ↑355, 448) |
| **E-pronominal** | ein/kein pattern without gaps, used when no inflected word follows (*einer, eines/eins*, ↑449) |
| **S-pattern** | substantivische Flexion: endungslos, Genitiv *-s* if any (↑357) |
| **invariable** | no inflectional endings at all |

---

### The definite article *der/die/das* (↑383–400)

#### Forms (↑384)

In written standard German the definite article has the same forms as *der/die/das* in its other uses, but always the short forms (stem *d-* + ending, ↑374):

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | d**er** Löffel | d**ie** Gabel | d**as** Messer | d**ie** Sachen |
| Akkusativ | d**en** Löffel | d**ie** Gabel | d**as** Messer | d**ie** Sachen |
| Dativ | d**em** Löffel | d**er** Gabel | d**em** Messer | d**en** Sachen |
| Genitiv | d**es** Löffels | d**er** Gabel | d**es** Messers | d**er** Sachen |

- The Genitiv Singular Maskulinum/Neutrum is only *des*; an *-en* form does not exist (↑356).
- Article vs demonstrative in ellipsis: *der/die/das* counts as the article when a noun follows, or when only an attributive adjective is left after ellipsis (*nicht mit den letztjährigen Zahlen* / *nicht mit den letztjährigen*). When nothing inflected follows in the same case, the long forms appear in the Dativ Plural and Genitiv, and the word is classed as Demonstrativpronomen: *nicht mit **denen** des letzten Jahres* (not *mit den des letzten Jahres*) (↑383, 374).
- The article is normally unstressed. Stressed forms occur when it points to a restrictive attribute (*an dem Finger, an dem er gestern gesteckt hatte*) or for emphasis (*Lara Müller war ˈdie Überraschung*) (↑384).
- Reduced forms (*Halts Maul!* for *Halt das Maul!*) belong to spoken German and appear in writing only when rendering speech (↑384).

#### Fusion of preposition and article (Verschmelzung) (↑384, 924–929)

From the chapter "Die Präposition". Certain prepositions fuse with Dativ and/or Akkusativ forms of the definite article into one word form. **Never with Genitiv forms.** *dem* and *das* fuse most readily; *den* fuses in spoken language; *der* and *die* rarely (exception: *zur* = *zu der*). Only short, frequent, simple prepositions fuse: *in, an, von, zu, bei*, also *vor, hinter, über, unter, für, durch, auf, um* (↑924).

| Fused form | = | Status in writing |
|---|---|---|
| am, beim, im, vom, zum | an/bei/in/von/zu + dem | standard, very frequent |
| zur | zu + der | standard, very frequent (the only written fusion with *der/die*) |
| ans, aufs, ins | an/auf/in + das | standard, frequent |
| vorm, hinterm, überm, unterm | vor/hinter/über/unter + dem | increasingly accepted in writing |
| vors, hinters, übers, unters, fürs, durchs, ums | + das | increasingly accepted in writing |
| vorn, hintern, übern, untern, fürn, durch'n, aufn | + den (Akk. Sg. Mask.) | less common, but attested in writing |
| an'n, an'er, an'e, in'n, in'er, in'e, von'n, von'er, von'e, durch'e, mit'er | + den / der / die | spoken only; written only to imitate speech, with apostrophe |

Corpus ratios fused : unfused in modern written German (↑924): *zum : zu dem*, *zur : zu der*, *im : in dem* each 97 : 3; *vom* 94 : 6; *beim* 90 : 10; *ins* 85 : 15; but *überm* 3.5 : 96.5 and *übers* 10 : 90. With *den*, fusion is more acceptable for Akkusativ Singular Maskulinum than for Dativ Plural: *übern Tisch*, *?übern Tischen* (↑928). An apostrophe may be written where the letter cluster is otherwise unusual at a word end (*durch'n*, *vor'n Kopf*) (↑928).

**Obligatory fusion** (↑925–926, also ↑389–390, 392, 398). Mainly with *zum, zur, im, am, beim, vom, ins, ans, aufs*:

1. before nominalized infinitives: *zum (\*zu dem) Essen, im Sprechen begriffen, am Rauchen sein, beim Arbeiten, vom Schwimmen kommen, ins Stocken geraten, ans Kochen denken, sich aufs Ausruhen freuen*; *Ich komme nicht zum Arbeiten* (unusual: *\*zu dem Arbeiten*) (↑384, 925);
2. before nominalized adjectives: *ins Reine schreiben, zum Erhabenen streben*;
3. before abstract nouns and mass nouns: *im Vertrauen sagen, zum Trost gereichen, zur Treue neigen, im Wasser, ins Wasser (nicht: in das Wasser) springen, vom Alkohol* (↑389, 925);
4. before Unika and proper names: *zum (\*zu dem) Mond, zur Sonne, im Schwarzwald, ins Fichtelgebirge, am Rhein, ans Schwarze Meer, beim Papst, vom Taunus*; also *im Rhein baden, ins Elsass reisen, vom Matterhorn aus, beim DGB* (not *in \*dem Rhein, in \*das Elsass, von \*dem Matterhorn, bei \*dem DGB*) (↑389, 398, 925);
5. in dates and time expressions: *am zwölften Juli, im April, in der Nacht vom 3. auf den 4. März*;
6. before generic nouns (class, not individual): *die Entwicklung vom (\*von dem) Wolf zum (\*zu dem) Hund*, *von der Raupe zum (\*zu dem) Schmetterling*, *beim Russen (\*bei dem Russen) in Gefangenschaft*, *die Ausbildung zum Künstler* (if resolved at all, then with the indefinite article: *zu einem Künstler*) (↑390, 925);
7. in fixed phrases, Funktionsverbgefüge and idioms: *im (\*in dem) Gegensatz zu, im Verlauf(e) von, zum Abschluss bringen, zur Entfaltung kommen, zum Narren machen, vom Regen in die Traufe, Hand aufs Herz, bis aufs Messer, ans Licht kommen*; in idioms even the otherwise rare fusions are obligatory: *hinters (\*hinter das) Licht führen, übers (\*über das) Ohr hauen, ums (\*um das) Leben kommen* (↑392–393, 925);
8. before nouns that, like proper names, denote one specific object, person or institution known to speaker and hearer: *zum Zahnarzt gehen, zur Kirche, zur Großmutter, am Gartenzaun, im Garten arbeiten, ins Büro, ans Auto denken, beim Biometzger, zur Schule gehen*; also relative uniqueness in the situation: *Ich griff zum Hörer (nicht: zu \*dem Hörer)* (↑389, 926).

**Fusion blocked** (↑926):

- when a concrete individual is identified by a following attribute, typically a relative clause: *Sie geht zu dem Zahnarzt, der ihr gestern empfohlen wurde. Er arbeitet in dem Garten, den er sich letztes Jahr gekauft hat. Ich komme an dem Montag, den wir vereinbart haben. An dem Tag, als dies geschah …*;
- when the object was specified in the preceding text or is clear from context (anaphoric, stressed article, replaceable by *dem/diesem*): *… sie hat sich sofort entschlossen, zu dem Arzt zu gehen. … an dem Montag pünktlich zu sein.*

**Optional fusion.** Outside the contexts above, fused and unfused forms are both standard: *Er wollte den Koffer aufs / auf das Zimmer bringen* (↑384). The less established fusions of ↑928 (*vorm, übers, hintern* …) are never obligatory outside idioms and can always be resolved without change of reference: *vorm / vor dem Haus, aufs / auf das Dach, hintern / hinter den Schrank, übers / über das Rauchen* (↑928).

**Coordination** (↑927): one fused form can govern two nouns needing the same article form (*zum Essen und Trinken*, *vom Diskutieren und Debattieren*). If the article forms differ, the preposition is repeated: *am Gang und an der Haltung* (*?am Gang und der Haltung*); *vom Erfolg … und von den weiteren Plänen*.

**Not variants** (↑927): *in vollem Umfang* (zero article, strong adjective; extent unknown) vs *im vollen Umfang* (definite article, weak adjective; extent already known); likewise *in schlechtem Zustand* vs *im schlechten Zustand*. Both are correct but mean different things.

**Fusion with the indefinite article** occurs only in spoken language, for all its forms alike: *auf'nem, auf'ner, auf'nen, auf'ne, auf'n, mit'ner, mit'nem, nach'nem, nach'ner* (↑929).

#### Presence or absence of the article (only what matters for forms) (↑385–400)

The analyzer sees the sentence, so it does not have to predict article use; but whether there is an article decides strong/weak adjective inflection, and an exercise blank in article position must accept "no article" where the Duden allows it.

- **Free use** (↑385–391): the context decides (prior mention, prior information, identification by an attribute such as superlative/Genitivattribut/relative clause, uniqueness, generic use). Generic statements can also use *alle*, *jeder*, the indefinite article, or article-less plurals (and article-less mass nouns): *Die Katze / Eine Katze / Katzen / Alle Katzen / Jede Katze …* (↑390).
- **Free use without article** (↑391): in coordinations (*Tür und Fenster des Hauses*), in "Telegrammstil" (headlines, captions, lists, instructions).
- **Bound use with article** (↑392–393): Funktionsverbgefüge (*zum Abschluss bringen*), fixed phrases (*an den Tag bringen, die Katze im Sack kaufen*), proverbs. Fused forms are used where customary.
- **Bound use without article** (↑394–395): many Funktionsverbgefüge and idioms (*Anwendung finden, in Betrieb nehmen, auf Sand bauen, auf großem Fuß leben*), pair formulas (*bei Nacht und Nebel, an Ort und Stelle*), preposition + noun (*an Bord, außer Haus, zu Bett, ab Hauptbahnhof, per Luftpost, laut dpa, infolge starken Nebels*), adverbial Akkusativ/Genitiv (*nächsten Montag, letztes Jahr, schnellen Schrittes, erhobenen Hauptes*), year numbers and clock times, and the noun after measure nouns: *drei Meter gelben Stoff, zwanzig Sack Zement, einen Schwarm Bienen* (but *drei Meter vom gelben Stoff*).
- **Proper names** (↑396–400):
  - normally without article: personal names, place names, most country names, many company names, many feast days (*Pfingsten*; but *der Erste Mai, der Karfreitag*) (↑397);
  - normally with article: other geographical names, all feminine and plural country/region names (*die Schweiz, die Niederlande, die Türkei*), street and building names, names of institutions, works of art, epithets (*Karl der Große*), epochs (↑398);
  - article with personal names is spreading in speech (*die Susanne*); in the Genitiv, especially with historical names, the article is standard: *das Leben des Cato und des Atticus* (↑398);
  - secondary article use: an article-less name takes the article when it has an (inflected) attribute: *die kluge Anna, das schöne Bad Kreuznach*; but with an uninflected adjective no article: *Klein Michael, in ganz England, von halb Deutschland* (↑399);
  - secondary absence: as predicative of *heißen/taufen*, in lists and maps, in address (*Hallo Stefan! Guten Abend, Herr Meier!*) (↑400).

---

### Relatives (↑401–404)

German has the relatives *der/die/das*, *welcher/welche/welches* and *wer/was* (↑401).

#### Relativpronomen *der/die/das* (↑402)

Used only as a pronoun. Its forms are those of the demonstrative pronoun used without a following inflected word (↑374), i.e. with the long forms. In the table, bold marks the cells that differ from the definite article (the Duden highlights the same cells):

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | der | die | das | die |
| Akkusativ | den | die | das | die |
| Dativ | dem | der | dem | **denen** |
| Genitiv | **dessen** | **derer**, **deren** | **dessen** | **derer**, **deren** |

**deren vs derer** (↑376, with the relative forms included explicitly; ↑402–403):

| Position of the Genitiv form | Allowed |
|---|---|
| before a noun (prenominal genitive attribute: *die Freundin, deren Mann …*) | only **deren** |
| as Genitivobjekt (*einige Zaubersprüche, derer/deren er sich nicht mehr entsinnen konnte*) | **derer** or **deren** |
| after a preposition (*eine kurze Zeit, innerhalb derer …*; *die Zeit, innerhalb deren …*; *inmitten derer*) | **derer** or **deren** |
| before a postposed preposition (*deren ungeachtet*) | only **deren** |
| fused with *wegen, willen, halben* | *dessentwegen, derentwegen, um derentwillen, derenthalben* (one word, Fugen-*t*) |

Colloquially, *wegen* + Dativ replaces the fused forms: *das Tier, wegen dem ich gekommen war; die Erkrankung, wegen der Sie …* (↑376). (The rule "*derer* only as forward-pointing demonstrative" is a 19th-century prescription that never took hold, ↑376.)

**dessen/deren before a noun** (↑375): they keep their own case and do **not** agree with the following noun, and they do **not** make a following attributive adjective weak; only strong adjective forms are correct:

- *Der Fernsehsender, dessen neueste (\*dessen neuesten) Sendungen …*
- *das Bürogebäude, in dessen oberstem (\*dessen obersten / \*dessem obersten) Stockwerk …*
- *der Politiker, von dessen Geliebter (\*dessen Geliebten) Nacktfotos existieren*

**Prepositions + relative**: with nouns as antecedent, preposition + relative pronoun is normal today (*ein Gebiet, mit dem …*); a Präpositionaladverb (*ein Gebiet, womit …*) is less usual (↑1658). Combinations with personal pronouns: see [agreement](#gender-number-and-case-of-relative-pronouns).

#### Relative *welcher* (↑403)

- **As relative pronoun**, *welcher* is used like *der/die/das*; mainly written, considered heavy. It is used most of all to avoid sequences of identical forms, but is never obligatory: *der Mann, der der Firma / welcher der Firma …; das Blatt, das das Kind / welches das Kind verloren hatte; die, die die … / die, welche die …* (↑403, 1655).
- **As relative Artikelwort**, only in weiterführende Relativsätze (relating to a whole clause): *…, welchen Eindruck ich nur bestätigen kann*; *…, mit welcher Absicht die Mutter gar nicht einverstanden ist* (↑403, 1653).
- **Forms**: those of interrogative *welcher* (D-pattern, [table below](#interrogative-welcher-407)) (↑403).
- **Genitiv**: in pronominal use the Genitiv Singular Maskulinum/Neutrum is avoided; *dessen* replaces it: *Es gab keinen Bereich, dessen (\*welchen/\*welches) er sich nicht … bemächtigt hatte* (↑403, 1535). Femininum has no restriction: *eine Handreichung, welcher/deren/derer ich mich gerne bediene* (↑403). Genitiv Plural *welcher* is possible: *die Schätze, welcher sich die Räuber bemächtigt haben* (↑1535).

#### Relative *wer/was* (↑404)

*wer/was* form free relative clauses (antecedent to be supplied: *Wer Köln kennt, …* = *Derjenige, der …*; *Ich kaufe, was mir noch fehlt* = *das, was …*). Forms = interrogative *wer/was* ([table](#interrogative-werwas-406)) (↑404).

- Genitiv: only *wessen* is current (*…, dass jeder bekommt, wessen er bedarf*); short *wes* only in proverbs and the like (*Wes das Herz voll ist, des gehet der Mund über*) (↑404).
- Dativ *was* only after prepositions, and preposition + *was* is usually replaced by a Präpositionaladverb: *Mit was ich nicht gerechnet habe …* → usually *Womit ich nicht gerechnet habe …* (↑404).
- When the antecedent is a neuter pronoun or nominalized adjective, the Dativ after a preposition is *dem* (or the Präpositionaladverb): *Es kam dann noch einiges zusammen, mit dem / womit wir nicht gerechnet haben* (↑404).

#### *das* or *was* after a neuter antecedent (↑1656–1658)

From the chapter "Der zusammengesetzte Satz"; needed to decide which relative form is correct.

| Antecedent | Relative |
|---|---|
| neuter pronoun: *das, dasjenige, dasselbe, alles*; likewise neuter Indefinita such as *nichts, vieles, einiges* | *was* (*Sie sah nur das, was sie sehen wollte. Das ist alles, was ich dir anbieten kann*) |
| *etwas* | *was* or *das* (*etwas, was er brauchen kann / etwas, das gesund ist*) |
| ellipsis with an omitted noun (*nicht das/dasjenige, das einen Baum darstellte* = *das Bild, das …*) | *das* |
| nominalized neuter adjective, incl. superlatives and Zahladjektive | mostly *was* (*all das Schöne, was …; das Schönste, was …; das Zweite, was …; weniges, was …*); *das* also occurs (*nach dem Unbekannten, das …*) |
| the whole preceding clause | *was* (*…, was ihn maßlos ärgerte*) |
| a neuter noun or any other neuter pronoun | *das*; *was* here is regional, not standard (*das Boot, das gekentert ist*) |
| after a preposition in the *was* cases | *was* is rare (*für was, mit was*); standard alternatives: *das* (Akk.) / *dem* (Dat.) (*vieles, für das …; das Einzige, mit dem …*), or traditionally a Präpositionaladverb (*wofür, womit*), which the Duden recommends to learners |

#### Gender, number and case of relative pronouns

From the chapter "Kongruenz" (↑1588–1600) and ↑351, 1653:

- **Case** comes from the function of the relative phrase inside the relative clause (subject, object, dependent of a preposition, genitive attribute). The Duden states this implicitly: the antecedent is taken up "von einem relativen Satzglied" of the relative clause, which stands in its Vorfeld with the relative word first, preceded at most by a preposition (↑1653).
- **Gender and number** come from the antecedent (↑351, 1588–1589): *Das Mädchen, das …* (grammatical gender, not sex).
- Exceptions and special cases:
  - antecedent *jemand/niemand*: masculine *der* is normal, natural gender also possible: *Sie ist jemand, der … / Ich kenne jemand, die das günstig anbietet* (↑1590);
  - a feminine noun denoting a man takes grammatical agreement: *eine Mannsperson, deren Kleidung …; die einzige Geisel, die …* (↑1593);
  - *Fräulein*: with article, the relative follows *Fräulein* (*das tüchtige Fräulein Becker, das …*); without article, it follows the name (*Fräulein Becker, die …*) (↑1592);
  - several antecedents joined by *und*: plural (*Anna besitzt eine Katze und Otto einen Hund, die sich recht gern mögen*); singular possible if the article is set only once to express a unit; joined by *oder*: agreement with the nearest noun (*Das Buch oder die Schrift, die …*) (↑1594);
  - partitive apposition with a different gender: the relative follows whichever noun carries the main weight: *eine Art Brei, die ich nicht kannte / der mir sehr gut schmeckte* (↑1595);
  - antecedent *es* as subject predicative: the relative follows the subject: *Sie war es, die …; Alfred war es nicht, der …; Ich bin es, die/der …* (↑1597);
  - comparative relative clauses with *wie*: plural or singular (*ein Gewand, wie sie … üblich sind / wie es … üblich ist*) (↑1598);
  - *einer der Ersten, die das taten*: the relative is plural, agreeing with the set (↑1599);
  - antecedent a personal pronoun of the 1st/2nd person or *Sie*, relative as subject: normally the personal pronoun is repeated after the relative, and verb, reflexive and possessive agree with it: *Wir, die wir …; Ich, die ich … mein Bestes versucht habe; für mich, der ich …; Sie, die Sie …*. Without the repeated pronoun the verb is 3rd person, which is usual only when the relative clause does not directly follow the pronoun (*Was kann ich tun, der krank und hilflos ist?*); *Du, die so etwas erlebt hat …* is little used (↑1600).

---

### Interrogatives (↑405–408)

German has the interrogative Artikelwörter/Pronomen *wer/was*, *welcher/welche/welches*, *was für ein/eine/ein* (↑405). They introduce questions, exclamations, indirect questions and *wer auch immer*-clauses. Combined with *alles*, *wem* allows *alles* or *allem*: *Mit wem alles / mit wem allem sprechen eure Kinder?* (↑405). The interrogative adjective *wievielte* inflects like an adjective: *der wievielte Präsident, bis zur wievielten Woche, am Wievielten* (↑405).

#### Interrogative *wer/was* (↑406)

Only a pronoun.

| | Frage nach Personen | Frage nach Sachen |
|---|---|---|
| Nominativ | w**er** | w**as** |
| Akkusativ | w**en** | w**as** |
| Dativ | w**em** | (w**as**) |
| Genitiv | w**essen** | w**essen** |

- *wer* and its case forms carry the fixed features **Maskulinum Singular**, although it can refer to women and to several persons (*Wer von euch will mitfahren?*). *was* can ask for one or more things and for predicatives of any kind (*Was willst du werden?*, *Als was arbeiten Sie?*) (↑406, 351–352).
- Genitiv: only *wessen* in today's standard; *wes* is archaic (*Wes Namens …*). Attributive *wessen* + noun refers almost only to persons; as Genitivobjekt it can refer to things (*Wessen erinnerst du dich? Wessen wurde er angeklagt?*) (↑406). *um wessentwillen* sounds archaic (↑406).
- After *wessen*, adjectives are always strong: *Wessen liebstes Spielzeug …? Von wessen bester Freundin …? Wessen Liebster …?* (↑1526 table).
- Dativ *was* only after prepositions, and usually replaced by a Präpositionaladverb: *Von was sprichst du?* → usually *Wovon …?*; *An was denkst du?* → *Woran …?* (↑406).
- Gap: there is no Dativ for things without a preposition: *\*Wem gleicht dieses Haus?* can only be read as a question about a person; workaround: *Womit ist dieses Haus vergleichbar?* (↑406).
- Colloquial adverbial *was* ('warum', 'wie') is not declined (↑406).

#### Interrogative *welcher* (↑407)

Artikelwort and Pronomen, selecting one item from a class. D-pattern with -en-Genitiv:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | welch**er** (Löffel) | welch**e** (Gabel) | welch**es** (Messer) | welch**e** (Sachen) |
| Akkusativ | welch**en** (Löffel) | welch**e** (Gabel) | welch**es** (Messer) | welch**e** (Sachen) |
| Dativ | welch**em** (Löffel) | welch**er** (Gabel) | welch**em** (Messer) | welch**en** (Sachen) |
| Genitiv | welch**es** (Löffels) | welch**er** (Gabel) | welch**es** (Messers) | welch**er** (Sachen) |

- Genitiv Singular Maskulinum/Neutrum: *welchen* is also allowed if a noun with Genitiv *-s* follows: *Welches / welchen Gerätes möchtest du dich bedienen?* (↑407, 356, 1534). Without such a noun only *welches* (and pronominally the Genitiv is avoided, ↑356).
- Pronominal *welches* can refer to nouns of any gender, and to plurals, in sentences with *sein*: *Welches ist der größte Tisch? Welches sind deine besten Freunde?* (alternatively agreeing: *Welcher ist der größte Tisch?*) (↑407, 352).
- Uninflected *welch* (mostly before adjectives) and *welch ein* occur in exclamations, meaning *was für ein*: *Welch kluger Gedanke! Welch ein Wunder!* After endungsloses *welch* the adjective is strong (*Welch dickes Buch sie da wieder liest!*; vs *Welches dicke Buch liest sie?*) (↑407, 1523). In real questions *welch* / *welch ein* instead of *was für ein* are dated (↑407).
- Following adjectives after inflected *welcher*: weak (*welcher andere Text, mit welchem unerschütterlichen Willen, welche Mächtigen*) (↑1526 table).

#### Interrogative *was für (ein)* (↑408)

Asks for the kind or quality of something.

- The component *ein* inflects like the indefinite article *ein* (as Artikelwort) or like the Indefinitpronomen *einer* (as pronoun) (↑447–449), and is subject to the same restrictions: no *ein* with plurals and with uncountable singulars (↑408, 441): *Was für ein Auto …? Mit was für einer Mine …? Mit was für Leuten …? Was für Wein …?*; pronominal: *Was für einer bist denn du?*
- *für* here is **not** a preposition and assigns **no case**; the whole phrase takes the case of its function in the clause (or of a preceding preposition): *Mit was für einer Mine* (Dativ from *mit*), *Was für einen Eindruck hast du?* (Akkusativ object) (↑408).
- In pronominal use, where *einer* is excluded (plural, uncountable), *welcher* is inserted: *Was für welche?* (Plural), *Was für welchen denn?* (Wein, Akk. Mask.) (↑408).
- *was* can be split off to the front, especially with Akkusativ objects; the case of *ein* is unchanged: *Was hast du für einen Eindruck?* (↑408).
- Exclamations: *Was für eine herrliche Aussicht! Was für kluge Gedanken!* (↑408).
- Regionally, *was für ein* and *welcher* are not kept apart; standard: *Welches Kleid ziehst du an?* (not *Was für ein*) when asking which one; *Was für eine Katze ist das?* when asking what kind (↑408).
- *was an* + Dativ is different: *an* is a real preposition governing the Dativ, partitive meaning, used almost only for subject or Akkusativ object: *Was (alles) an Vorschlägen habt ihr eingereicht?* More general: *von/aus* + Dativ: *Was von diesen Sachen …? Für wen von/aus dieser Klasse …?* (↑408).

---

### Indefinita (↑409–440)

#### General

- Indefinita mark something as not identified; many also quantify (↑409).
- **Test against Zahladjektive**: Indefinita cannot follow another Artikelwort; quantifying adjectives can: *alle → die \*allen Bücher* (Indefinitum); *andere → die anderen Bücher* (Zahladjektiv) (↑409). Borderline cases: *beide*, *solch*, *viel/wenig*, *ein/einer* (↑409).
- Combinations with other Artikelwörter: see ↑348 (Part I). In such combinations each Artikelwort keeps its own inflection; the following adjective follows the last Artikelwort (↑348, 1520).

#### Overview

| Item | Artikelwort | Pronomen | Number | Inflection | Adjective after it (↑1526 table unless noted) |
|---|---|---|---|---|---|
| *all* (↑410–412) | yes | yes | Pl; Sg with uncountables | D-pattern with -en-Genitiv; also endungslos *all* | weak |
| *beide* (↑413) | yes | yes | Pl; *beides* Sg Neutr. | D-pattern (Pl); after an article weak like an adjective | weak |
| *ein bisschen, ein wenig* (↑414) | yes | yes | – | invariable (S-pattern list, ↑357) | strong (↑1524) |
| *ein paar* (↑415) | yes | yes | Pl | invariable | strong (↑1524) |
| *einer, irgendein* (↑416) | *irgendein* | yes | Sg | E-pattern / E-pronominal | as after *ein* |
| *einige, etliche* (↑417) | yes | yes | Sg, Pl | D-pattern with -en-Genitiv | parallel strong (nominalized neuter also weak) |
| *-erlei* (↑418) | yes | yes | – | invariable | strong (↑1524) |
| *etwas, irgendetwas, (irgend)was* (↑419) | yes | yes | – | invariable; no Genitiv | strong (↑1524) |
| *genug, genügend* (↑420) | yes | yes | – | invariable (like *etwas*) | strong |
| *jeder, jedweder, jeglicher* (↑422) | yes | yes | Sg (*jegliche* also Pl) | D-pattern with -en-Genitiv | weak |
| *jedermann* (↑423) | no | yes | Sg | S-pattern, Gen. *jedermanns* | – |
| *jemand, niemand* (↑424) | no | yes | Sg | S-pattern or adjectival *-en/-em*; Gen. *-es* | see ↑1586 |
| *kein* (↑425) | yes | yes | Sg, Pl | E-pattern / E-pronominal | strong after endungsloses *kein*, else weak |
| *man* (↑426) | no | yes | Nom. Sg. Mask. | suppletive Akk. *einen*, Dat. *einem* | – |
| *manch* (↑427) | yes | yes | Sg, Pl | D-pattern with -en-Genitiv; also endungslos *manch* | Sg weak; Pl weak or strong; after *manch* strong |
| *mehrere* (↑428) | yes | yes | Pl | D-pattern | parallel strong |
| *meinesgleichen* … (↑429) | no | yes | – | invariable | – |
| *nichts* (↑430) | before nominalized adj. | yes | Sg Neutr. | invariable | strong |
| *sämtlich* (↑431) | yes (mainly) | rare | Sg, Pl | D-pattern with -en-Genitiv; adjectival after possessive | Sg strong or weak; Pl mostly weak; Gen. Pl strong or weak |
| *solch* (↑432) | yes | yes | Sg, Pl | D-pattern; endungslos *solch*; adjectival after *ein* | weak or strong; after *solch* strong |
| *unsereiner* (↑433) | no | yes | Sg | E-pronominal | – |
| *viel, wenig* (↑434–438) | yes | yes | Sg, Pl | endungslos, or adjectival (strong/weak) | parallel strong; after endungsloses *viel/wenig* strong |
| *welch* (indef.), *irgendwelch*, *etwelch* (↑439) | *irgendwelch, etwelch* | yes | Pl; Sg with uncountables | D-pattern | *irgendwelch*: weak or strong; *etwelch*: strong |
| *wer, was* (indef.), *irgendwer, irgendwas* (↑440) | no | yes | Sg | *wer/wen/wem*, no Genitiv; *was* invariable | see ↑1586 |

#### The dieser-type indefinites

*all-, einig-, etlich-, jed-, jedwed-, jeglich-, manch-, mehrer-, sämtlich-, solch-, welch-, irgendwelch-, etwelch-* inflect like *dieser* (↑355–356, 410, 417, 422, 427–428, 431–432, 439). The endings, repeated from ↑355 for convenience:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | -er | -e | -es | -e |
| Akkusativ | -en | -e | -es | -e |
| Dativ | -em | -er | -em | -en |
| Genitiv | -es / -en¹ | -er | -es / -en¹ | -er |

¹ For these words (unlike *der, dieser, jener, ein, kein, mein*) standard usage fluctuates between *-es* and *-en*; *-en* is possible **only** if the following noun carries Genitiv *-(e)s*: *jedes / jeden Schülers*, but only *jedes Studenten* (*\*jeden Studenten*) (↑356, 1534). Example in the Duden table: *manchen (Löffels/Messers)* (↑356).

Pronominal Genitiv: the *-es* Genitiv cannot be used without a following inflected word in the same case: *der Einsatz \*jedes* → *der Einsatz eines jeden*; *der Verbrauch \*alles* → *der Verbrauch von allem* (↑356, 1535). The *-er* Genitiv survives, especially in the plural: *der Beitrag aller, die hier teilnehmen*; *?der Beitrag jeder, die …* (↑1535).

#### all (↑410–412)

- **Inflection**: D-pattern; in addition an endungslose form *all* (↑410).
- **Number**: plural with countable nouns ('sämtlich'), singular with uncountable nouns ('ganz, gesamt'): *alle Bäume; alles Geld; bei aller Bewunderung; aller Fleiß*; Genitiv Sg. Mask./Neutr. *allen*: *Es bedurfte allen Mutes* (↑410); in fixed phrases *bar allen Verstandes* is almost the only form (↑1534). *alle Welt* = 'jedermann' (↑410).
- *die ganzen* instead of *alle* with plurals is colloquial; standard: *Alle Bewohner des Hauses …* (↑410).
- *alles* as a collective pronoun: *Alles aussteigen! Alles rannte* (↑410).
- **all + definite article / dieser / jener / possessive** (↑410, 348):
  - endungsloses *all* is always possible: *all der Fleiß, all mein Zureden, all seines Mutes, all ihr Können, vor all dem Lärm, mit all seinem Zauber, all dieser Arbeit, all diese fremdartigen Ausdrücke, all meine Mühe*;
  - inflected *all* is "at least not uncommon" in the plural (*alle diese Kürzel, mit allen diesen Mitarbeitern, aller dieser Sternschnuppen*) and in Nominativ/Akkusativ Singular Femininum (*Alle meine Mühe war vergeblich*);
  - inflected *all* in other singular cells is rarer and dated: *mit allem seinem Volk, für alles dieses*.
  The following Artikelwort keeps its own strong form; the adjective follows the last Artikelwort and is therefore weak: *all(e) diese netten Leute, all der große Aufwand, all sein großes Vermögen* (↑1520).
- **With personal pronouns**, *all* follows the pronoun: *sie alle, uns alle, wir andern alle, unser aller Leben* (↑410).
- **Order with *diese* / *das* / *dies(es)***: postposition is possible in Nominativ/Akkusativ Plural with *diese* and in the neuter with *das, dies(es)* and their case forms (↑410):
  - postposed: *das alles, dies(es) alles, bei dem allem, mit diesem allem, diese alle*;
  - preposed, inflected: *alles das, alles dies, alles dieses, alle diese, mit allem diesem, bei allem dem*;
  - preposed, endungslos: *all das, all dies, mit all diesem, all diese*; written together: *bei alldem*, variant *bei alledem*.
  - After *dem* and *diesem*, the ending *-em* is often replaced by *-en*: *mit dem allem / mit dem allen*, *mit diesem allem / mit diesem allen* (↑410). This replacement is "only partly recognized" as standard (↑1527).
- **Floating *all***: when separated from its phrase (mainly subject or Akkusativ object), *all* is **always inflected** and agrees with that phrase: *All das Geld ist verloren → Das Geld ist **alles** verloren. Ich hatte all die Milch verschüttet → Die Milch hatte ich **alle** verschüttet. Wir alle tragen die Schuld → Wir tragen **alle** die Schuld. Das alles hatte ich vergessen → Das hatte ich **alles** vergessen* (↑410).
- **Frozen forms** (invariable, not declined): regional *als* 'immer, manchmal' (Oberrhein, Hessen …) (↑411); colloquial predicative *alle* 'zu Ende, erschöpft', north/central German: *Mein Geld ist alle* (↑412).
- Adjective after inflected *all*: weak, including nominalizations: *alles brauchbare Material, alle neugierigen Besucher, aller neuen Fahrpläne, bei allem bösen Gewissen, alles Wichtige, alle Anwesenden, aller Beteiligten* (↑1526 table).
- *alles/alle* in copula sentences can stand apart from the subject: *Sie sind alle drei ordentliche Menschen geworden* (↑352).

#### beide (↑413)

- **As Artikelwort/Pronomen** (instead of *alle* for exactly two): plural D-pattern (*beide, beide, beiden, beider*); a following adjective is weak: *Beide erwachsenen Töchter …; die Zukunft beider jungen Menschen; beide Angestellten; der Weg beider Reisenden*; before a demonstrative: *beider dieser Juristen*; floating: *Die Töchter haben beide Medizin studiert* (↑413, 1526 table).
- **beides**: the neuter form is grammatically singular: *Spielen und Lernen: Beides ist möglich* (↑413, 352). In copula sentences *beides/beide* both possible: *Dort kommen Anna und Zoe, beides/beide sind Studentinnen* (↑352).
- **As Zahladjektiv** (= *zwei*, known pair), after the definite article or another Artikelwort: *beide* itself is weak: *die beiden Töchter, unsere beiden Katzen, diese beiden*; following adjective weak: *die beiden kleinen Hunde* (↑413, 1526 table).
- *wir beide / wir beiden*: both occur; see ↑1529 (Adjektiv section).
- *beiderlei* is invariable (see *-erlei*); *beiderlei Geschlechts* keeps a Genitiv without any adjectivally inflected word (fixed phrase, ↑1535).

#### ein bisschen, ein wenig, ein paar (↑414–415)

- Fixed combinations used as Artikelwort and pronoun; normally **endungslos** throughout (S-pattern list, ↑357): *mit ein bisschen Nachdenken, auf der Suche nach ein wenig Wärme, eine Pause von ein paar Monaten, aus ein paar geplanten Hühnern* (↑414).
- Variants: in *ein bisschen*, *ein* is sometimes inflected like the indefinite article: *mit einem bisschen Nachdenken*; pronominal *ein weniges* occurs occasionally: *nimmt man ein weniges zu sich* (↑414).
- *bisschen* with *kein*, the definite article, demonstratives or possessives: these are inflected: *keinem bisschen Grün, für das bisschen Spaß, mit diesem bisschen Druck, sein bisschen Geld, mit Ihrem bisschen Asthma*. With *kein*, endungslose forms also occur: *mit kein bisschen Verstand*; *kein bisschen leise* (↑414).
- *ein paar* = 'einige wenige, etliche': *ein paar Tausend Euro, ein paar Dutzend Häuser*. Regionally, in speech, *paar* without *ein*: *paar Bäume* (↑415).
- *die/diese paar*: the article is always inflected: *mit den paar Infos, in diesen paar Stunden* (↑415).
- Capitalized *Paar* is a noun ('two that belong together'); its article is always declined: *mit einem Paar Ohrhörer* (↑415).
- Graduating use (*ein bisschen / ein wenig teurer*) is adverbial, not declined (↑414).
- As endungslose Artikelwörter of the *etwas* type they make the following adjective the main feature carrier, i.e. strong (↑1524).

#### ein, irgendein as Indefinitpronomen (↑416, 421)

- Pronominal *einer* means 'man, jemand, jedermann', or comes close to a personal pronoun: *Was soll einer dazu sagen! Nach den Aussagen eines (= jemandes), der dabei war … Er tut einem (= mir/uns/jedermann) leid* (↑416). Forms: E-pronominal (*einer, eine, ein(e)s* …), see [the ein table](#the-four-inflection-patterns-of-the-ein-family-447452).
- *irgendein* is the reinforced form, used as pronoun (*Irgendeiner wird es wissen*) and as Artikelwort (*aus irgendeinem Kaff*) (↑416, 421). As Artikelwort it follows the E-pattern with endungslose forms: *irgendein passendes Thema* (↑448).
- **Wrong Genitiv *einer***: in Genitiv Singular Maskulinum/Neutrum the correct form is *eines*, even before a partitive Genitiv Plural; *einer* is wrong (attraction to the following plural): *den Besuch \*einer (richtig: eines) Ihrer Herren; das Programm \*einer (richtig: eines) der erfolgreichsten Verleger* (↑416).
- Archaic: *einer* after a Genitiv Plural: *der Winzerinnen eine; ihrer einer* (↑416).
- Colloquial ellipsis: *einen hinter die Binde gießen; Hau ihm eine!* (↑416).
- *so ein, irgend so einer*: see *solch* (↑432).

#### einige, etliche (↑417)

- D-pattern (↑417); *etliche* is less common. Plural = a not very large number; singular = a not very large amount: *einige Autos; mit einigem Aufwand; einiges zu tun; einiger Mut; etliche Kilometer; etliches* (↑417).
- *einige/etliche Tausend* = 'mehrere'; *so einige zwanzig* = approximate (↑417). *einiges teurer* (graduating, adverbial) (↑417).
- Adjective after them: **parallel strong**: *einiger jugendlicher Unverstand, einiges zerbrochenes Glas, etliche schöne dicke Bücher, die Spitzen einiger großer Radnägel, die Freilassung einiger Gefangener, etliche Neugierige*; Dativ: *nach einigem längerem / längeren Warten* (↑1526 table; *-en* for *-em*: ↑1527). Weak also occurs: *einiges brauchbare Material* beside *einiges brauchbares Material* (↑1526); nominalized neuter: *einiges Neues*, also *einiges Neue* (↑1526 table, 1528).

#### -erlei (↑418)

*derlei, mancherlei, vielerlei, solcherlei, allerlei, einerlei, zweierlei, dreierlei, hunderterlei, tausenderlei* … are Artikelwörter and pronouns and **never take inflectional endings** (↑418, 357): *derlei Kleinigkeiten, vielerlei Formen, auf vielerlei geachtet, mit dreierlei unzufrieden*. Following adjective strong: *allerlei nette kleine Sachen* (↑1524).

#### etwas, irgendetwas, was, irgendwas (↑419)

- **No inflectional endings** (↑419, 357). Used as Artikelwort and pronoun only in Nominativ and Akkusativ and after prepositions, including Dativ prepositions (*von etwas ernähren*). **No Genitiv**: *der Kauf so \*etwas / \*etwessen* → *der Kauf von so etwas* (↑357).
- Colloquial *was* (= *etwas*), not before nouns: *Da klappert doch was. Nun zu was anderem* (↑419, 440). Reinforced: *irgendetwas, irgendwas*; with *so*: *so etwas, so was, irgend so etwas* (↑419).
- Before mass nouns and nominalized adjectives: *etwas Salz, etwas Schönes, etwas anderes*; following adjective strong: *etwas brauner Zucker* (↑419, 1524).
- Negative counterpart: *nichts* (pronoun, and before nominalized adjectives), *kein* (with nouns): *etwas Salz → kein Salz* (↑419).
- Graduating *etwas* (*etwas wärmer, ein etwas größeres Auto*) is adverbial, not declined (↑419).

#### genug, genügend (↑420)

Used like *etwas*: *genug herausgefunden, genügend Essbares, nicht genug Salz* (↑420); *genug* is in the S-pattern list, i.e. invariable (↑357). Graduating: *heiß genug / genügend heiß* (↑420).

#### irgend- (↑421)

Reinforces Indefinita of all kinds; the reinforced word inflects like the simple one: *irgendetwas, irgendein, irgendjemand, irgendwelche, irgendwer, irgendwas*; with *so*: *irgend so ein Kerl, irgend so einer, irgend so etwas* (↑421).

#### jeder, jedweder, jeglicher, jedermann (↑422–423)

- *jeder, jedweder, jeglicher*: Artikelwort and pronoun, D-pattern with -en-Genitiv (↑422). Singular only; only with countable nouns (uncountables take singular *all*: *alles Eisen*, *\*jedes Eisen*) (↑422, 390). *jeder* is the normal one; *jedweder, jeglicher* are elevated and largely dated. Reinforcement: *jeder einzelne Baum; jeder Einzelne* (↑422).
- *jegliche* also has plural forms meaning *alle/sämtliche*: *das Fehlen jeglicher Tiere* (↑422).
- Genitiv: *jedes / jeden Schülers* (both; *jeden* only before a noun with *-s*), *jeden Alters* frequent in fixed phrases; *\*jeden Studenten* (↑356, 1534).
- **After the indefinite article** all three inflect like attributive adjectives, strong or weak as the general rules require: *Ein jeder kehre …* (strong after endungsloses *ein*), *einem jeden Geist, eines jeden Hobbyfotografen* (weak after inflected *ein*), *eine jegliche Wissenschaft* (↑422, 1519, 1521). This is also the replacement for the missing pronominal Genitiv: *der Einsatz eines jeden* (↑356).
- **Adjective after it** (↑1526 table): after *jeder*: weak (*jeder kluge Mensch, mit jedem neuen Tag*); after *ein jeder/ein jedes*: strong or weak (*ein jeder kluger / ein jeder kluge Mensch; ein jedes gutes / ein jedes gute Ding*); after *einem jeden*: weak (*mit einem jeden neuen Tag*).
- Gender with sex-neutral reference to persons: masculine, pair forms (*jeder und jede*), occasionally neuter (*jedes wusste, dass das andere …*) (↑422, 351).
- *jedermann*: pronoun only; S-pattern (↑423, 357):

| | Singular |
|---|---|
| Nominativ | jedermann |
| Akkusativ | jedermann |
| Dativ | jedermann |
| Genitiv | jedermann**s** |

#### jemand, niemand (↑424, 1586)

Pronouns, singular only, any sex (↑424). They fluctuate between substantivische Flexion (Akkusativ and Dativ endungslos) and adjektivische Flexion (Akkusativ *-en*, Dativ *-em*); regionally the Dativ ends in *-en*; Genitiv *-es* (↑424):

| | Forms (substantivisch / adjektivisch) |
|---|---|
| Nominativ | jemand |
| Akkusativ | jemand / jemand**en** |
| Dativ | jemand / jemand**em**; regional also jemand**en** |
| Genitiv | jemand**es** |

Examples: *mit jemand darüber gesprochen; mit jemandem korrespondieren; (regional) mit jemanden unterhalten; auf niemandes Hilfe*; *Er kann niemand offen widersprechen* (↑424). Same for *niemand* and the reinforced *irgendjemand* (↑421). The Dativ in *-en* recalls the old proper-name declension and is labelled regional (↑424); before a nominalized adjective, ↑1586 lists Dativ *jemanden* explicitly among the "standardsprachlich nicht anerkannte Varianten". Treat Dativ *jemanden* as non-standard.

**jemand / niemand / wer + nominalized adjective** (from the chapter "Kongruenz", ↑1586; also ↑424, 440): the adjective forms a close apposition.

- Nominativ/Akkusativ: standard mostly *-es* (an old Genitiv, now felt as Nominativ/Akkusativ Neutrum): *jemand Unbekanntes, jemand Besseres, wer Bekanntes, wen Nettes*. Especially in the south, masculine forms are also usual: *jemand Unbekannter* (Nom.), *jemand(en) Unbekannten* (Akk.). *jemand/niemand* themselves are mostly endungslos, but forms with ending are also correct: *jemanden Unbekanntes, niemanden Bekannten*. So all four are correct: *Sie wollte jemand Besseres / jemanden Besseres / jemand Besseren / jemanden Besseren* (↑424, 1586). With *wer*: *wen Neuen / wen Neues* (↑440).
- Dativ: only *-em* is standard, either only on the adjective or on both words: *mit jemand Unbekanntem*, *jemandem Unbekanntem*. Colloquial *-en* forms are **not standard**: *von jemandem Unbekannten, von jemanden Unbekannten, nach wem Netten* (↑1586, 1527).
- With *andere*, the invariable *anders* is a further option (also in the Dativ): *niemand anderes / niemand anderer / niemand anders*; *von jemand anderem / jemand anders / jemandem anderem / jemandem anders*; Dativ *-en* (*\*jemand anderen* as Dativ) is not standard (↑1586).
- Relative pronoun after *jemand/niemand*: *der*, natural-gender *die* also possible (↑1590).

#### kein (↑425)

- Artikelwort and pronoun; inflection as in ↑355–356: E-pattern as Artikelwort, E-pronominal as pronoun, with a regular plural (↑425). Derived paradigm:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ, Artikelwort | kein | kein**e** | kein | kein**e** |
| Nominativ, Pronomen | kein**er** | kein**e** | kein**(e)s** | kein**e** |
| Akkusativ, Artikelwort | kein**en** | kein**e** | kein | kein**e** |
| Akkusativ, Pronomen | kein**en** | kein**e** | kein**(e)s** | kein**e** |
| Dativ | kein**em** | kein**er** | kein**em** | kein**en** |
| Genitiv | kein**es** | kein**er** | kein**es** | kein**er** |

- The pronominal (full) forms appear whenever no inflected word follows in the same case: *Mir kann keiner helfen. Er kannte keins der Kinder* (↑425); also when *kein* is separated from its noun: *Zimmer waren keine mehr vorhanden; Laub war keins mehr vorhanden; Milchschorf war keiner mehr vorhanden* (↑425, 355). But in coordinations before the noun the short form stays: *mein oder dein Vorschlag* (↑355).
- Genitiv Sg. Mask./Neutr.: only *keines* is standard; *keinen Blickes* is not yet generally accepted (↑356).
- Adjective after it: after endungsloses *kein* strong (*kein einziges Wort, kein Einziger*); otherwise weak (*keine besseren Nachrichten, mit keinem einzigen Wort, mit keinem Einzigen*) (↑425, 1526 table).
- *bisschen* after *kein*: see above (↑414).

#### man (↑426)

*man* has the features Nominativ Singular Maskulinum. Akkusativ and Dativ are supplied by *einen* and *einem* (suppletion) (↑426):

| | Singular |
|---|---|
| Nominativ | man |
| Akkusativ | einen |
| Dativ | einem |
| Genitiv | (no form given) |

*Man ärgert sich über so etwas. So etwas ärgert einen. So etwas geht einem nahe* (↑426, 446). Because of the fixed masculine feature, a co-referring possessive is *sein*, even for women: *Man sieht seine/\*ihre eigene Hand nicht* (↑351).

#### manch (↑427)

- Artikelwort and pronoun, D-pattern with -en-Genitiv (↑427, 355–356). Singular: individual items (*mancher Student, an mancher Stelle*); plural: a not very large number (*manche Studenten, an manchen Stellen*) (↑427).
- Reinforcement: *so mancher*; *gar mancher, wie mancher* are rather dated (↑427).
- *manch ein* / *manch einer* (endungsloses *manch* + indefinite article or pronoun *einer*) is a variant of singular *mancher*: *Manch ein Unternehmer …; für manch einen* (↑427, 348).
- Endungsloses *manch* directly before a noun (mainly, but not only, in Nom./Akk. Sg. Neutr. and Nom. Sg. Mask.) occurs but sounds partly archaic: *manch Abenteuer, manch Beobachter, manch Frau*. More often before attributive or nominalized adjectives, which are then strong: *manch schönes Gespräch, manch harten Sturm, manch Gutes*; compare *manch klug-es Buch* vs *manch-es klug-e Buch* (↑427, 1523).
- Adjective after inflected *manch-* (↑1526 table): singular weak (*mancher heimliche Pfad, manches umfangreiche wissenschaftliche Werk, in mancher heißen Stunde, mit manchem zärtlichen Seufzer, manches Überflüssige, mancher Gutwillige*); plural strong or weak (*manche kluge / klugen Leute; mancher deutscher / deutschen Politiker; manche Intellektuelle / Intellektuellen*); after endungsloses *manch* strong (*manch heimlicher Pfad, manch kluge Leute, manch Überflüssiges*). Also ↑1526: *manche gute Gründe* beside *manche guten Gründe*.

#### mehrere (↑428)

D-pattern (↑428, 355–356); plural: *mehrere Stunden, auf mehreren Reisen, mehrere ihrer Stücke*. The collective neuter singular *mehreres* is dated (↑428). Adjective after it: parallel strong: *mehrere dunkle Gestalten, mehrerer bewaffneter Helfershelfer, mehrere Beamte, mehrerer Freiwilliger* (↑1526 table). Not to be confused with *mehr* (comparative of *viel*, invariable, ↑436).

#### meinesgleichen, deinesgleichen … (↑429)

*meinesgleichen, deinesgleichen, seinesgleichen, ihresgleichen, unseresgleichen, euresgleichen* contain a Genitiv possessive. Pronouns in Nominativ, Akkusativ and Dativ; **no case endings**: *Meinesgleichen handelt nicht so. … durch unseresgleichen anerkannt* (↑429).

#### nichts (↑430)

Features Neutrum Singular. Nominativ, Akkusativ and after prepositions (incl. Dativ prepositions); **no case endings** (↑430, 357). Pronoun (*Aus nichts wird nichts*) and Artikelwort before nominalized adjectives, which are strong: *nichts Gutes, nichts Rechteckiges, nach nichts Geringerem* (↑430, 1524). Spoken regional variants *nix*, *nischt/nüscht* (↑430).

#### sämtlich (↑431)

- 'ganz, vollständig, gesamt'; in the plural an emphatic *alle*. Mostly Artikelwort, rarely pronoun; D-pattern with -en-Genitiv (↑431): *sämtlicher Abfall, fast sämtlichen … Geistes, sämtliche Kirchenglocken, sämtliches* (pronoun).
- Adjective-like after a possessive: *meine sämtlichen Freunde, sein sämtliches Material*. After the definite article only rarely, mainly legal language (*die sämtlichen Mitglieder*); otherwise *sämtliche* itself is the Artikelwort: *Sämtliche Mitglieder …* (↑431).
- Adjective after it (↑1526 table, 1526): singular parallel strong or weak (*sämtliches gedrucktes / gedruckte Material, mit sämtlichem gedrucktem / gedruckten Material, mit sämtlicher vorhandener / vorhandenen Energie, sämtliches Neues / Neue*); plural mostly weak (*sämtliche alten Räume, sämtliche Eingeladenen*; rarer strong: *sämtliche wichtige Meldungen*); Genitiv Plural strong or weak (*sämtlicher politischer / politischen Parteien, sämtlicher Kranker / Kranken*).

#### solch, so ein (↑432)

*solch* is a borderline case between Artikelwort/Pronomen and adjective (↑432):

- **Inflected *solch-*** (D-pattern) as Artikelwort/pronoun, especially in the plural: *solche Leute, das Fällen solcher Bäume*. In the singular, flektiertes *solch* without article is possible (*solches Gras, mit solchem Aufwand*), with countable nouns rarer (*mit solcher Person*) (↑432).
- **After indefinite Artikelwörter only**, *solch* behaves like an adjective: *ein solcher Aufwand, keine solchen Vorschläge, einige solche Vorfälle, mehrere solche Vorbeglaubigungen, einiges solches Material, etwas solches*; **not** after definite ones: *dieser \*solche Aufwand, meine \*solchen Vorschläge, die \*solchen Vorfälle* (↑432). After *ein*, *solch* is strong or weak as an adjective would be: *ein solcher* (strong), *einem solchen* (weak) (↑1526 table).
- **Endungsloses *solch***:
  - before the indefinite article (which then inflects normally): *solch ein Künstler, solch einer Jacke, solch einer* (↑432, 348);
  - as a degree particle before an adjective: *ein solch dickes Buch, solch dicke Bücher*; *so* is the alternative, not only colloquially: *ein so dickes Buch, so dicke Bücher* (↑432);
  - directly before a noun: dated (*solch Verhalten, an solch Unsinn*) (↑432).
- **Colloquial and regional substitutes**: plural *so* (*so Leute, für so Sachen*); regional/spoken *so'ne / sone* (*sone Leute, mit sonen Sprüchen*); *so ein*, reinforced *irgend so ein* (spoken *so'n, irgend so'n, soner*) instead of *ein solcher* (↑432). *so ein dickes Buch* can mean 'ein so dickes Buch' or 'ein solches dickes Buch' (↑432). Equivalent alternatives: *Ein solcher / solch einer / so einer / so jemand gehört hinter Schloss und Riegel*; *etwas solches* = *so etwas / so was* (↑432).
- Adjective after it (↑1526 table, 1526):
  - after inflected *solch-*: weak or parallel strong (*solcher weiche / weicher Stoff, mit solchem alten / altem Material, solche unchristlichen / unchristliche Reden, solcher vereinzelten / vereinzelter Fälle, solches Schöne / Schönes, solche Jugendlichen / Jugendliche*); the Duden's text example *für solche neuen Wege*, *aber auch: für solche neue Wege* (↑432);
  - after *ein* + inflected *solch*: parallel to *solch* (*ein solcher dicker Brocken, ein solches dickes Buch, mit einem solchen großen Aufwand*);
  - after *ein* + uninflected *solch*, and after *solch ein*: as after *ein* (*ein solch dicker Brocken, mit einem solch großen Aufwand, solch ein dicker Brocken, mit solch einem großen Aufwand*);
  - after endungsloses *solch*: strong (*solch harmonischer Ausklang, mit solch altem Material, solch unerwartete Geschenke*).
- *als solches / als solcher* (Kasus-only vs full agreement) and the Genitiv *als eines solchen*: ↑1587, 1535 (Kongruenz).

#### unsereiner (↑433)

From *unser* (Genitiv) + *einer*, now an independent Indefinitpronomen with E-pronominal forms: *unsereiner, für unsereinen, unsereinem* (↑433).

#### viel, wenig (↑434–438)

*viel* and *wenig* are a borderline case between adjective and Artikelwort/Pronomen (↑434):

- **Comparison**: *viel – mehr – meiste*; *wenig – weniger – wenigste* (rarer: *minder – mindeste*) (↑434).
- **Inflected forms** follow the adjective pattern (↑488–491). Like Zahladjektive they can stand after Artikelwörter and are then strong or weak: *mein vieles Geld, die vielen guten Sachen* (↑434).
- **Endungslose forms** *viel, wenig* (and *mehr, weniger*) are used like Artikelwörter/pronouns of the *etwas* type and **never stand after an Artikelwort**: *all das viele / all das \*viel Wasser* (↑434).
- **When inflected vs endungslos** (↑435):

| Context | Form | Examples |
|---|---|---|
| uncountable singular noun (mass, abstract) | mostly endungslos; inflected rare | *viel Licht, wenig Hoffnung, viel Gutes, nur noch wenig Geld*; rare: *vieles Rauchen*; frozen: *Vielen Dank!* |
| same, in the Genitiv | inflected (needed to satisfy the Genitivregel, ↑1534) | *vielen Schlafes, vieler Unterstützung, wenigen Beifalls* |
| plural noun | mostly inflected ('individual items'); endungslos rarer ('collective') | *viele Hunde, vieler Menschen, von wenigen Studenten*; *nicht viel Gedanken, viel Bohnen, wenig Äpfel und Birnen, ohne viel Umstände, mit ganz wenig Ausnahmen* |
| without noun, referring to persons | only inflected | *Das wissen nur wenige. Viele wissen nicht … durch den Beitrag vieler* |
| without noun, neuter singular | mostly endungslos; inflected also usual, especially in the Dativ | *nur wenig retten, mit wenig einverstanden*; *nur weniges retten, mit vielem nicht einverstanden*; mixed: *Mit vielem hält man Haus, mit wenig kommt man aus* |
| same, as Dativobjekt | only inflected | *Das Projekt entspricht vielem, was …* |

- **mehr, weniger** (comparatives) are always endungslos and never stand after Artikelwörter: *mehr Kinder; mehr / weniger waren gekommen* (↑436). (The separate Indefinitum *mehrere*: ↑428.)
- **Superlatives** inflect like ordinary adjectives and normally stand after Artikelwörter: *die meisten Katzen, die wenigsten Weihnachtsbäume, das meiste*. *am meisten / am wenigsten* also occur before nouns and alone: *am meisten Zeit und Kraft, am wenigsten Wasser; am meisten gefunden* (↑437).
- Graduating/temporal adverbial uses (*viel gelacht, nur wenig größer, am wenigsten kalt*) are not declined (↑438).
- **Adjective after it** (↑434, 1526 table, 1526):
  - after inflected *viele/wenige*: normally parallel (strong), like after Zahladjektive: *viele gute Sachen, vieler schöner Putz, unter Beizug vieler bereitwilliger Menschen, wenige wilde Jahre, weniger schöner Schmuck, wenige Auserwählte*; weak is rarer: *so viele guten Sachen* (↑434). In the neuter often weak: *vieles anderes Zeug / vieles andere Zeug, vieles Seltsame / vieles Seltsames*; Dativ *mit vielem kaltem / kalten Wasser, mit wenigem gutem / guten Willen*;
  - after endungsloses *viel/wenig*: strong: *viel unnötiger Aufwand, viel rohes Gemüse, mit viel kaltem Wasser, wenig roter Wein, wenig gute Freunde, viel Seltsames*;
  - when another strong Artikelwort precedes: parallel weak: *die vielen neuen Sachen, das viele Seltsame, das wenige gute Essen, die wenigen Auserwählten*.

#### welch (Indefinitpronomen), irgendwelch, etwelch (↑439)

- *welch-* as Indefinitpronomen replaces a previously mentioned plural or uncountable noun ('some'); D-pattern: *Albert musste am Automaten welche ziehen. … der nicht schon welche hat. … mit welchen geflogen* (↑439). In older literature and in central/southern German it is often left out: *Nimm dir (welche)* (↑439).
- *irgendwelch-*: mostly Artikelwort, rarer pronoun: *irgendwelches aufgelesene Zeug, aus irgendwelcher inneren Tasche, um irgendwelcher erzieherischen Gesichtspunkte willen; Irgendwelche haben … angefangen* (↑439). Adjective after it: weak or parallel strong: *irgendwelches dumme / dummes Zeug, mit irgendwelchem alten / altem Plunder, irgendwelcher klugen / kluger Leute, irgendwelche Reisenden / Reisende* (↑1526 table).
- *etwelch-*: almost only elevated style: *mit etwelchem Glück, für etwelches Kopfzerbrechen, etwelche besondere Tipps* (↑439). Adjective after it: parallel strong (*etwelches ökonomisches Interesse, etwelcher Delegierter*) (↑1526 table).

#### wer, was as Indefinitpronomen (↑440)

- *wer* = 'jemand, einer', colloquial, almost always alone; Akkusativ *wen*, Dativ *wem*; **Genitiv not used**: *Da ist wer ins Wasser gesprungen. Ich habs wem gegeben. Oft trifft man wen, der Bilder malt* (↑440). With a nominalized adjective: *wen Neuen / wen Neues* (↑440, 1586).
- *was* = shortened *etwas*, invariable (↑440, 419).
- *wer, was* hardly ever stand in the Vorfeld (they would be read as interrogatives) (↑440).
- *irgendwer, irgendwas* are standard and have no position restrictions: *Bauen Sie nicht mit irgendwem!* (↑440).

---

### The indefinite article *ein* (↑441–455)

#### Use and the missing plural (↑441–445)

- **Free use** (↑441–442): a noun gets the indefinite article if (1) it is singular, (2) it is countable, (3) there is no semantic reason for another Artikelwort (definite, possessive, interrogative, demonstrative, quantifying). So countable singular nouns normally have *some* Artikelwort, *ein* as the last resort.
- **Bound use** (↑443): some Funktionsverbgefüge (*ein Ende bereiten, eine Entwicklung nehmen, einen Verlauf nehmen*), fixed phrases (*aus einer Mücke einen Elefanten machen*), proverbs (*Ein Unglück kommt selten allein*).
- **No plural** (↑444): the indefinite article exists only in the singular. Plural nouns without reason for another Artikelwort stay article-less ("Nullartikel" in some grammars): *Dort steht eine Palme → Dort stehen Palmen*. The ein-table therefore has *–* in the plural column (↑448).
- Uncountable singular nouns are also article-less (*Otto braucht Ruhe; ohne Kaffee*), unless a sort or portion reading makes them countable: *Das ist ein guter Kaffee. Ich bestellte mir einen Kaffee* (↑444).
- **Countable nouns without *ein*** (↑445):
  - predicative Nominativ naming membership of a socially established group (nationality, origin, profession, function, religion …): *Sie wird Hochbauzeichnerin. Er bleibt Junggeselle*; regional differences, no strict standard: *Er ist (ein) Engländer. Sie ist (eine) Heidelbergerin*. If the noun has an attribute that is not part of the group name, *ein* is required: *Sie ist eine bekannte Schauspielerin*; but *Er ist technischer Zeichner* (the profession is called *technischer Zeichner*);
  - with *als*: *Sie arbeitet als Schlosserin*; with an attribute *ein* is optional: *Sie gilt als (eine) gute Schauspielerin*; also as object: *Er lernt Hochbauzeichner*;
  - in coordinations: *weder Bett noch Bettdecke*; in Telegrammstil: *Blick auf Müllhalde*.

#### The ein family (↑446)

*ein* is indefinite article; indefinite article with *so* (*so ein Kaffee*) or combined with another Artikelwort (*ein jedes Tierchen, manch ein Vertrag, welch ein Zufall*); Indefinitpronomen 'jemand' (*Da soll noch einer drauskommen*), also with *so* (*mit so einer*) or with another Indefinitum (*ein jeder, manch einer*); suppletive Akkusativ/Dativ of *man* (*einen, einem*); reinforced *irgendein(er)*; Kardinalzahl, attributive (*nur noch ein Auge; sein eines Auge; diesem einen See*) or alone (*nur einer; nur eins*); unbestimmtes Zahladjektiv, pluralizable, often opposite *andere* (*die einen Tomaten …, die anderen; die einen sagen dies*) (↑446).

#### The four inflection patterns of the ein family (↑447–452)

**(i) Artikelwort pattern with endungslose forms** (= *kein*, ↑355–356) (↑448). For the indefinite article and all Artikelwörter of the family (*irgendein, manch ein, so ein*), and for the Kardinalzahl when no Artikelwort precedes it (*Ich benötigte nur ein Messer*):

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | ein Löffel | ein**e** Gabel | ein Messer | – |
| Akkusativ | ein**en** Löffel | ein**e** Gabel | ein Messer | – |
| Dativ | ein**em** Löffel | ein**er** Gabel | ein**em** Messer | – |
| Genitiv | ein**es** Löffels | ein**er** Gabel | ein**es** Messers | – |

Genitiv Sg. Mask./Neutr.: only *eines* is standard (↑356).

**(ii) Pronominal pattern without gaps** (↑449). Differs from (i) only in Nominativ Maskulinum (*-er*) and Nominativ/Akkusativ Neutrum (long *-es* or short *-s*). Used when **no inflected word follows in the same case**: elliptical Artikelwort (*das dort eins/eines aus Stahl; einer für Papa*), Indefinitpronomen (*Irgendeiner kann dir helfen*), Kardinalzahl without preceding Artikelwort (*nicht nur eins/eines; Nur einer kann …*):

| | Maskulinum | Femininum | Neutrum |
|---|---|---|---|
| Nominativ | ein**er** | ein**e** | ein**es** / ein**s** |
| Akkusativ | ein**en** | ein**e** | ein**es** / ein**s** |
| Dativ | ein**em** | ein**er** | ein**em** |
| Genitiv | ein**es** | ein**er** | ein**es** |

The short *-s* is possible only in Nominativ/Akkusativ Neutrum, never in the Genitiv: *Nach Aussage eines der Zeugen* (↑355). The pronominal Genitiv *eines* is still fully usable (*eines der führenden Anbieter*) (↑356). If an inflected adjective follows, pattern (i) applies again: *Das hier ist ein silbernes Messer, das dort ein stählernes* (↑449).

**(iii) Strong adjective forms** (↑450): only for the Kardinalzahl and the unbestimmtes Zahladjektiv **after an endungsloses Artikelwort**, i.e. in the cells where *mein/sein/kein/ein* are endungslos: *Der Pirat rieb sein eines Auge* (short form excluded: *sein \*eins Auge*); *Du bist mein einer und einziger Liebhaber*; *dessen eines Rad*; *Sein einer Bruder lebt in Paris, sein anderer in London*.

**(iv) Weak adjective forms** (↑451): for the Kardinalzahl and the unbestimmtes Zahladjektiv **after Artikelwörter with an ending**: *an diesem einen Tag, für dieses eine Fest, Der eine Bruder …, die einen sagen dies*. Derived paradigm (weak adjective endings):

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | der ein**e** | die ein**e** | das ein**e** | die ein**en** |
| Akkusativ | den ein**en** | die ein**e** | das ein**e** | die ein**en** |
| Dativ | dem ein**en** | der ein**en** | dem ein**en** | den ein**en** |
| Genitiv | des ein**en** | der ein**en** | des ein**en** | der ein**en** |

Summary (↑452): every member of the family follows the pattern expected in its syntactic configuration; only the Kardinalzahl *ein* switches between Artikelwort/pronoun behaviour (i, ii) and adjective behaviour (iii, iv): *Der Pirat hat nur ein Auge. Der Kapitän nur eins (eines). Der Pirat rieb sein eines Auge. Doch dieses eine Auge sah alles.*

#### Uninflected ein, eins, and ein in compound numbers (↑453–455)

**Uninflected *ein*** (↑453), always beside the inflected form:

| Context | Uninflected | Inflected alternative |
|---|---|---|
| *ein und derselbe* | *in ein und demselben Gesetz; ist ein und derselbe* | *nach einem und demselben Prinzip; eine und dieselbe; einer und derselbe* |
| *ein oder andere* | *das ein oder andere Ass* | *das eine oder andere* |
| *ein oder mehrere* | *für ein oder mehrere Personen* | *an eine oder mehrere Personen* |
| Kardinalzahlen joined by *bis*, *oder* | *nach ein bis vier Tagen; zwischen ein und vier Wochen; ein oder zwei Tage lang* | *nach einem bis vier Tagen; einen oder zwei Tage lang* |
| fractions (more often inflected) | *in ein Drittel der Fälle* | *in einem Drittel der Fälle* (more frequent) |
| occasionally other masc./neutr. measure nouns (inflected more frequent) | *mit ein Liter Wasser; mit ein Dutzend Gipfeln; in ein Meter Tiefe; für ein Meter Buchenholz* | *mit einem Liter; mit einem Dutzend; in einem Meter Tiefe; für einen Meter* |
| before *Uhr* | *um ein Uhr, kurz nach ein Uhr* | (but without *Uhr*: *um eins, kurz nach eins*) |
| inside compound numbers | *im Alter von hundertundein Jahren* | see ↑455 |

**eins** (↑454) is used predicatively and in counting and arithmetic: *Wir sind uns eins. Das ist mir eins. Eins, zwei, drei. Ein mal eins ist eins. 1,5 = eins Komma fünf; 5,1 = fünf Komma eins; Die Uhr schlug eins; auf Platz eins*. *5,1 Meter* is read *fünf Komma eins / ein Meter*.

**ein as last part of a compound number** (↑455), three options:

1. *ein* inflected, noun singular (a coordination ellipsis): *Tausendundeine Nacht, mit tausendundeinem Sommerwind, hundertundeinen Termin*. As subject, the verb may be singular or plural: *Tausendundeine Facette … eröffnet sich; … grüßen tausendundeine Blumenart*.
2. *ein* uninflected, noun plural; verb plural: *mit tausendundein Ideen, von tausendundein Pferden; … machten sich tausendundein Ideen breit*. Where the inflection of *ein* would be endungslos anyway (Nom. Mask., Nom./Akk. Neutr.), singular and plural are both correct: *Tausendundein Grund; tausendundein Bücher; Hundertundein Buch lag/lagen auf dem Tisch; Hundertundein Bücher lagen …*.
3. Increasingly common: *-eins* with a plural noun: *die tausendundeins besten Tipps, hundertundeins ausgefallene Ideen*.

---

### Notes for the analyzer

#### (a) Information needed to determine the form

- **Definite article**: Genus and Numerus of the noun, Kasus of the NP; whether a preposition precedes and whether fusion is obligatory (nominalized infinitive/adjective, abstract/mass noun, Unikum, proper name, date, generic, idiom, known institution), blocked (cataphoric relative clause, anaphoric stressed article) or optional (↑925–928); whether a noun or an adjective follows (article short forms) or nothing does (long forms *denen, deren/derer, dessen* = Demonstrativpronomen, ↑383).
- **Relative *der/welcher***: Genus/Numerus from the antecedent (with the exceptions of ↑1590–1600); Kasus from the relative phrase's function in the relative clause, including any preposition; for the Genitiv: prenominal attribute (*deren* only) vs object/after preposition (*derer/deren*). For *das/was*: the type of antecedent (neuter noun vs neuter pronoun/nominalized adjective/whole clause).
- **Interrogative**: *wer* vs *was* by person vs thing; Kasus from function; for *welcher*: Genus/Numerus/Kasus of the noun, plus whether it has Genitiv *-s* (*welchen* possible); for *was für ein*: Kasus from function, Numerus and countability of the noun (no *ein* in plural/uncountable; *welche/welchen* pronominally).
- **Indefinita**: the lexical item fixes the pattern (overview table). Further inputs: Artikelwort vs pronoun use (does an inflected word follow in the same case?), countability and number of the noun (*all* Sg vs Pl, *jeder* only countable, *viel/wenig* inflected vs endungslos), whether another Artikelwort precedes (*die vielen*, *ein jeder*, *ein solcher*, *die beiden*: adjectival inflection), Genitiv and whether the noun has *-s* (choice *-es/-en*).
- **Indefinite article / ein family**: Genus/Kasus; whether a noun/adjective follows (i) or not (ii); whether an Artikelwort precedes and whether it has an ending ((iii) vs (iv)); plural → no article.

#### (b) Syncretisms and ambiguities

- Definite article (↑384): *der* = Nom. Sg. Mask. / Dat. Sg. Fem. / Gen. Sg. Fem. / Gen. Pl.; *die* = Nom./Akk. Sg. Fem. / Nom./Akk. Pl.; *den* = Akk. Sg. Mask. / Dat. Pl.; *dem* = Dat. Sg. Mask./Neutr.; *das* = Nom./Akk. Sg. Neutr.; *des* = Gen. Sg. Mask./Neutr. The noun's form (and gender) usually resolves it (*der Gabel* = Dat./Gen.; *der Sachen* = Gen. Pl.).
- Fused forms hide the article: *im, am, beim, vom, zum* = Dat. Sg. Mask. **or** Neutr.; *zur* = Dat. Sg. Fem.; *ins, ans, aufs, übers …* = Akk. Sg. Neutr.; *übern, hintern …* = Akk. Sg. Mask. (rarely Dat. Pl.).
- Relative/demonstrative/article *der/die/das* share all short forms; only *dessen, deren, derer, denen* identify a pronoun. *deren* = Gen. Sg. Fem. or Gen. Pl. *dessen* = Gen. Sg. Mask. or Neutr.
- *wer/was*, *welcher*, *der/die/das* each occur as interrogative, relative and (for *wer/was/welch-*) indefinite: same forms, function only from syntax (↑350, 446). *welche* can be interrogative, relative or indefinite 'some'.
- *was* = Nom. = Akk. (= Dat. after prepositions). *wer* is fixed Mask. Sg. regardless of the referent.
- D-pattern: *-er* = Nom. Sg. Mask. / Dat. Sg. Fem. / Gen. Sg. Fem. / Gen. Pl.; *-e* = Nom./Akk. Sg. Fem. / Nom./Akk. Pl.; *-en* = Akk. Sg. Mask. / Dat. Pl. (and Gen. Sg. Mask./Neutr. variant); *-em* = Dat. Sg. Mask./Neutr.; *-es* = Nom./Akk. Sg. Neutr. / Gen. Sg. Mask./Neutr. (↑355–356).
- E-pattern: *ein* = Nom. Sg. Mask. / Nom./Akk. Sg. Neutr.; *eine* = Nom./Akk. Sg. Fem.; *einer* = Dat./Gen. Sg. Fem. **and** pronominal Nom. Sg. Mask.; *eines* = Gen. Sg. Mask./Neutr. **and** pronominal Nom./Akk. Sg. Neutr.; *einen, einem* are also the Akk./Dat. of *man*.
- *jemand/niemand* endungslos = Nom. = Akk. = Dat.
- Invariable words (*etwas, nichts, genug, ein paar, ein bisschen, -erlei, meinesgleichen*, endungsloses *viel/wenig/all/manch/solch/welch*) carry no case information; case must come from the noun, adjective or syntax.

#### (c) Cases where several forms are correct

- Fusion: *aufs / auf das*, *vorm / vor dem*, *übers / über das* etc. outside the obligatory and blocked contexts (↑384, 928). Note *in vollem Umfang* vs *im vollen Umfang*: both correct, different meaning (↑927).
- Relative Genitiv: *derer / deren* (object, after preposition); fem. *welcher / deren / derer* (↑376, 403); *der / welcher* as relative pronoun throughout (↑403); *was / das* after *etwas* and (mostly *was*) after nominalized neuter adjectives; *für das / wofür*, *mit dem / womit* (↑404, 1656–1657).
- *welches / welchen*, *jedes / jeden*, *alles / allen*, *manches / manchen* etc. in Gen. Sg. Mask./Neutr. before a noun with Genitiv *-s* (↑356, 407).
- *mit wem alles / mit wem allem* (↑405).
- *all*: endungslos or inflected before *der/dieser/mein* in the plural and Nom./Akk. Sg. Fem. (*all diese / alle diese*, *all meine Mühe / alle meine Mühe*); *all das / alles das / das alles*; *bei alldem / bei alledem*; *mit dem allem / allen*, *mit diesem allem / allen* (↑410).
- *beide*: *wir beide / wir beiden* (↑1529).
- *ein bisschen / einem bisschen* (Dativ); *kein bisschen / keinem bisschen* (↑414).
- *jemand / jemanden* (Akk.), *jemand / jemandem* (Dat.); with nominalized adjective: *jemand Besseres / jemanden Besseres / jemand Besseren / jemanden Besseren*; Dativ *jemand Unbekanntem / jemandem Unbekanntem*; *niemand anderes / anderer / anders*; *wen Neuen / wen Neues* (↑424, 1586, 440).
- *mancher / manch ein*; *solch ein / ein solcher / so ein*; *ein solch dickes / ein so dickes Buch* (↑427, 432).
- *viel / viele* with plural nouns, *wenig / weniges* and *viel / vieles* in neuter singular without noun (except Dativobjekt: inflected only) (↑435).
- Adjective inflection after *einige, manche (Pl), sämtlich-, solch-, irgendwelch-, viele (Neutr.), ein jeder*: strong and weak both attested and listed by the Duden (↑1526 table; details above); Dativ *-em / -en* on a second adjective (↑1527).
- *eins / eines* (pronominal Nom./Akk. Neutr.) (↑449); uninflected/inflected *ein* in *ein und derselbe*, *das ein(e) oder andere*, *ein(em) bis vier Tagen*, *ein(em) Drittel*, *ein(em) Liter* (↑453); *tausendundeine Nacht / tausendundein Ideen / tausendundeins Ideen*, *Hundertundein Buch lag/lagen* (↑455).
- Article presence: *Er ist (ein) Engländer*; *Sie gilt als (eine) gute Schauspielerin* (↑445).
- *Welches ist der größte Tisch? / Welcher ist der größte Tisch?*; *beides / beide sind Studentinnen* (↑352, 407).

#### (d) Good distractors (forms the Duden marks as wrong or as a typical confusion)

- Unfused article in obligatory-fusion contexts: *\*zu dem Arbeiten, \*zu dem Mond, \*zu der Sonne, \*in das Wasser springen, \*in dem Rhein, \*bei dem DGB, \*von dem Wolf zu dem Hund, \*hinter das Licht führen* (↑389–390, 398, 925). Conversely, a fused form where fusion is blocked: *zum Zahnarzt, der ihr gestern empfohlen wurde* → *zu dem Zahnarzt, der …* (↑926). Fusion with a Genitiv article does not exist.
- Article short form where the pronoun needs the long form (↑374, 383, 402): elliptical *mit den des letzten Jahres* (→ *denen*); as relative pronoun *den* for Dat. Pl. (→ *denen*), *des* for Gen. Sg. Mask./Neutr. (→ *dessen*), *der* for Gen. Sg. Fem./Pl. (→ *deren/derer*). These short forms are not forms of the relative pronoun at all.
- *derer* before a noun (*die Freundin, \*derer Mann* → *deren*) (↑376); *\*dessem, \*derem*; *\*dessen neuesten* / *\*deren besten* (adjective must be strong after *dessen/deren*) (↑375).
- Relative *\*welches / \*welchen* as Genitiv Sg. Mask./Neutr. pronoun (→ *dessen*) (↑403, 1535).
- Relative *was* after a neuter noun (*das Boot, was …* instead of *das Boot, das …*): regional, not standard (↑1658).
- *wes* for *wessen*: archaic, today only in proverbs (accept it there); *\*Wem gleicht dieses Haus?* as a question about a thing (↑404, 406).
- Gen. Sg. Mask./Neutr. *-en* without noun *-s*: *\*jeden Studenten* (↑1534). For *der, dieser, jener, ein, kein, mein* only *-es* is standard; *-en* forms occur in fixed phrases (*am Ersten diesen Monats, Menschen meinen Alters, keinen Blickes*) but are "not yet generally accepted": treat as non-standard (↑356, 1534).
- Pronominal Genitiv in *-es*: *\*der Einsatz jedes, \*der Verbrauch alles* (↑356).
- *\*einer* for Gen. Sg. Mask./Neutr. before a partitive plural: *\*einer Ihrer Herren* (→ *eines*) (↑416).
- Endungslose Artikelwort form used as pronoun: *\*Das weiß kein* (→ *keiner*), *nicht dein Messer, sondern \*mein* (→ *meins*); likewise elliptical *ein* (→ *eins/eines*, *einer*) (↑355, 449, 1522). Conversely, the short pronominal form before a noun in pattern (iii): *sein \*eins Auge* (↑450).
- Indefinitum after an article: *die \*allen Bücher*; *all das \*viel Wasser* (→ *viele*); *dieser \*solche Aufwand, meine \*solchen Vorschläge, die \*solchen Vorfälle* (↑409, 432, 434).
- Dativ *-en* after *jemand/niemand/wer*: *von jemandem \*Unbekannten, mit jemand \*Unbekannten, nach wem \*Netten* (→ *-em*); Dativ *mit jemanden* alone is regional, not standard (↑424, 1586).
- *ihr* for the possessive after *man* (*\*Man sieht ihre eigene Hand nicht*) (↑351).
- *die ganzen Bewohner* for *alle Bewohner*: colloquial, not wrong as such, but not standard (↑410).
- *ein* has no plural: in the plural the article position stays empty (*Dort stehen Palmen*), so any *ein*-form offered for a plural noun is wrong (↑444).
- Confusing the four ein-patterns in exercises: offer *ein / eins / eines / einer / einen / einem* together, since the right one depends on whether an inflected word follows and on the preceding Artikelwort (↑448–451).

## Adjektiv

Sources: Duden chapter "Das Adjektiv" (§3.1–3.7, ↑456–515) and, for the choice between strong and weak endings, the Kongruenz chapter, section "Die Verteilung der grammatischen Merkmale in der Nominalphrase" (§2.1–2.3, ↑1516–1529).

### Overview

- Adjectives inflect for Kasus, Numerus and Genus. Like pronouns, and unlike Substantive, they have no fixed Genus; they occur in all three: *ein heißer Tipp, eine heiße Nacht, ein heißes Gefühl*. There are also uninflected forms: *Dein Tipp war heiß.* (↑456)
- Every adjective has two sets of endings, **stark** and **schwach**: *ein heißer Kaffee* (stark), *der heiße Kaffee* (schwach). Which set is used is decided by syntax, not by the lexeme (↑456, ↑488).
- Most adjectives form Komparativ and Superlativ (*heiß – heißer – am heißesten; das neue / neuere / neueste Programm*) (↑456).
- Test for the word class: only adjectives can stand between the definite article and the noun (*die sichere Rückkehr*, but *\*die vielleichte Rückkehr* → *vielleicht* is an Adverb) (↑457).
- Everything here applies to **adjectivally used Partizipien** too (*das versinkende Schiff, ein einladendes Hotel, die eingeladenen Gäste*). Restrictions on Partizip I: it cannot be compared (*\*der bellendere Hund*), cannot be a predicative with a copula verb (*\*Der Hund ist bellend*), and cannot be negated with *un-*. These restrictions fall away once a participle has become an independent adjective: *bedeutend – bedeutender – bedeutendste; Die Rolle ist bedeutend; unbedeutend* (↑458).

### When is an adjective inflected? (Gebrauch im Satz)

The way the adjective is used decides whether it is inflected (↑460):

| Use | Inflected? | Example |
|---|---|---|
| attributive, before the noun | yes (normal case) | *ein alter Fischer, aus zähem Leder* |
| attributive, noun omitted (Ellipse) or split off (Fernstellung) | yes | *die kleinen (Fische)*; *Socken trägt sie nur weiße* |
| substantivized (nominalisiert) | yes, with adjectival endings | *die Neuen, etwas Gutes* |
| predicative | no | *Anna ist heute etwas blass.* |
| adverbial | no | *Die Kinder schrien laut.* |
| special constructions (fixed phrases, colour words, *-er* place-name derivatives, postposed adjectives) | no | *auf gut Glück, ein lila Kleid, die Kieler Innenstadt, Forelle blau* |

#### Attributive use, inflected (↑461–463)

- A pre-posed attributive adjective agrees with its noun in Kasus, Numerus and Genus. The ending type (strong or weak) follows the Wortgruppenflexion rules below (↑462, ↑1517–1533).
- Several pre-posed adjectives are **all** inflected. This holds whether they are coordinated (*weitere, erfolgreiche Versuche*: with a comma in writing) or stacked (*weitere erfolgreiche Versuche*: no comma). The comma does not change the form (↑462). For stacked adjectives the Duden gives an ordering preference: Zahladjektive > relational adjectives of space or time > qualifying adjectives > material adjectives > origin or domain adjectives (*die dritte schlechte schulische Leistung; drei weitere hübsche rote seidene französische Krawatten*) (↑462).
- **Fernstellung** (split noun phrase, noun moved to the front for emphasis): the stranded adjective is still attributive and inflected as if the phrase were intact: *[Reisen] hat sie schon [viele] unternommen. [Kopfsalat] bekommst du dort [ganz frischen].* (↑461, ↑1380).
- **Ellipse** (noun omitted to avoid repetition): still attributive and inflected: *Die großen Fische fressen die kleinen. Das rote Lämpchen leuchtete, das blaue blinkte.* Compare the substantivized form *Die Großen fressen die Kleinen* (↑461).
- **Postposed inflected adjectives** (loose appendix, read as elliptical): *Geister, gute wie schlechte, …; Kinder, auch kleinere, …; die Früchte, vor allem die unreifen* (↑463). The elliptical phrase takes the endings it would have with its own Artikelwort or without one.
- **Adjective before a compound noun**: the adjective agrees with the whole compound, that is with its Grundwort (last element). It should refer to the whole compound (*das laute Kindergeschrei*), not to the first element only (*\*das kleine Kindergeschrei, \*der vierstöckige Hausbesitzer*). Repairs: dissolve the compound (*das Geschrei kleiner Kinder*) or merge the adjective into it. Inside such a compound the adjective is either uninflected (*Kleinkinderspielzeug, Altherrenverband, Rotkreuzschwester, Altweibersommer*) or has a frozen *-e* (*Armeleuteschloss, Saure-Gurken-Zeit, Loseblattausgabe, Dummejungenstreich, Rote-Kreuz-Fahne, mit der Armesünderglocke*). Inflecting the internal adjective in agreement with the Grundwort (*ein Dummerjungenstreich, des Dummenjungenstreichs, der Roten-Kreuz-Schwester, der Losenblattausgabe, der Armensünderglocke*) is "anfechtbar" and should be avoided. Some phrases where the adjective logically belongs to the first element are established and written as separate words: *evangelisches Pfarrhaus, die deutsche Sprachwissenschaft, das Bürgerliche Gesetzbuch, medizinische Buchhandlung* (↑471).

#### Attributive use, uninflected (↑464–470)

Pre-posed attributive adjectives are normally inflected. Uninflected ones are special cases (↑464):

1. **Fixed phrases**, relics of older usage. The noun is often a Neutrum in Nominativ or Akkusativ: *auf gut Glück, ein halb Dutzend, ruhig Blut, ein gut Teil, ein gehörig Stück, gut Freund, lieb Kind*; before proper names: *Klein Michael, in ganz England, von halb Deutschland*; proverbs: *Gut Ding will Weile haben. Ein gut Gewissen ist ein sanftes Ruhekissen*; folk song: *Kein schöner Land* (Komparativ); 18th/19th-century literary language: *ein garstig Lied, ein gefährlich Mann, Schön Rotraut, Jung Siegfried*. Freer present-day use is occasional and colloquial: *mit kalt Wasser, Bad mit warm Wasser* (↑465).
2. **Merged adjective + noun** (often proper names): *kölnisch Wasser* (also *Kölnischwasser*), Swiss *der alt Bundesrat*, *Alt-Wien, Groß-Berlin, Groß-Gerau, Schwäbisch Gmünd, Preußisch Oldendorf* (↑465).
3. **Colour adjectives and other adjectives ending in a full vowel** (*Vollvokal*): see "Never-inflected adjectives" below (↑466).
4. **Derivatives in *-er* from geographic names**: *die Kieler Innenstadt, der Stuttgarter Stiftskirche, der Bad Dürkheimer Wurstmarkt, die Castrop-Rauxeler Musiker*. In standard language these count as **uninflected adjectives**: the form ends in *-er* in every case, gender and number. Historically they come from inhabitant nouns used as preposed genitives. How they are formed cannot be predicted: does *-en* drop (*Bremen → Bremer*, but *Dresden → Dresdener/Dresdner*)? Is there Umlaut (*Wernigerode → Wernigeröder*, but *Ebenrode → Ebenroder*)? Use a dictionary (↑467).
5. **Derivatives in *-er* from numbers** usually form compounds with the noun: *Zweierbeziehung, Fünfergruppe, Sechserpack, 100er-Pack, Neunzigerjahre*. Especially with *Jahre* they can also be uninflected adjectives: *die neunziger Jahre, die zwanziger Jahre* (↑468).
6. Cardinal numbers and fractions (↑514), *viel/wenig* (↑434) and *solch* (↑432): see the Zahladjektive subsection and the Artikelwörter section.

Uninflected **postposed** adjectives (↑469–470):
- *Enge Nachträge* (no comma): product names and technical language (*Whisky pur, Forelle blau, Henkell trocken; Nadelfeilen rund nach DIN 8342*), press style (*Leben pur, Sport total*), some fixed phrases (*mein Mann selig, tausend Euro bar, Max Schulze jun.*), older poetry (*Röslein rot, Hänschen klein*) (↑469).
- *Lockere Nachträge* (set off by commas), roughly equivalent to relative clauses and open only to adjectives that can also be predicative: *Die Sekretärin, müde und abgespannt, legt die Füße auf das Pult. … drei Schrauben, verzinkt, …* (↑470).

#### Predicative use (↑476–477)

Predicative adjectives are uninflected. This covers predicatives with copula verbs (*Anna ist blass. Die Kinder wurden unruhig*), with verbs of judgement (*Sie nannte den Vorschlag unkonventionell*), depictive predicatives (*Otto mag Tomaten lieber roh*), resultative predicatives (*Otto strich die Wand hellblau*), and combinations with *als* or *für* (*bezeichnete den Vorschlag als unkonventionell; hielt ihn für unkonventionell*) (↑476).

**Overlap with attributive use**: if a predicative noun phrase has an elided noun, the adjective is attributive inside that phrase and **inflected**. Such phrases normally have an Artikelwort: *Dieses Problem ist ein öffentliches* (= *ein öffentliches Problem*). *Der eine Wein ist ein spanischer, der andere ein italienischer. Diese Schülerin ist die schnellste.* This is typical of relational adjectives, which otherwise cannot be predicative, and of superlatives. With other adjectives it is stylistically disputed but attested: *Deine Meinungen nenne ich weibische* (↑477).

#### Adverbial use (↑478)

Adverbial adjectives are uninflected. They can modify a verb (*Er läuft schnell*), the sentence (*Rita kommt sicher noch*), another adjective (*ein entsetzlich kalter Wind*), an adverb, a preposition or a subjunction (*tief unten, schräg neben, kurz nachdem*). The Duden does not reclassify them as Adverbien (↑478).

**Adverbial + attributive vs. two attributives**. This matters for the analyzer because both forms are correct, with different meanings (↑478):
- *in einer ähnlich schwierigen Lage* (only *schwierig* inflected: "similarly difficult") vs. *in einer ähnlichen schwierigen Lage* (both inflected: "a similar difficult situation").
- *ein abschreckend hässliches Bild* vs. *ein abschreckendes hässliches Bild*.
- *einen ganz dicken Roman* ("very thick") vs. *den ganzen dicken Roman* ("the whole thick novel").
- With substantivized adjectives: *etwas unheimlich Spannendes* vs. *etwas Unheimliches, Spannendes*; *dem eisern Schweigenden; die finster Entschlossenen*.

When a verb is nominalized, an adverbial adjective usually becomes attributive and inflected: *Die Kinder schrien laut → ihr lautes Schreien* (↑478).

#### Prepositions and conjunctions with adjectives (↑479)

- Preposition + **uninflected** adjective forms a prepositional phrase: *seit ewig, von fern, von nah und fern, über kurz oder lang, von früh bis spät; für dumm verkaufen, für bedenkenswert halten* (↑479). Similar fixed preposition + adjective formulas: *von klein auf, nach unbekannt verreisen, für ungültig erklären, durch dick und dünn* (↑474).
- Preposition + **inflected** substantivized adjective: *von Flüssigem, auf Besseres*; fixed without article: *von Nahem, bis auf Weiteres, nicht von Gutem* (↑479).
- *als* + adjective: *gilt als zuverlässig* (uninflected) vs. *als Jüngste* (substantivized, inflected) (↑479).

#### Restrictions that bear on inflection (↑480–485)

- Whenever attributive use is possible, substantivized use is possible too (↑480).
- Adjectives used **only attributively** therefore always appear inflected, or substantivized. Cardinal numbers are the exception: they are attributive but largely uninflected (↑511). The group covers relational adjectives of place or time (*obige, hiesige, dortige, gestrige, heutige, morgendliche, diesjährige, mittlere*), of belonging, origin, domain or material (*väterlich, ärztlich, französisch* in the sense of origin, *städtisch, steuerlich, silbern, hölzern*), and most Zahladjektive (*am dritten Tag, die gesamte Bevölkerung, unzählige Leserbriefe*). Some can also be predicative or adverbial in other senses (*Helgoland ist deutsch; Die Zuschauer sind zahlreich erschienen*), and *andere* has a special uninflected form *anders* (↑481, ↑487).
- Adjectives used **only predicatively** cannot be inflected and cannot stand between article and noun (some grammars call them Adverbien or "Adkopula"): *quitt, untertan, zugetan, abhold, eingedenk, teilhaftig, anheischig, vorstellig, handgemein, gewahr, habhaft, gewillt, abspenstig, ausfindig*; pair formulas *klipp und klar, null und nichtig, recht und billig, fix und fertig, gang und gäbe*; words with homonymous nouns *angst, schuld, gram, pleite, leid*; colloquial *meschugge, plemplem, futsch, spitze, schnuppe*; adverbial too: *barfuß, umsonst*, colloquial *klasse, hammer, hölle, schrott, mega*. Exceptions: *fit, kaputt, tipptopp* are used attributively, mainly in colloquial language, and are then inflected (*ein fitter Bursche, das kaputte Fahrrad, eine tipptoppe Arbeit*). Poetic licence: *in gang und gäber Schwärmerei* (Th. Mann) (↑484–485).

### The uninflected form (↑487)

- Uninflected adjectives normally have no ending. The stem ends in a consonant (*hart, grün, seltsam*) or a full vowel (*froh, treu*) (↑487).
- **Optional *-e***: some adjectives have a final *-e*, read as an extension of a one-syllable stem, mostly after *b, d, g, s* (it avoids Auslautverhärtung). **Both forms are correct**, and which one dominates varies with no firm rule: *trübe/trüb, mürbe/mürb, fade/fad, milde/mild, müde/müd, träge/träg, feige/feig, böse/bös, lose/los* (↑487).
- With some other adjectives the *-e* form occurs only in older literary language and in colloquial northern German: *irre, sachte, zähe*. Some have specialised meanings: *dicke verdient, feste gesoffen* (colloquial) (↑487).
- **Forms in *-s***: a few adjectives have an uninflected form in *-s*: *andere → anders* (*Mein Eindruck war ganz anders*), *besondere → besonders* (*nicht so besonders*) (↑487, ↑481).

### Never-inflected adjectives (↑460, ↑466, ↑467, ↑508)

| Group | Examples | Notes |
|---|---|---|
| Colour words, many derived from nouns | *lila, rosa, orange, oliv, türkis, ultramarin, magenta, ocker, creme, beige* | *ein lila Kleid, ein rosa Hemd, ein beige Hemd, ein orange Kleidungsstück* |
| Other adjectives with stem-final full vowel | *prima, trendy, sexy* | *eine prima Idee, eine trendy Tasche, eine sexy Stimme* |
| *-er* derivatives of place names | *Kieler, Berliner, Stuttgarter* | invariable *-er* (↑467) |
| *-er* derivatives of numbers before *Jahre* | *die neunziger Jahre* | otherwise compounds (↑468) |
| Fractions before units | *ein zehntel Millimeter, eine viertel Stunde* | ↑514 |
| Only-predicative words | *quitt, pleite, schuld* … | ↑484 |

The Duden says the following about variation and status (↑466):
- Inflection is becoming more frequent, "vor allem bei geläufigeren Farbwörtern": *eine ockere Färbung, ein pinkes Auto, ein beiges T-Shirt*. The Duden cites these as attested usage and does not mark them as errors.
- **Colloquially**, an *n* is inserted after a stem-final full vowel: *das lilane Trikot, ein rosanes Wildschwein*.
- For *orange* there are also forms in *-en*, on the pattern *Gold → golden*: *die orangene Revolution, ein orangenes Kleid*, alongside *ein oranges Kleid*.
- In **Ellipse**, inflection is required, because uninflected forms are impossible there: *behaltet nur das rosane; so lang wie ein oranges* (↑466). An uninflectable adjective cannot be used elliptically (*\*nicht eine rosa*), in Fernstellung (*Socken trägt sie nur \*rosa*), or substantivized (*Sie trägt nichts \*Lila*) (↑460).
- **Traditional standard language** avoids the problem with *-farben/-farbig* compounds (*ein rosafarbiges Kleid, eine cremefarbene Tasche*), compounds with basic colours (*rosarot, olivgrün*), or prepositional phrases with the noun (*ein Kleid in Rosa*) (↑466).
- Non-inflectable adjectives have no comparison: *prima, rosa, oliv* (jocular exception: *das rosaste aller Säugetiere*) (↑508).

### Inflected forms (↑488–495)

#### What determines the form (↑488)

- Attributive adjectives take Kasus, Numerus and Genus from their noun. There are no gender distinctions in the Plural.
- For **substantivized** adjectives, the meaning decides Numerus and Genus, and the function in the sentence decides the Kasus.
- Every adjective can be inflected strong or weak. Unlike with nouns, the pattern is not fixed by the lexeme but controlled by syntax. The basic rule (↑488):

> **Wenn dem Adjektiv ein Artikelwort mit Flexionsendung vorangeht, wird das Adjektiv schwach flektiert, sonst stark.**
> (If the adjective is preceded by an Artikelwort that carries an inflectional ending, the adjective is weak; otherwise it is strong.)

For the precise version and its exceptions, see "Wortgruppenflexion" below.

#### Strong declension (starke Flexion) (↑489)

The strong endings largely match those of Artikelwörter and pronouns, in particular the paradigm of *dieser* (↑355). The one exception is **Genitiv Singular Maskulinum/Neutrum, which in present-day German always ends in *-en*** (not *-es*) (↑489, ↑356). The table below is checked against the page image; the Duden highlights all endings.

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | kalt**er** Rauch | kalt**e** Milch | kalt**es** Wasser | kalt**e** Sachen |
| Akkusativ | kalt**en** Rauch | kalt**e** Milch | kalt**es** Wasser | kalt**e** Sachen |
| Dativ | kalt**em** Rauch | kalt**er** Milch | kalt**em** Wasser | kalt**en** Sachen |
| Genitiv | kalt**en** Rauchs | kalt**er** Milch | kalt**en** Wassers | kalt**er** Sachen |

#### Weak declension (schwache Flexion) (↑490)

There are only two weak endings, *-e* and *-en*. ***-en*** appears in the Plural, in the Dativ and Genitiv, and, in the Singular, in the Akkusativ of the Maskulinum only. Everywhere else the ending is ***-e***. In the strong and the weak declension alike, Nominativ and Akkusativ differ only in the Maskulinum Singular (↑490). Checked against the page image; the Duden highlights the *-en* cells.

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | dieser kalt**e** Rauch | diese kalt**e** Milch | dieses kalt**e** Wasser | diese kalt**en** Sachen |
| Akkusativ | diesen kalt**en** Rauch | diese kalt**e** Milch | dieses kalt**e** Wasser | diese kalt**en** Sachen |
| Dativ | diesem kalt**en** Rauch | dieser kalt**en** Milch | diesem kalt**en** Wasser | diesen kalt**en** Sachen |
| Genitiv | dieses kalt**en** Rauchs | dieser kalt**en** Milch | dieses kalt**en** Wassers | dieser kalt**en** Sachen |

#### After *ein, kein* and the possessives (the "mixed" pattern) (↑491, ↑1521)

The Artikelwörter of type *ein, kein, mein* (possessives *mein, dein, sein, ihr, unser* …) have **no ending in three cells**: Nominativ Singular Maskulinum and Nominativ/Akkusativ Singular Neutrum. By the basic rule, the adjective is **strong** in exactly those three cells and **weak** everywhere else. Some grammars call this a separate "gemischte" declension. The Duden calls that "eine unnötige Verkomplizierung": the forms follow directly from the basic rule once you know where the Artikelwort has no ending (↑491, ↑1521). Checked against the page image; the Duden highlights only the strong endings, which fall on the Artikelwort except in the three cells marked ★.

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | kein kalt**er** Rauch ★ | keine kalt**e** Milch | kein kalt**es** Wasser ★ | keine kalt**en** Sachen |
| Akkusativ | keinen kalt**en** Rauch | keine kalt**e** Milch | kein kalt**es** Wasser ★ | keine kalt**en** Sachen |
| Dativ | keinem kalt**en** Rauch | keiner kalt**en** Milch | keinem kalt**en** Wasser | keinen kalt**en** Sachen |
| Genitiv | keines kalt**en** Rauchs | keiner kalt**en** Milch | keines kalt**en** Wassers | keiner kalt**en** Sachen |

*ein* has no Plural. A plural noun phrase without an article is strong: *kalte Sachen*.

#### Ending matrix (for implementation)

Derived from the three tables above: S = strong, W = weak, M = after *ein/kein/mein* ("mixed"). The cells where S and W differ are the ones the Schwankungen affect (rank table, ↑1526).

| | Mask. S | Mask. W | Mask. M | Fem. S | Fem. W | Fem. M | Neutr. S | Neutr. W | Neutr. M | Pl. S | Pl. W | Pl. M (*keine, meine*) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nom | -er | -e | -er | -e | -e | -e | -es | -e | -es | -e | -en | -en |
| Akk | -en | -en | -en | -e | -e | -e | -es | -e | -es | -e | -en | -en |
| Dat | -em | -en | -en | -er | -en | -en | -em | -en | -en | -en | -en | -en |
| Gen | -en | -en | -en | -er | -en | -en | -en | -en | -en | -er | -en | -en |

Cells where strong and weak are **identical**: Akk Sg Mask (*-en*), Gen Sg Mask/Neutr (*-en*), Nom/Akk Sg Fem (*-e*), Dat Pl (*-en*) (↑1526, the rank table leaves these out for that reason).

#### Comparative and superlative forms inflect the same way (↑496)

Komparativ and Superlativ forms add the normal strong or weak endings after the degree suffix: *das dick-er-e Buch, ein dick-er-es Buch, das dick-st-e Buch, sein dick-st-es Buch, in dessen dick-st-em Buch* (↑496). Comparison is covered below.

#### Stem changes before endings (↑493–495)

These rules apply to all vowel-initial suffixes: the inflectional endings *-e, -er, -en, -em, -es* and the Komparativ suffix *-er* (↑494, ↑499).

**(i) Adjectives in unstressed *-el*** (*dunkel, eitel, nobel, respektabel, penibel*):
- Normally the stem *e* is deleted: *ein dunkler Wald, in einem dunklen Wald, einen noblen Herrn, ein eitles Beginnen, eine respektable Leistung, diese penible Affäre*; Komparativ *dunkler, peniblere* (↑494).
- Less used today: keep the stem *e* and shorten the ending *-en* (rarely *-em*) instead: *im Dunkeln, den stolzen, eiteln Sinn* (↑494).

**(ii) Adjectives of German origin in unstressed *-er*** (*finster, munter, heiter, sauber, locker, ander-*):
- Normally both *e*'s stay: *ein finsterer Wald, ein finsteres Gesicht, eine andere Lösung*; Komparativ *finsterer* (↑494).
- The endings *-en* and (less often) *-em* can be shortened to *-n*, *-m*: *mit finsteren/finstern Zügen, aus anderen/andern Gründen, unter anderem/anderm* (↑494).
- The stem *-er* is shortened:
  - occasionally in poetic language: *mit heitrer* (usually *heiterer*) *Miene, die muntre* (usually *muntere*) *Gesellschaft*;
  - occasionally when another suffix follows the sequence *-er* + Komparativ *-er*: *ein saubreres* (usually *saubereres*) *Zimmer, eine lockrere* (usually *lockerere*) *Beziehung*;
  - **predominantly after a diphthong**: *ein teures* (less often *teueres*) *Kleid, mit ungeheurer* (less often *ungeheuerer*) *Gewalt, die sauren* (less often *saueren*) *Gurken*; Komparativ *teurer* (less often *teuerer*), *saurer* (less often *sauerer*);
  - **in adjectives from Latin or Romance languages**: *eine illustre Gesellschaft* (*illustere* still uncommon), *ein makabrer Fund* (*makaberer* already frequent), *eine integre Mitarbeiterin* (less often *integere*), *eine mediokre Leistung* (*mediokere* uncommon).
- Adjectives from **other languages** usually keep the *e*: *eine koschere Speise, eine clevere Lösung* (↑494).
- The sequence *-ererer* is avoided: *?saubererer, ?saubrerer Raum* (↑494).

**(iii) Adjectives in *-en*** (*trocken, eben, eigen*, and Partizip II forms such as *gefroren, zerbrochen*):
- The stem *e* usually stays, and **the endings are never shortened**: *ein ebenes Gelände, in trockenem Zustand, gefrorenes Wasser, eine zerbrochene Ampulle*; Komparativ *trockener, ebener* (↑494).
- The stem *-en* is shortened occasionally in poetry (*ein goldnes*, usually *goldenes*, *Ei*), occasionally in Partizip II (*gefrornes, zerbrochne*, usually *gefrorenes, zerbrochene*), and occasionally before Komparativ *-er* + another suffix (*ein ebneres*, usually *ebeneres*, *Gelände; trocknere*, usually *trockenere*, *Füße*) (↑494).

**(iv) *hoch***: the final consonant disappears before vowel-initial suffixes: *Das Haus ist hoch*, but *das hohe Haus, die hohen Häuser*; Komparativ *höher, ein höheres Haus*; but Superlativ *das höchste Haus*, because *-st* begins with a consonant (↑495).

**(v) Stems with optional *-e*** (*müde/müd, böse/bös, lose/los*, ↑487): the Duden treats the *-e* as a stem extension and gives superlatives built on the bare stem (*müd(e) – müdeste, los(e) – loseste, fad(e) – fadeste*, ↑500). Hence, *(inference, not stated explicitly in the Duden)*: when you inflect, the stem *-e* merges with the ending (*müd-er, müd-e, müd-es*, never *\*müdeer*). The same holds for *leise, weise* and the like *(not from Duden)*.

### Substantivized adjectives and participles (↑472–475)

#### General rules (↑472, ↑488, ↑1519)

- Substantivized adjectives (and participles) **keep adjectival inflection**; they do not switch to a noun declension. They take strong or weak endings by exactly the same Wortgruppenflexion rules: *das kleine Helle / ein kleines Helles; der neue Vorgesetzte / mein neuer Vorgesetzter* (↑472, ↑1519).
- They form noun phrases in any function: *[Die Neuen] mussten vorn Platz nehmen. Ich legte [alles noch Brauchbare] beiseite. Dieses Armband ist [etwas ganz Besonderes]. Eine Gruppe [Arbeitsloser]* (Genitivattribut, strong Gen Pl) (↑472).
- Genus and Numerus come from the meaning (↑472, ↑488):
  - **Maskulinum** for persons, usually male, sometimes generic: *der Neue, ein Verwandter, jeder Delegierte, ein Unbekannter*.
  - **Femininum** for female persons: *die Neue, eine Verwandte, jede Delegierte, eine Unbekannte*.
  - **Plural** has no gender and covers both: *die Neuen, meine Verwandten, alle Delegierten, einige Unbekannte*.
  - **Neutrum** usually means "uncountable", has no Plural, and refers to inanimate things or abstractions: *das Neue, etwas Gutes, alles Brauchbare, einiges Unbekanntes*. It also refers to young beings, with a Plural: *ihr Junges / ihre Jungen, das Kleine schrie*.
  - Lexical fields impose their own Genus and Numerus: beer types are Neutrum and countable (*ein Dunkles, zwei Helle*), wine types are Maskulinum (*einen Roten*), geometry terms are Femininum (*die Gerade, eine Parallele, die Diagonale*).
- Keep elliptical and substantivized use apart: *zwei helle (Biere)* vs. *zwei Helle*; *die beste (Läuferin)* vs. *die Beste* (↑472). The forms are the same; only the capitalization differs.

Paradigms derived from ↑489–491 (the Duden gives no table for them), with *Angestellte(r)*:

| | Maskulinum | Femininum | Plural |
|---|---|---|---|
| Nominativ | der Angestellt**e** / ein Angestellt**er** | die Angestellt**e** / eine Angestellt**e** | die Angestellt**en** / Angestellt**e** |
| Akkusativ | den Angestellt**en** / einen Angestellt**en** | die Angestellt**e** / eine Angestellt**e** | die Angestellt**en** / Angestellt**e** |
| Dativ | dem Angestellt**en** / einem Angestellt**en** | der Angestellt**en** / einer Angestellt**en** | den Angestellt**en** / Angestellt**en** |
| Genitiv | des Angestellt**en** / eines Angestellt**en** | der Angestellt**en** / einer Angestellt**en** | der Angestellt**en** / Angestellt**er** |

Neutrum: *das Neu**e**, dem Neu**en**, des Neu**en*** (weak); *etwas Neu**es**, mit etwas Neu**em*** (strong after the endingless *etwas*, ↑1524).

#### Language and colour names (↑473)

These have both a syntactic substantivization (adjectival endings) and an endingless lexical noun.
- **Language names**: the noun form (*Deutsch, Englisch*) dominates in compounds with a noun as first element (*das Beamtendeutsch, das Wissenschaftsenglisch*) and when a particular variety is meant, which attributes often signal (*das Deutsch des 18. Jahrhunderts, sein Deutsch, das gute Deutsch, das australische Englisch*). Otherwise the adjectival form is used (*das Deutsche, des Deutschen, im Plattdeutschen, aus dem Französischen ins Spanische*) (↑473).
- **Adjectival language names occur only with weak endings (*-e, -en*)**. Where the rules call for strong inflection, the endingless noun replaces them: *das uns so vertraute Deutsche*, but *unser so vertrautes Deutsch* (*\*unser vertrautes Deutsches* is excluded); *er versteht das Deutsche*, but *er versteht kein Deutsch* (↑473).
- **Genitiv** after *des, dieses, meines*: the adjectival *-en* form often replaces the noun genitive (endingless, or less often *-s*). All three are listed: *des Beamtendeutschen* (often) / *des Beamtendeutsch / des Beamtendeutschs*; *des guten Deutschen / Deutsch / Deutschs*; *Ihres Englischen / Englisch / Englischs* (↑473).
- **Colour names**: the adjectival forms usually carry a more or less concrete secondary meaning (*das Weiße in den Augen, der Blick ins Grüne, des Grünen im Bezirk*). The noun forms: *dieses Grün*. In traditional standard language the **Genitiv *-s* is obligatory** (*des Gelbs*; *des Gelb* is attested). The **Plural *-s* is colloquial** (*die Blaus und Violetts, zwei unterschiedliche Blau*). After a final s-sound there is no Plural *-s*: *zwei unterschiedliche Weiß* (↑473).

#### Other endingless substantivizations (↑474)

Formulaic, often paired, with no endings: *Jung und Alt, Arm und Reich, Groß und Klein, Gleich und Gleich, jenseits von Gut und Böse, kein Arg, ohne Arg*. With prepositions only (prepositional phrase + adverbial adjective): *von klein auf, seit ewig, nach unbekannt, für dumm, von nah und fern, durch dick und dünn, über kurz oder lang*. Mere mentions of adjectives: *auf schuldig plädieren* (↑474).

#### Lexicalized ones that switched to noun declension (↑475)

- Some former substantivized Maskulina are now ordinary nouns:
  - *der Invalide* is a weak noun (class IV): *des Invaliden, die Invaliden, zwei Invaliden*. As an attributive adjective: *ein invalider Mann, zwei invalide Männer*.
  - *der Gläubiger* ('creditor') is a strong noun (class II): *des Gläubigers, zwei Gläubiger*. By contrast *ein Gläubiger* ('believer') is a substantivized adjective: *der Gläubige, des Gläubigen, zwei Gläubige* (↑475).
- **Some Feminina fluctuate** between adjectival and noun inflection. In noun inflection the Dativ and Genitiv Singular end in *-e* like the Nominativ, and the Plural is uniformly *-en*. The second variant below is the noun form (↑475):
  - *mit einer Geraden / Gerade; zwei Gerade / Geraden*
  - *mit einer Parallelen / Parallele; zwei Parallele / Parallelen*
  - *mit einer Variablen / Variable; zwei Variable / Variablen*
  - *in einer Illustrierten / Illustrierte* (the latter rare); *zwei Illustrierte / Illustrierten*
  - The strong adjectival ending *-er* is avoided: *der Schnitt zweier Geraden*, not *zweier ?Gerader* (↑475).

### Wortgruppenflexion: choosing strong vs weak endings

*This subsection is taken from the Kongruenz chapter (syntax part of the Duden), §2 "Die Verteilung der grammatischen Merkmale in der Nominalphrase", ↑1516–1529. The adjective chapter refers there for the strong/weak choice (↑488, ↑492).*

#### Background: features carried by the whole phrase (↑1516–1517)

- Kasus, Numerus and Genus of a noun phrase are often marked jointly by several words (Artikelwort, Adjektiv, Substantiv: the *Merkmalträger*), and one ending often stands for a whole feature bundle (*Merkmalbündel*). Example: *Anna will [diese dicken Bücher] lesen.* Only the combination *diese + dicken + Bücher* narrows it to Nom/Akk Plural, and the sentence then decides Akkusativ (↑1517).
- Knowing the noun's gender and plural form strongly narrows the bundle: *dieser Apfel* → Nom Sg Mask only; *dieser Birne* → Dat or Gen Sg Fem; *dieser Äpfel, dieser Birnen* → Gen Pl only (↑1517).
- Kasus agreement also extends to predicative nouns, *als/wie* phrases and appositions: *Als technischem Zeichner fiel ihm …; mit einem Glas kaltem Wasser* (↑1516; details in ↑1542–1585, another section).
- There is a tendency towards **Monoflexion** (marking the features on only one word). It shows up among other things as a tendency to put *-em* only once or not at all (*nach langem schweren Leiden, mir armen Kerl*), and a tendency to inflect Artikelwörter weakly before a genitive *-s* (*Menschen jeden Alters, am Ersten diesen Monats*) (↑1517, ↑1534).

#### Basic rules (↑1518–1520)

Agreement rule: **in a noun phrase, Artikelwörter and Adjektive agree with the Substantiv in Genus, Numerus and Kasus** (↑1518).

Three assignment rules (*Zuweisungsregeln*) (↑1518):
- **A.** Every noun phrase has exactly one **Hauptmerkmalträger** (main feature carrier). The other words are Nebenmerkmalträger.
- **B.** The Hauptmerkmalträger is the **leftmost** word form, Artikelwort or adjective, **provided it carries an ending**. If it has no ending, the next word to the right is the Hauptmerkmalträger.
- **C.** Adjectives, substantivized ones included, are inflected **in parallel**: either all of them are Hauptmerkmalträger or none is.

Three form rules (*Formregeln*) (↑1518):
1. Artikelwörter have **strong endings** if they are Hauptmerkmalträger, **otherwise no ending at all**.
2. Adjectives have **strong endings** if they are Hauptmerkmalträger, **otherwise weak endings**.
3. Substantive tend to have case endings only when they are Nebenmerkmalträger (details in the noun section, ↑1530–1533).

Examples, Hauptmerkmalträger in bold (↑1519):
- (a) [**D-er** stark-e schwarz-e Kaffee]
- (b) [**Dies-er** stark-e schwarz-e Kaffee]
- (c) [Mein **stark-er schwarz-er** Kaffee]
- (d) [Ein **stark-er schwarz-er** Kaffee]
- (e) [**Stark-er schwarz-er** Kaffee]
- substantivized: [**D-as** klein-e Hell-e], [ein **klein-es Hell-es**], [**D-er** neu-e Vorgesetzt-e], [Mein **neu-er Vorgesetzt-er**]

Derived rule of thumb (*Merksatz*, not an elementary rule; it follows from B, C and form rule 2) (↑1519):

> **Adjektive werden nur dann schwach flektiert, wenn ihnen ein Artikelwort mit Endung vorangeht. (Andernfalls werden sie stark flektiert.)**

The noun itself can be the Hauptmerkmalträger when the phrase has neither an Artikelwort with an ending nor an adjective, as in *[mein Buch]* (↑1522).

**Combined Artikelwörter** (↑1520): *all(e)*, *der/die/das, dieser, jener*, and the possessives can be combined. Each keeps its own inflection, and **the following adjectives follow the last Artikelwort**:
- *all(e) diese netten Leute, all der große Aufwand, all sein großes Vermögen* (after endingless *sein* in Akk Sg N: strong), *all(e) ihre vertrauten Freunde, dieses mein großes Glück, dieser unser liebster Freund, all(e) diese meine schönen Sachen*.
- Coordinated possessive + preposed genitive attribute: the last one decides. *meine und meines Mannes gute Wünsche* (after a genitive attribute: strong) / *meines Mannes und meine guten Wünsche* (after *meine*: weak) (↑1520, ↑1274).
- Variation *dem allem / dem allen*: ↑1527 (v), ↑410.

#### Artikelwörter without an ending (↑1521–1524)

There are three types of endingless Artikelwörter.

**(i) Type *mein*** (possessives *mein, dein, sein, ihr, unser*, plus *ein, kein*). They are inflected like *dieser* but have **no ending in Nominativ Singular Maskulinum and Nominativ/Akkusativ Singular Neutrum** (↑355, 369, 448). There the adjective becomes the Hauptmerkmalträger and is strong: *ein dick-er Roman, ein dick-es Buch*. Everywhere else it is weak: *in einem dicken Roman*. The Duden rejects a separate "gemischte Flexion" as unnecessary (↑1521).

**Ellipsis and split phrases** (↑1522). Rule A must never be violated. When the noun is left out, an endingless *mein*-type word would leave the phrase with no Hauptmerkmalträger, so it **takes endings itself**:
- *Das ist nicht dein Buch, sondern \*mein* → *sondern mein(e)s*.
- *Das weiß kein Mensch* → *\*Das weiß kein* → *Das weiß keiner*.
- In a split noun phrase, each part needs its own Hauptmerkmalträger: *Es war [kein brauner Zucker] vorhanden* → *[Zucker] war [kein brauner] vorhanden* (adjective strong); *\*[Brauner Zucker] war [kein] vorhanden* → *[Brauner Zucker] war [keiner] vorhanden*.

**(ii) Type *welch*** (↑1523). Some Artikelwörter that are otherwise inflected adjectivally have no ending in particular uses. The adjective is then strong:
- *welch* in exclamations: *[Welches dicke Buch] liest sie?* but *[Welch dickes Buch] sie da wieder liest!*
- *manch* in rather elevated style: *[manches kluge Buch]* vs. *[manch kluges Buch]*.
- In the same way (from the table in ↑1526): endingless *solch* (*solch harmonischer Ausklang, mit solch altem Material, solch unerwartete Geschenke*), *viel* (*viel unnötiger Aufwand, viel rohes Gemüse, mit viel kaltem Wasser, viel Seltsames*), *wenig* (*wenig roter Wein, wenig gute Freunde, wenig Sicheres*), and *all* followed by the Artikelwort it combines with (see above).

**(iii) Type *etwas*** (↑1524). Artikelwörter and pronouns with substantival (non-adjectival) inflection: *etwas, nichts, genug*, words in *-erlei* (↑357). Used as Artikelwort they make the next word the Hauptmerkmalträger, so a following adjective is **strong**: *[etwas braun-er Zucker], [allerlei nett-e klein-e Sachen], [nichts Genauer-es]*. **Cardinal numbers** behave alike: *[drei Bücher]*, and an adjective after an endingless numeral is strong (*zwei invalide Männer*, ↑475; *zwei Helle*, ↑472).

From the tables in ↑1526 the following always count as "no inflected Artikelwort", so the adjective is strong: **the genitive forms *dessen, deren, wessen***, and preposed genitive attributes (*Bellos lautes Kläffen*, ↑462; *meines Mannes gute Wünsche*, ↑1520).

#### Variation in adjective inflection (Schwankungen) (↑1525–1529)

Variation occurs in four areas (↑1525): (i) after Artikelwörter and adjectives of certain meaning groups (↑1526); (ii) in the Dativ Singular (↑1527); (iii) with substantivized adjectives (↑1528); (iv) after Personalpronomen (↑1529).

##### (i) After Artikelwörter, adjectives and pronouns of particular meanings (↑1526)

Two factors cause deviations from the basic rule: **the meaning of the introducing word** and **the form of the ending** (↑1526).

- After strongly inflected **Artikelwörter denoting an indefinite quantity (but not a totality)**, a following adjective is either weak, as after Artikelwörter generally, or **strong, as after Zahladjektive**: *manche gute Gründe* (beside weak *manche guten Gründe*); *einiges brauchbares Material* (beside weak *einiges brauchbare Material*).
- Conversely, after **adjectives with this meaning**, following adjectives are sometimes inflected as after strong Artikelwörter, that is weak: *vieles brauchbare Material* (beside strong *vieles brauchbares Material*).
- Likewise, after **adjectives close to demonstratives or to *alle*** (↑372), the following adjectives tend to be weak: *folgende wichtigen Meldungen* (beside strong *folgende wichtige Meldungen*); *folgendes wichtige Ergebnis* (beside *folgendes wichtiges Ergebnis*); *sämtliche wichtigen Meldungen* (less often strong *sämtliche wichtige Meldungen*); *sämtliches brauchbare Material* (beside *sämtliches brauchbares Material*).

**Which cells are affected: rank order of the endings** (Müller 2002, Wiese 2004). Only cells where strong and weak differ are listed (↑1526):

| Rang | stark | schwach | Merkmalbündel |
|---|---|---|---|
| 1 | -em | -en | Dativ Singular Maskulinum/Neutrum |
| 2 | -es | -e | Nominativ/Akkusativ Singular Neutrum |
| 3 | -er | -e | Nominativ Singular Maskulinum |
| 4 | -er | -en | Dativ/Genitiv Singular Femininum |
| 5 | -er | -en | Genitiv Plural |
| 6 | -e | -en | Nominativ/Akkusativ Plural |

- Shift **strong → weak** spreads in the order 1 → 6: it shows up first in the Dativ Singular (*-em → -en*).
- Shift **weak → strong** spreads in the order 6 → 1: it shows up first in Nom/Akk Plural (*-en → -e*) (↑1526).

**Endings of the following adjective, by introducing word** (after Wiese 2004 and the Duden corpus; checked against the page image). "+" = the strong ending in the column head; "–" = the weak ending instead; parentheses presumably mark the less frequent variant (the Duden does not define them) (↑1526):

| Introducing word | 6: -e (Nom/Akk Pl) | 5: -er (Gen Pl) | 4: -er (Dat/Gen Sg Fem) | 3: -er (Nom Sg Mask) | 2: -es (Nom/Akk Sg Neutr) | 1: -em (Dat Sg Mask/Neutr) |
|---|---|---|---|---|---|---|
| ordinary adjectives (↑1528) | + | + | + | + | + | (–) + |
| *andere* | + | + | + | + | + | (–) + |
| *viele* | + | + | + | + | (–) + | (–) + |
| *irgendwelche* | – + | – + | – + | – + | – + | – + |
| *manche* | – + | (–) + | – (+) | – (+) | – | – |
| *alle* | – | – | – | – | – | – |

**Recommended standard usage per introducing word**. This is the Duden's table of what predominates in present-day standard language and can be recommended to learners of German as a foreign language. Texts do contain deviating forms, both current (*so manch anderes gute Stück; trotz vieler guten Kritiken*) and older literary ones (*anderes überholte Gerümpel* (Carossa), *einiges milde Nachsehen* (Th. Mann), *mit vieler klassischen Gelehrsamkeit* (Lessing)). "Parallel" means the Artikelwort and the adjective are inflected the same way, so both are strong (↑1526). Rows are checked against the page images.

| Introducing word | Following attributive / substantivized adjective | Examples |
|---|---|---|
| *alle* | **weak** (↑1520) | *alles brauchbare Material, alle neugierigen Besucher, aller neuen Fahrpläne, bei allem bösen Gewissen; alles Wichtige, alle Anwesenden, aller Beteiligten* |
| *andere* | **parallel strong** | *anderes gedrucktes Material, bei anderer seelischer Verfassung, andere gute Vorschläge, mit anderem unwichtigem/unwichtigen Zeug* (↑1527); *anderes Unverarbeitetes, mit anderem Neuem/Neuen* |
| | after another strong Artikelwort: parallel weak | *das andere gedruckte Material, die anderen guten Vorschläge, mit dem anderen Neuen* |
| *beide* (↑413) | **weak** | *beide kleinen Hunde, die Zukunft beider jungen Menschen, beide geschlossenen Augen; beide Angestellten, der Weg beider Reisenden* |
| | after another strong Artikelwort: parallel weak | *die beiden kleinen Hunde, der Weg der beiden Reisenden* |
| *dessen, deren* (↑375–376) | **always strong** | *deren jüngere Geschwister; an dessen siebentem Jahrestag; an deren äußerster Spitze; Otto und dessen Ältestem* |
| *dreier* (↑511) | **parallel strong** | *wegen dreier schwerer Unfälle, der Vortrag dreier Studierender* |
| *du* | **strong** (↑1529); Dativ also weak (↑1527) | *du fauler Kerl, mit dir faulem/faulen Kerl, du Größenwahnsinniger* |
| *einige, etliche, etwelche* | **parallel strong** | *einiger jugendlicher Unverstand, etwelches ökonomisches Interesse, einiges zerbrochenes Glas, nach einiger erfolgreicher Zurwehrsetzung, etliche schöne dicke Bücher, die Spitzen einiger großer Radnägel, nach einigem längerem/längeren Warten* (↑1527); *einiges Neues* (substantivized Neutrum also weak: *einiges Neue*, ↑1528), *mit einigem Neuem/Neuen, einige besonders Fromme, etliche Neugierige, die Freilassung einiger Gefangener, die Meinung etwelcher Delegierter* |
| *folgende* | **parallel strong or weak** | *folgender überraschender / überraschende Anblick, folgendes schauderhaftes / schauderhafte Geschehnis, nach folgendem wirksamem/wirksamen Prinzip, folgende auffallende / auffallenden Fakten, wegen folgender wichtiger / wichtigen Ereignisse; folgendes Neues / Neue, mit folgendem Angestellten* (rarely *Angestelltem*) |
| | after another strong Artikelwort: parallel weak | *der folgende überraschende Anblick, wegen der folgenden wichtigen Ereignisse, das folgende Neue* |
| *ich* | **strong** (↑1529); Dativ also weak (↑1527) | *ich armes Huhn, mit mir armer / armen Frau, ich Unschuldiger* |
| *ihr* | **Nominativ mostly weak, otherwise strong** (↑1529) | *ihr fleißige / fleißigen Leser, für euch fleißige Leser; ihr Fleißige / Fleißigen, für euch Fleißige, ihr beide / beiden* |
| *irgendwelcher* | **weak or parallel strong** | *irgendwelches dumme / dummes Zeug, mit irgendwelchem alten/altem Plunder, irgendwelcher klugen / kluger Leute; irgendwelches Neue / Neues, irgendwelche Reisenden / Reisende* |
| *jeder* | **weak** | *jeder kluge Mensch, mit jedem neuen Tag* |
| | after endingless *ein* + *jeder*: strong or weak | *ein jeder kluger / kluge Mensch; ein jedes gutes / gute Ding* |
| | after inflected *ein* + *jeder*: weak | *mit einem jeden neuen Tag* |
| *kein* | after endingless *kein*: strong | *kein einziges Wort, kein Einziger* |
| | otherwise weak | *keine besseren Nachrichten, mit keinem einzigen Wort, mit keinem Einzigen* |
| *manche* | **Singular: weak** | *mancher heimliche Pfad, manches umfangreiche wissenschaftliche Werk, in mancher heißen Stunde, mit manchem zärtlichen Seufzer; manches Überflüssige, mancher Gutwillige, mit mancher Geliebten* |
| | **Plural: parallel strong or weak** | *manche kluge / klugen Leute, mancher deutscher und spanischer / deutschen und spanischen Politiker; manche Intellektuelle / Intellektuellen, die Zukunft mancher Deutscher / Deutschen* |
| | after endingless *manch*: strong | *manch heimlicher Pfad, manch kluge Leute, manch Überflüssiges* |
| *mehrere* | **parallel strong** | *mehrere dunkle Gestalten, mehrerer bewaffneter Helfershelfer; mehrere Beamte, mehrerer Freiwilliger* |
| *sämtliche* | **Singular: parallel strong or weak** | *sämtliches gedrucktes / gedruckte Material, mit sämtlichem gedrucktem/gedruckten Material, mit sämtlicher vorhandener / vorhandenen Energie; sämtliches Neues / Neue* (↑1528) |
| | **Plural: mostly weak; Genitiv Plural: parallel strong or weak** | *sämtliche alten Räume, sämtlicher politischer / politischen Parteien; sämtliche Eingeladenen, sämtlicher Kranker / Kranken* |
| *solche* (↑432) | **weak or parallel strong** | *solcher weiche / weicher Stoff, mit solchem alten/altem Material, solche unchristlichen / unchristliche Reden, solcher vereinzelten / vereinzelter Fälle; solches Schöne / Schönes* (↑1528), *solche Jugendlichen / Jugendliche* |
| | *ein* + inflected *solch*: as after *ein* (↑1521), i.e. parallel to *solch* | *ein solcher dicker Brocken, ein solches dickes Buch, mit einem solchen großen Aufwand* |
| | *ein* + uninflected *solch*: as after *ein* | *ein solch dicker Brocken, ein solch dickes Buch, mit einem solch großen Aufwand* |
| | after *solch ein*: as after *ein* | *solch ein dicker Brocken, solch ein dickes Buch, mit solch einem großen Aufwand* |
| | after endingless *solch*: strong | *solch harmonischer Ausklang, mit solch altem Material, solch unerwartete Geschenke* |
| *viele* | **parallel strong, Neutrum often weak** | *vieler schöner Putz, viele neue Sachen, vieler bereitwilliger Menschen, vieles anderes / andere Zeug, mit vielem kaltem/kalten Wasser; vieles Seltsame / Seltsames* (↑1528), *viele Kleinwüchsige, vieler Unbeteiligter* |
| | after endingless *viel*: strong | *viel unnötiger Aufwand, viel rohes Gemüse, mit viel kaltem Wasser, viel Seltsames* |
| | after another strong Artikelwort: parallel weak | *die vielen neuen Sachen, das viele Seltsame* |
| *welcher* | **weak** | *welcher andere Text, welches reizende Mädchen, mit welchem unerschütterlichen Willen, auf welche verschiedenen Arten; welcher Reisende, welches Schöne, mit welchem Neuen, welche Mächtigen* |
| *wenige* (↑434–435) | **parallel strong** | *weniger schöner Schmuck, weniges gutes Essen, mit weniger geballter Energie, mit wenigem gutem/guten Willen, wenige wilde Jahre, weniger hoher Kerzen; weniges Gutes, mit wenigem Neuem/Neuen, wenige Auserwählte, weniger Reicher* |
| | after endingless *wenig*: strong | *wenig roter Wein, wenig gute Freunde, wenig Sicheres* |
| | after another strong Artikelwort: parallel weak | *das wenige gute Essen, die wenigen Auserwählten* |
| *wessen* (↑406) | **always strong** | *Wessen liebstes Spielzeug …? Von wessen bester Freundin …? Wessen Liebster …?* |
| *wir* | **Nominativ often weak, otherwise strong** (↑1529) | *wir brave / braven Bürger, für uns brave Bürger; wir Studierende / Studierenden, für uns Studierende, wir beide / beiden* |
| *zweier* (↑511) | **parallel strong** | *der Bau zweier hoher Häuser, die Tipps zweier Eingeweihter* |

Further rules from ↑1526:
- Article-less **demonstrative adjectives** *obige, erstere, letztere, besagte, fragliche, selbige* (↑372) behave like *folgende* (strong or weak): *besagte alte / alten Bücher; bei obiger neuer / neuen Nummer; besagter wichtiger / wichtige Vorteil* (↑492).
- **After other strong adjectives**, standard language uses parallel, that is **strong**, inflection: *derartige hässliche Vorkommnisse, einzelne vorstehende Haare, das Verhalten gewisser Delegierter, zahlreiche höhere Beamte* (↑1526).

##### (ii) Dativ Singular: *-em* vs *-en* (↑1527)

In the Dativ Singular Maskulinum/Neutrum the strong ending *-em* is often replaced by *-en*. Three factors overlap: the phonological conspicuousness of *-em*; Monoflexion (*-em* is replaced mainly when it is not the first ending that marks the Dativ); and the closeness of the preceding adjective to an Artikelwort (↑1527). In detail:

1. **Default: standard language requires *-em***: *in stummem Schmerz, bei starkem Wind, nach langem Warten*. Wrong: *\*in stummen Schmerz, \*bei starken Wind, \*nach langen Warten*. One accepted exception, read as an Akkusativ (↑914): *ab nächsten Dienstag* (beside *ab nächstem Dienstag*), but only *ab dem nächsten Dienstag* (↑1527).
2. **Several strong attributive adjectives in a row**: from the second adjective on, *-en* may occur, especially when the first is a Zahladjektiv: *nach langem schweren Leiden; aus hartem dunkelbraunen tropischen Holz; nach vielem guten Zureden; unter weiterem guten Rühren*. **Standard language prefers parallel *-em***: *nach langem schwerem Leiden; aus hartem dunkelbraunem tropischem Holz; nach vielem gutem Zureden* (↑1527). The table above also lists *mit anderem unwichtigem/unwichtigen Zeug, nach einigem längerem/längeren Warten, nach folgendem wirksamem/wirksamen Prinzip, mit irgendwelchem alten/altem Plunder, mit sämtlichem gedrucktem/gedruckten Material, mit solchem alten/altem Material, mit vielem kaltem/kalten Wasser, mit wenigem gutem/guten Willen* (↑1526).
3. **Substantivization after an attributive adjective**: ***-en* predominates**, but parallel *-em* also occurs: *zwischen weltfremdem Gelehrten* (beside *Gelehrtem*); *in Annas tiefstem Inneren* (beside *Innerem*). After quantity words: *mit anderem Neuem/Neuen, mit einigem Neuem/Neuen, mit wenigem Neuem/Neuen; mit folgendem Angestellten* (rarely *Angestelltem*) (↑1527, ↑1526).
4. **Dativ assigned through agreement** (↑1515): sometimes even the first or only adjective gets *-en*. **Standard language accepts only *-em*** in these constructions:
   - *als/wie* phrases: *das Bild von Christus als gutem Hirten; ihm gelang als Erstem …* Wrong: *\*als guten Hirten, \*als Zweiten*.
   - partitive apposition: *bei einem Glas türkischem Schwarztee*. Wrong: *\*mit einem Glas kalten Wasser*.
   - apposition after *jemand/niemand* (↑1586): *mit jemand Lebendigem*. Wrong: *\*mit jemand Unbekannten*. The adjective chapter (↑492) lists *mit jemand Vertrautem/Vertrauten* as an example of Dativ fluctuation without giving a verdict; ↑1527 states explicitly that only *-em* is standard. Cross-check with ↑1586.

   **Exceptions where *-en* is also correct**:
   - apposition to a Personalpronomen: *mir armem Kerl / mir armen Kerl; dir Glücklichem / dir Glücklichen*;
   - substantivizations used as titles before personal names (↑1573): *Frau von Ex-SPD-Vorsitzendem Müntefering* / *von SPD-Vorsitzenden Franz Müntefering* (↑1527).
5. **Combined Artikelwörter / pronouns** (↑1520): replacement by *-en* is only partly accepted: *mit dem allem / allen* is accepted (↑410), but *\*in diesem meinen Körper* is not. Standard language allows only *in diesem meinem Körper* (↑1527).
6. **Feminine *-er* (Dativ/Genitiv Singular) and Genitiv Plural *-er***: the phonological factor is missing here, so the tendency towards weak *-en* is weaker (↑1527):
   - Attributive adjectives: **parallel strong inflection is the norm**. *mit harter, schlecht bezahlter Arbeit; nach guter deutscher Art; eine Reihe weiterer hervorragender Leistungen und persönlicher Bestleistungen*. Questionable (marked ?): *mit harter, schlecht bezahlten Arbeit; nach guter deutschen Art; weiterer hervorragenden Leistungen*.
   - Feminine substantivizations in the Dativ Singular after an attributive adjective **fluctuate**: *Bahn muss deutscher Reisenden / deutscher Reisender Schadenersatz zahlen*.
   - Substantivizations in the Genitiv Plural: **parallel strong predominates**: *die Zahl deutscher Reisender, deutscher Studierender*. Deviations stand out: *Unterhaltungen deutscher Ausgewanderten* (Goethe's title, often misquoted), *die Abwanderung deutscher Studierenden*.
   - *als/wie* phrases and partitive appositions: **only strong *-er* is correct**: *mir als öffentlicher Person; mit einem Stückchen loser Tapete*. After a Personalpronomen *-en* is also possible: *Mir kluger Frau / Mir klugen Frau ist das sofort aufgefallen* (↑1527).

##### (iii) Substantivizations after a strong adjective (↑1528)

When a substantivized adjective follows a strong attributive adjective, it sometimes has a weak ending against the basic rule. Beyond the cases already covered (↑1526–1527), standard language accepts this in **Nominativ/Akkusativ Neutrum (*-e* instead of *-es*)**, especially when the substantivization is lexicalized (↑1528):
- *anderes Brauchbare* (less often) / *anderes Brauchbares* (predominant).
- *mein ganzes Innere, ein anmutiges Äußere* (less often) / *mein ganzes Inneres, ein anmutiges Äußeres* (predominant); *sein unvorteilhaftes Äußeres / Äußere* (↑492).
- The same holds after strong indefinites that otherwise take parallel strong inflection: *einiges Interessante* (less often) / *einiges Interessantes* (predominant) (↑1528).

See also ↑1573 (titles before names), ↑1586 (after *jemand, niemand, wer*) and ↑475 (adjectival vs noun inflection); these belong to other sections.

##### (iv) After Personalpronomen (↑1529)

An apposition is a noun phrase of its own (↑1550). So an adjective in an apposition **without an inflected Artikelwort is strong**, after personal pronouns too (↑1529):
- *ich dummer Kerl, für mich dummen Kerl; ich arme Frau, für mich arme Frau; ich armes Huhn; du Armer, du Arme, du armes Ding; für uns Arbeitslose, von uns Arbeitslosen; für euch liebe Kollegen, mit euch lieben Kollegen; Sie verantwortungsloses Subjekt, Sie Glücklicher*.
- **Dativ Singular**: besides strong *-em* / *-er*, **weak *-en* is also correct**: *von mir dummem Kerl / von mir dummen Kerl; von mir armer Frau / von mir armen Frau* (↑1529, ↑1527).
- **Nominativ Plural after *wir* and *ihr***: **weak forms occur and are more frequent**, since these pronouns behave like Artikelwörter here. The strong forms are **also standard**, slightly less frequent: *wir jüngeren Theaterleute / wir jüngere Theaterleute; wir Jüngeren / wir Ältere*. The ↑1526 table words it as: *wir* "Nominativ often weak, otherwise strong"; *ihr* "Nominativ mostly weak, otherwise strong"; *wir beide / wir beiden, ihr beide / ihr beiden* (↑1529).

### Comparison (Komparation) (↑496–508)

#### Formation (↑497–502)

- **Komparativ = stem + *-er***; **Superlativ = stem + *-st* or *-est***. Some adjectives also take Umlaut (↑497). The Komparativ suffix follows the same *e*-deletion rules as the inflectional ending *-er* (↑499, ↑494): *dunkler, teurer* (less often *teuerer*), *finsterer, trockener*.
- Attributive and substantivized comparatives and superlatives take the normal strong or weak endings after the suffix (↑496).

**Umlaut** (↑498). Standard language has Umlaut in the Komparativ and Superlativ of these **monosyllabic** adjectives:
- *a*: *alt – älter – älteste*; likewise *arg, arm, hart, kalt, krank, lang, nah* (*näher – nächste*), *scharf, schwach, schwarz, stark, warm*.
- *o*: *grob – gröber – gröbste; groß – größer – größte; hoch – höher – höchste*.
- *u*: *dumm – dümmer – dümmste*; likewise *jung, klug, kurz*.

**Fluctuating** (both forms correct):
- *a*: *bang – banger/bänger – bangste/bängste*; likewise *blass, glatt, karg, nass, schmal*.
- *o*: *fromm – frömmer* (less often *frommer*) *– frömmste* (less often *frommste*); *rot – röter* (less often *roter*) *– röteste* (less often *roteste*).
- *u*: *krumm – krummer/krümmer – krummste/krümmste*.
- Polysyllabic exception: *gesund – gesunder/gesünder – gesundeste/gesündeste* (↑498).

**No Umlaut**: all other monosyllabic adjectives (*blank, froh, bunt*), in particular **all with stem vowel *au*** (*flau, schlau, blau, genau, rau*), and **all polysyllabic adjectives** (*mager, lose, dunkel, sauber*) except *gesund* (↑498).

**Superlative suffix *-st* vs *-est*** (↑500). *-st* is the normal case.
1. ***-est* is required** when both conditions hold:
   - the adjective ends in ***-d, -t, -s, -ss, -ß, -z, -tz, -x, -sk, -sch*** (possibly followed by the optional *-e*, ↑487);
   - **the last syllable has a full vowel**.

   Examples: *fad(e) – fadeste, müd(e) – müdeste, hold – holdeste, fett – fetteste, bunt – bunteste, dreist – dreisteste, sanft – sanfteste, berühmt – berühmteste, gewissenhaft – gewissenhafteste, verstört – verstörteste, los(e) – loseste, lieblos – liebloseste, kraus – krauseste, nass – nasseste, süß – süßeste, schwarz – schwärzeste, spitz – spitzeste, lax – laxeste, brüsk – brüskeste, grotesk – groteskeste, rasch – rascheste, frisch – frischeste*.
2. After those consonants, but with a reduced (schwa) last syllable, ***-st***: *passend – passendste, fesselnd – fesselndste, verbreitet – verbreitetste, gefürchtet – gefürchtetste, erbittert – erbittertste*. Also *-st* after the suffix ***-isch***: *fantastischste, mürrischste*.
3. Stem ends in a **stressed full vowel**: ***-est* predominates, *-st* also correct**: *neueste (neuste), genaueste (genauste), freieste (freiste), roheste (rohste), zäheste (zähste)*.
4. Stem ends in **full vowel + consonant cluster**: ***-st* predominates**, *-est* also occurs with no exact rule; if in doubt choose *-st*: *stumpfste (stumpfeste), mürbste (mürbeste), plumpste (plumpeste), welksten (welkesten), schlankste (schlankeste)*.
5. **All other cases: *-st*** is correct: *kleinste, schiefste* (rarely *schiefeste*), *dümmste, trübste* (rarely *trübeste*), *weichste, ärgste, dickste, edelste, trockenste* (only regionally *trockneste*), *verworrenste, fleißigste, freundlichste*.

**Irregular (partly suppletive) forms** (↑501):

| Positiv | Komparativ | Superlativ |
|---|---|---|
| *groß* | *größer* | *größte* (*\*größeste*, against rule 1) |
| *hoch* | *höher* | *höchste* (↑495) |
| *nah* | *näher* | *nächste* |
| *gut* | *besser* | *beste* |
| *viel* | *mehr* | *meiste* (↑434–438) |
| *wenig* | *weniger* (dominant) / *minder* | *wenigste* / *mindeste* (*mind-* forms mostly in fixed expressions) |

**Isolated superlatives** (↑500): *äußerste, innerste, oberste, unterste, vorderste, hinterste* do not relate directly to the positives *äußere, innere* etc. and have no Komparativ. Adverbially there is no *am* form, but *zu*-compounds: *zuhinterst, zuvorderst*. *letzte* behaves like a superlative (*der Letzte; zuletzt*).

**Compounds of adjective + adjective or adjective + participle** (↑502). Only one part may be compared.
- Normally the first part is compared, and an endingless superlative (without *am*) is then written as one word: *der gut eingerichtete (guteingerichtete) Laden – der besser eingerichtete Laden – der am besten eingerichtete Laden – der besteingerichtete* (*\*besteingerichtetste*) *Laden; ein schwer verständlicher Text – ein noch schwerer verständlicher Text – der schwerstverständliche* (*\*schwerstverständlichste*) *Text*.
- If only the second part can be compared, the whole is a compound: *dichtmaschigere, altmodischster, weittragendsten, vielsagendsten, wohlfeilsten*.
- Some allow both: *schwerer wiegende / schwerwiegendere Gründe; die am schwersten wiegenden / die schwerwiegendsten Gründe; schwerstwiegende* (*\*schwerstwiegendste*).
- Sometimes the meaning differs: *höher fliegende Flugzeuge* vs. *hochfliegendere Pläne*; *der höchstempfindliche Film* ('most sensitive') vs. *der höchst empfindliche Politiker* ('very').
- With *möglich*, avoid double superlatives: *die schnellstmögliche* (*\*schnellstmöglichste*) *Weise, zum nächstmöglichen* (*\*nächstmöglichsten*) *Termin, mit größtmöglicher* (*\*größtmöglichster*) *Sorgfalt* (↑507).

#### Uninflected superlative vs *am -sten* (↑500, ↑506)

- Superlatives **without a declension ending** occur only as **Elativ** ('very high degree'), partly only colloquially: *höchst zufrieden, längst zu Hause, herzlichst eingeladen*; colloquial: *dringendst, allerliebst, fleißigst, übelst, fröhlichst, gediegenst*. Also more or less isolated: *baldigst, tunlichst, gefälligst, ergebenst* (↑500, ↑506).
- Otherwise the adverbial and predicative superlative is the fixed phrase ***am* + superlative + *-en***: *am höchsten* (*\*höchst*), *am längsten* (*\*längst*), *am schnellsten* (*\*schnellst*), *am wichtigsten* (*\*wichtigst*), *am heißesten, am besten* (↑500).
- Predicative alternatives: a noun phrase with an article (*Tamara war die Schnellste. Dieser Termin ist der wichtigste*, ↑477); Elativ *aufs Beste, aufs Freundlichste, nicht im Geringsten*; adverbs in *-ens* (*bestens*) (↑500).
- An attributive superlative is always inflected (*das dickste Buch*). As Elativ it may even follow an indefinite Artikelwort (*ein tiefster Zug, jede leiseste Anspielung*) and appears without an article in phrases such as *bei bester Gesundheit, in tiefster Trauer, mit modernsten Maschinen* (strong endings: no Artikelwort) (↑506).
- Intensified: *aller-, alleraller-* (*die allerschönste, am allerlängsten*) (↑505).
- With only **two** items compared, standard language uses the **Komparativ**: *Anna ist die jüngere* (*\*jüngste*) *der beiden Schwestern* (older usage was freer) (↑505).

#### Adjectives without comparison (↑508)

- Non-gradable meaning: *schriftlich, mündlich, ledig, tot, lebendig, stumm, nackt, hölzern, golden, ganz, halb, dreifach, viereckig*. Comparable in figurative senses: *eine lebendigere Darstellung, im vollsten Licht, mit eisernstem Fleiß*.
- Most compound adjectives, always those with an intensifying first part: *schneeweiß, blutjung, steinreich, urkomisch, riesengroß*; also *blickdicht, handwarm, schulfrei*.
- Adjectives that already express uniqueness or a maximum: *einzig, maximal, minimal*. Reinforcing superlatives are **not standard**: *\*einzigste, \*maximalster, \*minimalstem*. *optimal, ideal* in a relativized sense with comparison (*\*optimaler, \*alleroptimalsten, \*idealer*): "standardsprachlich nicht anerkannt".
- Adjectives negated by word formation: *unrettbar, kinderlos, obdachlos*. Comparison is possible once they are lexicalized: *unordentlicher, die unempfindlichsten, die fruchtloseste, zwanglosere, lieblosere*.
- Origin adjectives (*spanisch, russisch*), comparable when they denote a type: *der schwäbischste unter diesen Dichtern; sah französischer aus*.
- Non-inflectable adjectives: *prima, rosa, oliv*.
- Participles still closely tied to their verb: *\*der verdrießendste Umstand* (→ *der am meisten verdrießende*), *\*das gelesenste Blatt* (→ *das meistgelesene*), *\*der wachsendere Bereich* (→ *der stärker wachsende*). But lexicalized: *eine bedeutendere Zeitung, die schreiendsten Farben, der gefürchtetste Meeresbewohner* (↑508).

### Zahladjektive (↑509–515)

#### Overview of number words (↑509)

"Zahlwort" is a semantic class. Its members belong to different word classes and inflect accordingly (↑509). Checked against the page images:

| Type | Word class | Inflection | Examples |
|---|---|---|---|
| Kardinalzahl *eins/ein* | Adjektiv – Artikelwort/Pronomen | ↑447–455 (Artikelwort section) | *nur noch ein Auge; sein eines Auge* |
| Kardinalzahlen 2–999 999 | Adjektiv | rudimentary (↑511) | *zwei Schachteln; die ersten zehn; auf allen vieren* |
| *beide* | Adjektiv – Artikelwort/Pronomen | like *dieser* (↑355–356), ↑488–491; ↑413 | *beide Augen; beides* |
| *hundert, tausend* | Adjektiv – Substantiv | ↑512 | *viele hundert Zuschauer; Hunderter von Zuschauern* |
| *Dutzend, Million, Milliarde …* | Substantiv | noun declension | *drei Dutzend Eier, acht Millionen Zuschauer* |
| Bruchzahlen | Adjektiv before units, otherwise Substantiv | ↑514 | *ein zehntel Millimeter; ein Zehntel aller Studenten* |
| Ordinalzahlen | Adjektiv | ordinary adjective (↑488–491) | *der erste Tag, jeder hundertste Teilnehmer; Sie wurde Erste* |
| Vervielfältigungszahlen (*doppelt, -fach, -fältig*) | Adjektiv | ordinary adjective | *der doppelte Nutzen, der dreifache Betrag, um das Dreifache, mehrfach, ein Vielfaches* |
| Gattungszahlwörter (*-erlei*) | Artikelwort/Pronomen | substantival, endingless (↑357) | *mit dreierlei Saucen, keinerlei Bedenken* |
| *etwas, nichts, genug* | Artikelwort/Pronomen | substantival (↑357) | *etwas Salz, nichts Neuwertiges* |
| *einige, jeder, alle* | Artikelwort/Pronomen | adjectival (↑355–356) | *einige Personen, alle Tiere* |
| *viel, wenig* (*mehr, meiste; weniger, wenigste*) | Adjektiv – Artikelwort/Pronomen | special (↑434–438) | *viele Menschen, wenig Geld, mehr Geld* |
| *andere, zahlreiche, unzählige, weitere, übrige* | Adjektiv | ordinary adjective; *andere* after *jemand, niemand*: ↑1587 | *das weitere Vorgehen; jemand anderes/anders/anderen* |
| *Anzahl, Haufen, Menge, Mehrzahl …* | Substantiv | noun | *eine Anzahl Studenten* |
| indefinite ordinals *letzte, nächste* | Adjektiv | ordinary adjective | *der nächste Teilnehmer; Der Nächste, bitte!* |

**Test**: only Zahladjektive can follow the definite article: *die anderen Vorschläge* (*andere* = Adjektiv) vs. *\*die manchen Vorschläge* (*manche* = Artikelwort). Borderline cases: *beide* ↑413, *solch* ↑432, *viel/wenig* ↑434, *ein/einer* ↑446–455 (↑509).

#### Cardinal numbers (↑510–513)

**Formation** (↑510): *null, eins, zwei* (spoken also *zwo*), *drei … zehn, elf, zwölf, dreizehn … neunzehn*: *sechzehn* (*\*sechszehn*), *siebzehn* (old *siebenzehn*); *zwanzig, dreißig* (*\*dreizig*), *sechzig* (*\*sechszig*), *siebzig* (old *siebenzig*); *einundzwanzig*; *(ein)hundert(und)dreiundzwanzig; (ein)tausend…*. From 1 000 000 upwards these are feminine nouns: *eine Million, drei Millionen, eine Milliarde, Billion, Billiarde, Trillion*. Numbers as objects are feminine nouns: *eine Acht, die Dreizehn*. Colloquial *zig*.

**Inflection** (↑511):
- *eins/ein*: see Artikelwörter (↑447–455).
- The other cardinals have only **rudimentary inflection**:
  - ***zwei, drei*: Genitiv *zweier, dreier***, corresponding to a strong adjectival form, used when no inflected Artikelwort precedes: *nach Aussage zweier Zeugen, mit der Kraft dreier Pferde*. After an inflected Artikelwort they are uninflected, i.e. "weak": *nach Aussage der zwei Zeugen, mit der Kraft unserer drei Pferde*. Adjectives after *zweier/dreier* are parallel strong: *zweier hoher Häuser, dreier schwerer Unfälle* (↑1526).
  - ***zwei* to *zwölf* (except *sieben*): optional Dativ *-en***, **only when no other word in the same case follows** (i.e. used without a noun). It also appears after inflected Artikelwörter, so it counts as both strong and weak: *mit zweien, mit den zweien, einer von den dreien* / also *mit zwei, mit den anderen zwei, einer von den drei*. Fixed: *auf allen vieren*.
  - **Nominativ/Akkusativ *-e*** in substantival use: older literary language and still colloquial: *Zweie kehrten zurück, alle neune, es schlägt zwölfe, alle viere von sich strecken*. With clock times these *-e* forms are old or colloquial and **never take *Uhr***: *bis früh um fünfe* (colloquial), *vor zwölfe* (old), but *um fünf (Uhr)* (↑511, ↑513).
  - Otherwise cardinals are uninflected: *zwei Schachteln, die ersten zehn* (↑509).
- An endingless cardinal makes the following word the Hauptmerkmalträger: *drei Bücher*, and adjectives after it are strong: *zwei invalide Männer, zwei helle (Biere)* (↑1524, ↑475, ↑472).
- Compounds with *ein* (*hundertundeins*): ↑455.

***hundert, tausend*** (↑512):
- An exact number is normally an adjective: *hundert Zigaretten, tausend Grüße*.
- As a unit of packaging and similar, a neuter noun: *ein halbes Hundert, das zweite Tausend*.
- For an inexact number they fluctuate between adjective and noun, and capitalization is free.
  - After endingless *hundert/tausend* the noun follows directly: *etwa hundert Zuschauer, viele hundert Zuschauer*.
  - After inflected forms a partitive attribute follows, either as apposition (*hunderte Zuschauer, viele Hunderte Zuschauer*), as genitive (*Tausende neugieriger Gäste, Tausende Neugieriger, viele Hunderte neuer Anbieter*), or with *von* (*hunderte von Zuschauern, Tausende von neugierigen Fischen*).
- **Nom/Akk Plural after inflected Artikelwörter**: either noun *-e* or weak adjectival *-en*: *die Tausende von … Beschäftigten / die Tausenden, die …; diese Hunderte von Patientinnen*.
- **Genitiv Plural**: strong adjectival *-er* when no Artikelwort precedes: *tausender von Asteroiden, Tausender Personen, vieler Tausender von Frauen, Zehntausender*. After inflected Artikelwörter, noun *-e* (*dieser tausende von Schlüsseln*) or weak *-en* (*dieser Tausenden von Behinderten*).
- Without a noun: *einige Hundert, viele Tausend / viele Tausende, in die Tausende, zu Hunderten*.

**Other uses** (↑513): *je fünf*; years *neunzehnhundertsechzig*; *in 2005* is an anglicism not accepted everywhere; postposed cardinals mean ordinals: *Band 3, auf Platz eins*.

#### Fractions, *halb*, *anderthalb* (↑514)

- Formed with *-tel / -stel* (distribution as for ordinals). **Before units of measure they are uninflectable adjectives**: *ein zehntel Millimeter, ein viertel Kilogramm, in fünf hundertstel Sekunden, eine viertel Stunde, nach drei viertel Stunden*. Compounds are also possible: *ein Zehntelmillimeter, eine Viertelstunde, eine Dreiviertelstunde*. Clock times: *gegen drei viertel acht* (but *um (ein) Viertel vor acht*).
- Otherwise they are neuter nouns (Swiss also masculine): *das erste Drittel, drei Viertel, ein Hundertstel, sechs Siebtel (Siebentel)*.
- ***halb*** inflects like an ordinary adjective (*den halben Weg, ein halbes Dutzend*), occasionally endingless (*ein halb Dutzend*, ↑464; *halb Paris*). After *ein* it is inflected or not, by analogy with *ein*: *zwei und eine halbe Stunde, vor zwei und einer halben Stunde, eine und eine halbe Million; drei(und)einhalb Seiten, vor zwei(und)einhalb Stunden, ein(und)einhalb Millionen*.
- ***anderthalb*** is rarely inflected: *anderthalb Stunden*; rare *verlangte er anderthalbe*.
- Mathematics: *Zweitel/zweitel* (↑514).

#### Ordinal numbers (↑515)

- Ordinals are **ordinary adjectives** (strong/weak as usual). The *-ens* derivatives (*zweitens*) are Adverbien.
- **Formation**: 1–19 take *-t*: *zweite, vierte, neunzehnte*. Irregular: *erste, dritte, siebte/siebente, achte*. Fluctuating: *hundertunderste / hundert(und)einte* (regionally *hundert(und)einste*). From 20 upwards: *-st*: *zwanzigste, dreißigste, hundertste, tausendste, millionste*.
- Used almost only attributively or substantivized: *die vierte Teilnehmerin; Sie wurde Vierte. Sie war die Vierte. als Vierte*.
- *zu* + ordinal means a cardinal: *zu viert* (also *zu vieren*).
- *jeder* + ordinal: *jeder zehnte Bürger, jedes zweite Kind, jede Fünfte* (weak after *jeder*). Dates: *der Zwanzigste, am Achten, am ersten April* (↑515).

### Notes for the analyzer

**(a) Information needed to determine an adjective's form**

1. **Use type**: pre-posed attributive; elliptical or split-off attributive; postposed (loose, elliptical: inflected; tight/appositive: uninflected); substantivized; predicative; adverbial (including modifier of another adjective); fixed uninflected construction. Only attributive (including elliptical) and substantivized adjectives inflect (↑460–479).
2. **Lexical properties**: invariable (colour words in a full vowel, *prima, sexy, trendy*, *-er* place-name derivatives, fractions before units, only-predicative words); stem type (*-el*, native *-er*, *-er* after a diphthong, Latin/Romance *-er*, *-en*, *hoch*, optional *-e*); degree (positive, comparative, superlative) with its Umlaut class, *-st/-est* class and irregular stems (↑466–467, ↑493–501).
3. **Kasus, Numerus, Genus** of the phrase: from the head noun; for substantivized adjectives from meaning (person Mask/Fem, abstract Neutr, lexical fields); Plural has no Genus. Kasus may be assigned by agreement (*als/wie*, apposition, partitive apposition), which matters for Dativ *-em* (↑488, ↑1516, ↑1527).
4. **The nearest preceding determiner-like word and whether it has an ending in this cell**:
   - *der/dieser/jener/jeder/welcher/alle* etc. with an ending → weak.
   - *ein/kein*/possessive in Nom Sg Mask or Nom/Akk Sg Neutr → strong.
   - endingless *welch, manch, solch, viel, wenig*; *etwas, nichts, genug, -erlei*; cardinals; *dessen/deren/wessen*; preposed genitive (*Annas*); no determiner at all → strong.
   - If several Artikelwörter are combined, the last one decides (↑1518–1524).
5. **The lexeme of a preceding quantifier or determiner-like adjective** (*manche, einige, viele, sämtliche, solche, irgendwelche, folgende, besagte, beide, andere*…): needed to look up the Schwankung table (↑1526).
6. **Whether the phrase is an apposition to a Personalpronomen** (*ich, du, wir, ihr, Sie*…) and its case (↑1529).
7. **Whether it is the second or later of several strong adjectives**, or a substantivization after an attributive adjective (Dativ *-em/-en*, Nom/Akk Neutr *-es/-e*) (↑1527–1528).

**(b) Syncretisms and ambiguities**

- Strong and weak forms are **identical** in Akk Sg Mask (*-en*), Gen Sg Mask/Neutr (*-en*), Nom/Akk Sg Fem (*-e*) and Dat Pl (*-en*). In these cells "strong vs weak" cannot be shown by form (↑1526).
- Strong *-er* = Nom Sg Mask, Dat Sg Fem, Gen Sg Fem or Gen Pl. Strong *-e* = Nom/Akk Sg Fem or Nom/Akk Pl. Strong *-en* = Akk Sg Mask, Gen Sg Mask/Neutr or Dat Pl. Strong *-es* = Nom/Akk Sg Neutr. *-em* is unambiguous (Dat Sg Mask/Neutr).
- Weak *-e* = Nom Sg (all genders) or Akk Sg Fem/Neutr. Weak *-en* = everything else.
- After *ein/kein/mein*, *kein kaltes Wasser* is Nom or Akk; *keine kalte Milch* is Nom or Akk.
- Nominativ and Akkusativ differ only in Maskulinum Singular (↑490).
- *Angestellte* without an article can be Nom/Akk Sg Fem or Nom/Akk Pl; with an article (*die Angestellte*) it is Nom/Akk Sg Fem; *die Angestellten* is Nom/Akk Pl.
- **Comparative *-er* vs strong *-er***: *dunkler, teurer, älter* (comparative) vs. *ein dunkler Wald, ein teurer Wagen* (positive + strong Nom Sg Mask). *dunkler* can be either; Umlaut adjectives disambiguate (*alter* vs *älter*).
- Shortened endings *andern, finstern, anderm* are Dat/Akk forms of *-en/-em*, not a different case (↑494).
- *-er* place-name derivatives (*Berliner*) look like strong Nom Sg Mask but are invariable (↑467).
- Elliptical vs substantivized use (*zwei helle / zwei Helle*) and adverbial vs attributive modifiers (*ganz dicken* vs *ganzen dicken*) yield different correct forms depending on the reading (↑472, ↑478).

**(c) Cells where several forms are correct (accept all)**

- **Strong/weak after quantifiers and determiner-like adjectives** (table in ↑1526): *manche* (Pl), *sämtliche* (Sg; Gen Pl), *folgende, besagte, obige* etc., *solche, irgendwelche, viele* (Neutrum), *ein jeder*, Dat Sg *-em/-en* after *andere, einige, wenige, viele, sämtliche, solche, folgende*.
- **Dativ Sg *-em/-en***: second and later strong adjectives (*langem schwerem/schweren*), with parallel *-em* preferred; substantivization after an adjective (*weltfremdem Gelehrten/Gelehrtem*, *-en* predominant); apposition to a personal pronoun (*mir armem/armen Kerl*; Fem *mir kluger/klugen Frau*); titles before names; *ab nächstem/nächsten Dienstag*; *dem allem/allen* (↑1527).
- **Nom/Akk Neutr *-es/-e*** of a substantivization after a strong adjective or indefinite (*ein anmutiges Äußeres/Äußere, einiges Interessantes/Interessante*, strong predominant) (↑1528).
- **Nom Pl after *wir/ihr***: weak (more frequent) or strong (↑1529). *wir beide/beiden*.
- **Dat Sg Fem of a substantivization after an adjective**: *deutscher Reisenden/Reisender* (↑1527).
- **e-deletion variants**: *finsteren/finstern, anderen/andern, anderem/anderm*; *teures/teueres, sauren/saueren, teurer/teuerer* (*-eu(e)r-* short form predominant); *makabrer/makaberer, integre/integere* (↑494).
- **Optional stem *-e*** in uninflected form: *müde/müd, böse/bös, trübe/trüb, lose/los* (↑487).
- **Umlaut fluctuation**: *bang, blass, glatt, karg, nass, schmal, fromm, rot, krumm, gesund* (↑498).
- **Superlative *-est/-st***: *neueste/neuste, genaueste/genauste, freieste/freiste, roheste/rohste, zäheste/zähste*; *stumpfste/stumpfeste, mürbste/mürbeste, plumpste/plumpeste, welksten/welkesten, schlankste/schlankeste* (↑500).
- **Colour words**: uninflected *ein lila / rosa / orange / beige Kleid* (standard); inflected *beiges, pinkes, ockere, oranges, orangenes* (attested and increasingly common); *lilane, rosane* (colloquial) (↑466).
- **Substantivized Feminina**: *einer Geraden/Gerade, zwei Gerade/Geraden* (Parallele, Variable, Illustrierte) (↑475). Language names in the Genitiv: *des Beamtendeutschen / Beamtendeutsch / Beamtendeutschs* (↑473).
- **Numerals**: *mit zweien / mit zwei*; *zu viert / zu vieren*; *die Tausende / Tausenden*; *dieser tausende / Tausenden*; *hundert / Hundert* (inexact) (↑511–512, ↑515). *ein halbes / halb Dutzend* (↑464, ↑514).
- *wenig – weniger/minder – wenigste/mindeste*. *siebte/siebente*. *hundertunderste / hundert(und)einte* (↑501, ↑515).

**(d) Good distractors (wrong or non-standard forms grounded in the Duden)**

- **The opposite declension type** in cells where strong and weak differ (rank table: *-em/-en, -es/-e, -er/-e, -er/-en, -e/-en*), unless the Schwankung tables allow both: *\*der kalter Rauch, \*ein kalte Rauch, \*mit diesem kaltem Wasser, \*diese kalte Sachen* (Nom Pl after *diese*), *\*kalte Rauch*.
- **Genitiv Sg Mask/Neutr strong *-es***: *\*kaltes Rauchs, \*kaltes Wassers*: present-day German always has *-en* (↑489).
- **Dativ *-en* where only *-em* is standard**: *\*bei starken Wind, \*nach langen Warten* (single adjective); *\*als guten Hirten, \*als Zweiten*; *\*mit einem Glas kalten Wasser*; *\*mit jemand Unbekannten*; *\*in diesem meinen Körper* (↑1527).
- **Feminine/Gen Pl weak instead of strong**: *?mit harter, schlecht bezahlten Arbeit, ?weiterer hervorragenden Leistungen*; *als \*öffentlichen Person* (only *-er* correct) (↑1527).
- **Strong adjectival form for language names**: *\*unser vertrautes Deutsches* (→ *Deutsch*) (↑473).
- **Inflecting the internal adjective of a compound**: *Dummerjungenstreich, der Roten-Kreuz-Schwester* ("anfechtbar") (↑471).
- **Inflected or uninflected forms in the wrong use type**: uninflected adjectives in ellipsis or substantivization (*\*nicht eine rosa, \*nichts Lila*) (↑460); inflected predicative or adverbial forms; inflected only-predicative words (*\*ein pleiter Laden*, inferred from ↑484).
- **Stem-change errors**: *\*hoches, \*hocher, \*höhste* (correct: *hohes, höher, höchste*) (↑495). *dunkele, dunkeler* are not the norm (*dunkle, dunkler*, ↑494). Poetic-only *heitrer, muntre, goldnes* (↑494). *-ererer* (*?saubererer*) (↑494).
- **Comparison errors**: *\*größeste* (↑501); *\*am schnellst* / predicative *\*höchst* (→ *am höchsten*) (↑500); *\*einzigste, \*maximalster, \*minimalstem, \*optimaler, \*idealer* (↑508); *\*schnellstmöglichste, \*größtmöglichster, \*besteingerichtetste, \*schwerstverständlichste* (↑502, ↑507); *\*die jüngste der beiden* (↑505); *\*bellendere, \*gelesenste* (↑458, ↑508); wrong Umlaut on *au*-stems or polysyllables (*\*bläuer, \*dünkler* *(constructed from the ↑498 rule)*); missing Umlaut where it is obligatory (*\*alter, \*kalter* as Komparativ).
- **Superlative suffix**: *-st* where *-est* is required (*\*buntste, \*süßste, \*frischste*, correct: *bunteste, süßeste, frischeste*), and *-est* where only *-st* is correct (*\*passendeste, \*fantastischeste*, correct: *passendste, fantastischste*). These distractors are constructed from the ↑500 rule; the Duden does not star them.
- **Numerals**: *\*sechszehn, \*sechszig, \*dreizig* (↑510); colloquial or archaic *zweie, fünfe* in standard texts (↑511); *\*zweier Gerader* (↑475).
- **Personal pronoun appositions**: weak forms outside the Dativ Singular and the Nominativ Plural after *wir/ihr* (e.g. *ich arme Kerl*, *für uns Arbeitslosen*) are not among the forms the Duden gives; it gives only strong forms there (↑1529).

**Cross-references to other sections**: ↑355–357 (strong endings of *dieser*, substantival Artikelwörter), ↑410 (*all*), ↑413 (*beide*), ↑432 (*solch*), ↑434–438 (*viel/wenig*), ↑446–455 (*ein/eins*), *ein bisschen, ein paar, lauter* (Artikelwort section, e.g. ↑414); ↑1530–1533 (noun case endings in the phrase), ↑1534 (weak *jeden Alters*), ↑1542–1585 (case agreement in predicatives, *als*, appositions), ↑1573 (titles), ↑1586–1587 (*jemand/niemand/wer* + adjective, *jemand anderes/anders/anderen*).

## Putting it together: declining a noun phrase

This closing section pulls the five word-class sections into one procedure. It adds no new Duden content. Everything here points back to rules stated, with their Randnummern, in the sections above. Points marked *(design suggestion)* are proposals for the analyzer, not statements from the Duden.

### The three ending sets side by side

Artikelwörter and adjectives draw on one shared stock of five endings: *-e, -er, -en, -em, -es* (↑355). Each cell below lists **Artikelwort (*dieser* pattern) / strong adjective / weak adjective**:

| | Maskulinum | Femininum | Neutrum | Plural |
|---|---|---|---|---|
| Nominativ | -er / -er / -e | -e / -e / -e | -es / -es / -e | -e / -e / -en |
| Akkusativ | -en / -en / -en | -e / -e / -e | -es / -es / -e | -e / -e / -en |
| Dativ | -em / -em / -en | -er / -er / -en | -em / -em / -en | -en / -en / -en |
| Genitiv | -es / **-en** / -en | -er / -er / -en | -es / **-en** / -en | -er / -er / -en |

- The strong adjective endings are the *dieser* endings, except in the Genitiv Singular Maskulinum/Neutrum, where the strong adjective has *-en* (↑489, ↑356).
- The ***ein/kein/mein*** type uses the *dieser* endings but has **no ending** in three cells: Nominativ Singular Maskulinum and Nominativ/Akkusativ Singular Neutrum. In those cells, and only there, the following adjective is strong (↑355, ↑491, ↑1521).
- The noun adds its own case ending only in the classes that have one: Genitiv *-(e)s* in class II and *-s* in class III, Akkusativ/Dativ/Genitiv *-(e)n* in class IV (weak masculines), and Dativ Plural *-n* in class V (↑298). See [Substantiv II](#substantiv-ii-kasusflexion).

### Procedure: from a noun phrase to its forms

For each noun phrase in a sentence:

1. **Fix the features of the phrase.**
   - **Genus** of the head noun: lexical. For unknown words, fall back on the compound-head, suffix and semantic rules (↑234–257, Substantiv I). In the Plural, Genus has no effect on any form (↑233).
   - **Numerus**: check countability and the mass, sort and portion readings, and the measure-noun constructions that keep the Singular (↑258–277, Substantiv I).
   - **Kasus**: assigned by the sentence (verb valency, preposition, apposition, *als*-phrase). This lies outside this document (see [Foundations](#foundations)), except for case agreement in appositions and *als*/*wie* phrases, which affects Dativ *-em* (↑1527).
2. **Form the noun.**
   - Plural form: lexicon or the plural decision procedure (↑278–296, Substantiv I).
   - Case class I–V by rules K1–K5, with the lexical lists of weak and mixed nouns (↑298–299, ↑328–340).
   - Genitiv *-es* vs *-s*; optional Dativ *-e*; Dativ Plural *-n*.
   - Missing case endings when no inflected Artikelwort or adjective precedes the noun (↑307–316, ↑335, ↑1530–1533).
   - The Genitivregel (↑1534).
3. **Form the Artikelwort**, if there is one (Artikelwörter und Pronomen I and II).
   - Pattern: *dieser*; *dieser* with an *-en* Genitiv (only before nouns with Genitiv *-s*); the *ein/kein/mein* type; the substantival pattern (*etwas, nichts*); or *der/die/das* with its long forms (↑355–357, ↑374).
   - Does an inflected word in the same case follow? If not, the *ein* type takes full endings (*meins, keiner*) and *der/die/das* takes its long forms (*denen, dessen*) (↑355, ↑374).
   - After a preposition, decide whether the article fuses (*zum, im, ans*): fusion can be obligatory, blocked or optional (↑924–929).
4. **Form the adjectives** (see the Adjektiv section).
   - Is the adjective inflected at all? That depends on its use (attributive, elliptic, nominalized vs predicative or adverbial) and on the lexeme (*lila*, *Berliner*, fractions before units) (↑460–487).
   - Strong or weak: the leftmost word with an ending is the Hauptmerkmalträger. All adjectives inflect in parallel. An adjective is weak exactly when an Artikelwort with an ending precedes it (↑1518–1524).
   - Variation by introducing word (*manche, einige, viele, sämtliche, folgende, solche …*), Dativ *-em/-en*, nominalizations, and appositions to personal pronouns (↑1526–1529).
   - Stem changes (*dunkle, teure, hohe*) and comparison (Umlaut, *-st/-est*, suppletion) (↑493–508).
5. **Pronouns** standing for a whole noun phrase take Person, Numerus and Genus from their antecedent, or from semantic rules when there is none. They take Kasus from their own function. In the 3rd person, choose between reflexive and personal pronoun by the binding rules (↑351, ↑365–367, ↑1588–1600).

### Explaining a form: two worked examples

*Ich gebe dem kleinen Kind ein rotes Buch.*

| Word | Features and their source | Why this form |
|---|---|---|
| *dem* | Dativ (with three nominal Satzglieder, the third role takes the Dativ, ↑199); Singular; Neutrum (*das Kind*) | definite article *d-* + Dativ Singular Neutrum ending *-em* (↑384) |
| *kleinen* | same features (agreement within the phrase, ↑1518) | *dem* carries an ending → Hauptmerkmalträger → adjective weak; weak Dativ = *-en* (↑490, ↑1518) |
| *Kind* | Neutrum Singular → class II (K2) | class II has no Dativ ending; *dem Kinde* with the optional Dativ *-e* is possible but rare today (↑317–319) |
| *ein* | Akkusativ (least active role, ↑199); Singular; Neutrum (*das Buch*) | *ein* type, Akkusativ Singular Neutrum is one of the three cells without an ending (↑355, ↑448) |
| *rotes* | same features | *ein* has no ending → the adjective is the Hauptmerkmalträger → strong; strong Akkusativ Neutrum = *-es* (↑489, ↑1521) |
| *Buch* | Neutrum Singular → class II | no Akkusativ ending in class II (↑298) |

Candidate forms for an exercise, for the blank in *dem klein___ Kind*:

- **Correct:** *kleinen*.
- **Distractors:**
  - *kleinem*: the strong form, the opposite pattern in a cell where strong and weak differ (rank 1, ↑1526);
  - *kleine*: weak Nominativ, i.e. another cell;
  - *kleines*: strong Nominativ/Akkusativ Neutrum, i.e. another cell and the other pattern.

For the blank in *ein rot___ Buch*:

- **Correct:** *rotes*.
- **Distractors:**
  - *rote*: the weak form, as if *ein* had an ending;
  - *roten*: weak oblique case;
  - *roter*: strong Nominativ Maskulinum, i.e. the wrong gender.

### Candidate generation: principles drawn from the sections

- **The correct set may contain several forms.** Every section's "Notes for the analyzer" (c) lists cells where the Duden accepts more than one form, for example:
  - *unsere/unsre*;
  - *meines/meins* in elliptic use;
  - *des Tags/Tages*;
  - *manche kluge/klugen Leute*;
  - *mir armem/armen Kerl*;
  - *Indexe/Indizes*.

  All of them must be accepted, and none may be offered as a distractor.
- **Distractors come from three sources**, in order of usefulness:
  1. *The same lexeme in another cell of its own paradigm*: another case or gender (*den/dem/des*, *der/die/das*). These test the features.
  2. *The same cell in the competing pattern*: strong vs weak (only where they differ, see the rank table at ↑1526), ending vs no ending for the *ein* type, short vs long form (*den/denen*), weak vs strong noun class (*den Prinz/Prinzen*), wrong plural type (*Handen/Hände*). These test the rule.
  3. *The errors the Duden names*: listed in each section's (d) lists (*\*größeste, \*des Autoren, \*mit jemand Unbekannten, \*Kontis*).
- **Forms the Duden marks as colloquial, regional, dated or "not yet generally accepted"** are neither clearly right nor clearly wrong. Examples: *wegen mir*, *diesen Monats*, *lilane*, *die Onkels*, the *-e* forms *zweie, fünfe*. *(Design suggestion)*: keep three verdicts, *standard* (accept), *marked* (accept with a note, or filter by a setting) and *wrong* (may be a distractor), and never use a *marked* form as a distractor.
- **Syncretism limits the "why".** Many forms fit several cells, e.g. *der* = Nominativ Maskulinum, Dativ/Genitiv Femininum or Genitiv Plural; *-en* = almost any weak cell. The explanation must therefore come from the analysis of the sentence (case assignment, the noun's gender) and not from the form alone. Each section's (b) list names the ambiguous forms.

### Terminology alignment across sections

| Term | Meaning in this document | Beware |
|---|---|---|
| **stark / schwach** (adjective) | the two ending sets, chosen by the Hauptmerkmalträger rule (↑488, ↑1518) | — |
| **"gemischte Deklination"** (adjective) | not used: the Duden calls it "eine unnötige Verkomplizierung". Forms after *ein/kein/mein* follow from the strong/weak rule (↑491, ↑1521). | Many textbooks treat it as a third adjective declension. |
| **stark / schwach / gemischt** (noun class) | Duden ↑343: strong Singular + strong plural / weak + weak / **strong Singular + n-plural** (*der Staat, die Staaten*) | Different from the "mixtures" *der Name, des Namens*; *das Herz, des Herzens* (↑337–340). Keep the two concepts apart in code. |
| **Flexionsklassen I–V** | noun case patterns: I endungslos (Feminina Sg), II stark, III article-less proper names, IV schwach, V Plural (↑298) | Not the same as the plural types (G1–G3, Z1–Z4, S1–S5, U1–U4, ↑279–282) in Substantiv I. |
| **Artikelwort / Pronomen** | the same lexical class, used with a noun / instead of a noun phrase (↑347) | The *ein* type and *der/die/das* change form between the two uses (↑355, ↑374). |
| **Hauptmerkmalträger** | the word in the noun phrase that carries the strong ending (↑1518) | — |

### Outside this document's scope

- **Case assignment** (why a noun phrase is Dativ): Satzbaupläne (↑1444ff.), prepositions (↑895ff.), case agreement (↑1540–1587). Parts of the last are used above where they affect the form (*als*-phrases, appositions, *jemand* + adjective).
- **Verb conjugation**, and participle formation except where participles are inflected as adjectives.
- **Source caveat.** The sections were written from a text extraction of the PDF. Their paradigm tables were checked against page images. Tables the agents derived from a Duden rule rather than copied (e.g. the full paradigms of *derjenige*, *derselbe*, *unser/euer*, the weak *der eine*) are labelled as derived where they appear.

