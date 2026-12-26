# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (publisher hosts blocked; abstracts and records through open indexes)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Assavachin 2025 | abstract | error | unsupported | "field-switchable" replaced by field-induced, orientation-dependent (A-06, E-01, I-1) |
| C-006 | Idriss 2021 | metadata | could not open | - | kept as unverified pointer; no verdict rests on it |
| C-011 | Chen 2019, Rare Metals | abstract | error | other | authors and year added |
| C-014 | Wilkinson 2016 | abstract | error | unsupported | no longer cited for sample numbers (05, Topic 7) |
| C-019 to C-022 | refs [29], [30], [31], [4] | metadata | could not open | - | unverified; no verdict rests on them |

Valid: C-001, C-004, C-005, C-007, C-008, C-009, C-010, C-012, C-013, C-015, C-016, C-017, C-018 (13 sources). C-003 is unused. Record lookup: 19 identifiers matched, C-011 mismatched (fixed above), C-009 has no identifier. C-009 was re-read from the installed package.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07, I-1 | d(110) 2.761 Å | 2.7613 Å | 3.905/√2 | yes |
| A-07 | TiO2 3.249 Å | 3.248 Å | 4.594/√2 (a of rutile is reviewer knowledge) | yes |
| C-06, I-4 | 1.86 and 1.75 mA cm-2 | 1.859 and 1.749 | ASTM G173-03 global photon flux to 413.3 and 410.5 nm, times q | yes |
| C-06, C-09, I-2 | J at 1.23 V (table) | read again from Fig. 3b-d at 400 dpi | visual check against axis ticks | yes |
| I-2 | polarity differences 0.39, 0.28, 0.18 | same | 1.25-0.86; 1.89-1.61; 1.34-1.16 | yes |
| C-10 | +p factors 2.0, 2.6, 1.6 | 2.02, 2.55, 1.60 | 1.25/0.62; 1.89/0.74; 1.34/0.84 | yes |
| A-06, I-1 | core-shell N_d "hundreds of times" TiO2 | 439 (15 min) | 1.095e19/2.496e16 | yes |
| C-02 | ratio 8.3; 1.32 | 8.28; 1.32 | 9.068/1.095; 1.449/1.095 | yes |
| D-01, I-3 | 0.130, 0.156, 26 mV | same | histogram peaks, Fig. 4 | yes |
| E-03 | 0.78; 49.0 % | 0.781; 48.99 | 1.43/1.83; 87.7/1.79 | yes |

## 3. Quotations

All 37 claim texts were matched mechanically against the paper text: 37 exact. One was verbatim but not what it was judged as: A-03 quoted the p. 5 sentence stating a need for subnanometre control, not a result of this work. It now quotes the paper's own "thickness-precise PLD shell" sentence (p. 6). Short quotations inside the findings were not all re-matched.

## 4. Consistency

claims.json is built from the registry and blocks. Verdicts, severities and confidences in the synthesis table agree with it after the changes below (checked by the validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 (I-1) | O 1s is lattice-dominated; films grown in 1.6 Pa O2 | yes (A-05, donor densities) | none | — |
| A-08 (I-1) | a single (110) spacing does not exclude a different second lattice parameter | no, the verdict was Contradicted | verdict lowered to Unsupported; severity stays Critical | p. 7, Fig. 1g: the spacing cannot test tetragonality, so the claim is unshown, not disproved |
| E-01 (I-1) | poling reversibility argues against static dipoles (p. 12) | yes (C-11, C-002) | answered with corrected source wording | — |
| C-11 (I-2) | +p exceeds -p for all three thicknesses | yes (I-2) | none | — |
| D-03, E-02 (I-3) | core-shell has larger SPV even unpoled (p. 10) | yes (D-02); text's own 0.12/0.16 V now stated | none | — |
| C-05 to C-07 (I-4) | p. 9 says 1.9 is the +p value | yes; abstract and conclusions omit it | none | — |
| A-01, A-02 (I-5) | Fig. 1g shows an outer layer on two faces of a corner | no | answered in A-02 (second face thinner, composition not identified); Major kept | — |
| A-03 (I-5) | PLD is pulse-controlled | yes | quotation corrected | — |
| A-05 | the 532.8 eV component may be the "vacancy" one | yes (component not named) | none | — |
| A-07 | 0.276 exceeds a cubic value rounded differently | yes: 0.2761 nm | none | — |
| C-09 | at low bias 7.5 min -p is below unpoled | yes (block) | none | — |
| C-10, D-02 | premises as stated in the text | yes | none | — |
| D-04 (I-6) | SPV and J rank alike | yes (two points) | none | — |
| E-08 | closing outlook statement | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-08 Contradicted on a datum that cannot test it | Unsupported | group_A, 06 | A-08 | yes |
| 2 | B-04 Contradicted although its own block says no measurement of the shell gap is given | Unsupported | group_B, 06 | B-04 | yes |
| 3 | A-03 quoted a statement of need | requoted from p. 6 | registry, group_A, 06 | A-03 | no |
| 4 | C-002 overstated as "field-switchable" | reworded | group_A, group_E, 06 | A-06, E-01 | no |
| 5 | C-014 cited for sample numbers | removed that attribution | 05 | — | no |
| 6 | P-13 implied Haeni used PFM or P-E loops (abstract: polarization imaging) | reworded | 01 | — | no |
| 7 | "histograms reproduce the quoted photovoltages" (TiO2: 0.130 against 0.12 V) | "roughly reproduce", both values given | 05, 06 | D-01 | no |
| 8 | Section 8 said three experiments address all Critical findings | limited to I-1 and I-2 | 06 | — | no |
| 9 | Fig. 1g layer on a second face not discussed | added | group_A | A-02 | no |
| 10 | refs [4, 12, 14, 17, 26, 29-31] cited without table entries; [12, 14] described as unopened | entries C-015 to C-022 added; abstracts read and noted | group_B, citations, 06 | B-04 | no |
| 11 | C-011 lacked authors and year | added | citations, 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the remark that vacancy assignment of the 531-532 eV signal is disputed, A-05 and Methods); C-019, C-020 (that KPFM measures surface potential, D-03); C-021 (record of ref [31], E-07); C-022 (erratum on ref [4]). No verdict or severity rests on any of them.
