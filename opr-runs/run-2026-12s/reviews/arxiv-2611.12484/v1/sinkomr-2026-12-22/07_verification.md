# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Qiu and Kim 2015, Ref. [28] | full_text (text only, figures not read) | could not open the supporting value | — | stays unverified; no Critical or Major finding rests on it |

Valid: C-001 to C-009 and C-011 (10 sources). C-003, C-004, C-005 and C-009 had their quoted passages found again in the source text; C-006, C-007, C-008 and C-011 were matched against abstracts re-fetched from OpenAlex; C-001 and C-002 against the stored source text. The record script matched nine of ten records at first run; the C-003 year difference is preprint (2020) against journal volume (2021), and the DOI and volume were added. C-011 (Ref. [18]) was used in A-06 without an entry and was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-2 | 2e3 to 6e4 times measured J | 1.9e3 to 5.8e4 | 5.4e5·280²·exp(−Φ/kT) over J at 2 V | yes |
| B-04, I-2 | gap shrinks 8.5 times | 8.5 | 5.1/0.6 | yes |
| B-06, I-2 | J(−)/J(+): A 0.04 vs 0.8; B 6.6 vs 0.7 | 0.036, 0.78; 6.56, 0.67 | exp(−ΔΦ/kT); 3.9e3/5.0e3; 5.2e4/7.8e4 | yes |
| B-06 | B and C J differ 3 times at −2 V | 3.3 | 1.7e5/5.2e4 | yes |
| B-02, B-03 | I/W differs about 40 times | 44 (−2 V), 36 (+2 V) | J·L·W/W, C over A | yes |
| B-05 | 35 meV activation at 2 V | 35.4 | slope from 270 K and 100 K points | yes |
| A-01 | separation 22.2 cm⁻¹ | 22.17 | 406 − 383.83 | yes |
| B-08 | factor over two | 3.3 | 208.5/63 | yes |
| C-13 | drift about a third | 33% | (27−18)/27 | yes |

Figures 1, 2a,b, 3a,b (upper part) and 4 were re-read at 300 dpi or more. The micrograph confirms that L runs along the current and W along the channel edge, as B-02 assumes.

## 3. Quotations

All 43 claim texts were matched against the paper text: 40 exact, C-03 and C-04 as words only, C-10 not found by the script. These three were checked by eye against the layout text and are verbatim apart from arrow and symbol rendering. Other short quotations in the blocks behind Major findings were checked by eye; none was mislocated.

## 4. Consistency

No difference in verdict, severity or confidence between blocks and synthesis table before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The sentence says only "possible" barriers; non-scaling survives any area choice | partly | severity lowered Major to Minor | p. 2, "indicating the possible presence of different Schottky barriers"; Fig. 2a normalised by W still differs about 40 times, so the sentence stands with a caveat on J |
| B-03 | Equal channel length, very different currents: not channel-limited | no | answered with evidence | — |
| B-04 | Empirical prefactors in 2D contacts depart from theory | partly | answered with evidence | — |
| B-06 | Apparent barriers from Arrhenius fits are common; polarity prefactors may differ | yes, B-06 and I-2 | none | — |
| B-07 | "Tends to" is hedged | yes; Conclusions build on the trend | none | — |
| C-03 | Retention limitation is stated on p. 3 | no | answered: abstract and Conclusions ignore it | — |
| C-04 | "Volatile" is defined by the sweep order | no | answered with evidence | — |
| C-17 | p. 3 claims only "some level of non-volatility" | yes, C-17 and I-4 | none | — |
| D-01 | The category is conditional on Ref. [29] | yes, D-01 | none | — |
| D-02 | "Relevant" is a weak claim, and hysteresis implies traps | yes, strongest reading of D-02 | none | — |
| D-03 | It is offered as a possibility ("could be attributed") | no | severity lowered Major to Minor | p. 5, "could be attributed", "likely", "A deeper and detailed study … is needed"; causal use stays under D-04 |
| D-04 | Pairs of barriers differ: asymmetry of barriers ranks with loop asymmetry; wording is hedged | no | answered with evidence; Critical kept | — |
| D-05 | Varying electrode width is contact engineering | yes, D-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated above what a hedged sentence warrants | Severity Minor; moved from I-3 to section 4; I-3 rewritten | group_B.md, 06_synthesis.md, claims.json | B-02, B-07 | no (severity) |
| 2 | D-03 rated above what a stated possibility warrants | Severity Minor; moved from I-5 to section 4 | group_D.md, 06_synthesis.md, claims.json | D-03 | no (severity) |
| 3 | D-04 and I-1 omitted that B and C differ at positive bias | Reply stated and answered; summary reworded | group_D.md, 06_synthesis.md | D-04 | no |
| 4 | Replies from the paper missing | Added | group_B.md, group_C.md, 06_synthesis.md | B-03, B-04, C-03, C-04 | no |
| 5 | Ref. [18] had no citations entry; C-003 lacked DOI and volume | Added | citations.json, 06_synthesis.md, group_A.md | A-06 | no |
| 6 | Stray text in A-03, empty strongest reading in B-08, broken table row in ref_16 | Fixed | group_A.md, group_B.md, ref_16.md | A-03, B-08 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Ref. [28]): the statement in A-05 and section 6 that its 150 meV value was not located.
