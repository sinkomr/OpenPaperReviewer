# Verification log

Done in a fresh context: yes
Web access: yes (some hosts unavailable; records and abstracts came from Crossref, OpenAlex and Europe PMC)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | [29] Holgado et al. (2000) | metadata | could not open | none | stays unverified; F-01 does not rest on it |
| C-014 | [20] Li et al. (2022) | metadata | could not open | none | stays unverified; only its title is used (A-03) |

Valid: C-001 to C-011 and C-013 (12 sources). The record lookup matched all 13 entries with a DOI. C-009 had no identifier: its DOI, authors and venue were added and then matched. Abstracts for C-001 to C-006, C-008, C-011 and C-013 were fetched again and contain the recorded quotations; C-007, C-009 and C-010 were checked in the copies read in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-1 | c/a - 1 = 1.05 ± 0.1% | 0.93 to 1.05% | d = λ/(2 sin θ), 44.86° and 45.35°: 1.035%. Peak separations re-read from five zero-field panels of Fig. 3 at 300 dpi: 0.44 to 0.49°, 0.93 to 1.03% | yes; the stated value is at the generous end |
| C-07 | 0.39% | 0.386% | mean largest cos² of three orthogonal axes 0.701 (random sampling); (0.701 - 0.333) × 1.05 | yes |
| C-07, C-08 | 0.67% | 0.669% | mean smallest cos² 0.064; (0.701 - 0.064) × 1.05 | yes |
| C-07 | single crystal 1.05% | 1.05% | 90° switch, c/a - 1 | yes |
| C-08 | 1.6 and 2.7 times | 1.60, 2.76 | 1.07/0.67; 1.07/0.39 | yes |
| C-07 | lattice strain about 0.1% | 0.1% | 0.05° shift in 2θ at 45.1°: cot θ × 0.025° = 0.105% (shift bounded by eye) | yes |
| E-04, I-3 | 2.2, 5.2, 0.14%, 0.80% | same | 0.245/0.109; 0.99/0.19; 0.136 × 1.05; 0.99 - 0.19 | yes |
| D-03 | 45% loss by 120 °C | 45% | 1 - 0.73/1.33 | yes |
| G-01 | 1, 16, 29, 36%; 180 grains | same | 2g/150 µm; 150/0.84 | yes |
| C-05 | ratio 0.26 | 0.26 | (0.56 - 0.30)/(1.47 - 0.46) | yes |
| C-03 | about 3700 pm/V | 3667 | 0.011 / 3.0 MV/m | yes |

Figures looked at again: Figs. 1, 2, 3, S3, S4, S5. Values read in Phase 0 agree.

## 3. Quotations

All 34 claim texts were matched by script: 32 exactly, E-03 and F-03 only when symbols are ignored; both were checked by hand and are verbatim. Other quoted strings in the scrutiny, methods and synthesis files were matched against the paper or a source. Two errors: F-04 quoted "We collected diffraction data", which the paper does not say (p. 12 reads "Diffraction data ... was collected"); G-02 was located on p. 8 and is on p. 9. Both fixed.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (Critical) | Diameter independence, symmetric and repeatable loops and centred P-E exclude artefacts; XRD samples only a surface; strain may include a field-induced phase, lattice strain or a different reference state | partly | answered with evidence: the 0.67% ceiling covers any reference state and complete switching; lattice strain about 0.1%; no longer {200} spacing; unipolar loops reach 1.44% and return; texture statement corrected | — |
| C-07 (Major) | Fig. S5(c,d) shows no diameter dependence | partly | answered as above; kept | — |
| G-03 (Critical) | p. 9 says the mechanism is only "likely operative" elsewhere | yes, in G-03 | none: the abstract and the first sentence of the conclusion say "confirm"; one compound | — |
| D-03 (Major) | The p. 9 sentence names no temperature; the value holds to about 100 °C | no | answered: temperature point reduced to a caveat; verdict now rests on C-08 (blocked-by), confidence High to Medium; severity kept | — |
| E-04 (Major) | XRD samples one surface and may understate bulk switching | yes, in I-1 and E-04 | none: the correlation is offered from that same measurement | — |
| F-01 (Major) | 6 min Ar etching removes hydroxyl, so the shoulder is from vacancies | no | answered: no control shows what remains; a missing atom gives no O 1s line | — |
| F-03 (Major) | [30] and [32] show migration and 90° clamping | yes | none: other materials and time scales; no measurement here | — |
| F-04 (Major) | p. 8 only argues the mechanism "can induce the propensity" | yes | none: the abstract says "We establish" | — |
| F-05 (Major) | p. 9 says vacancies "can contribute" | yes | none: the abstract says "deterministic role" | — |
| G-01 (Major) | Near-surface switching rises as discs thin | yes | none: constraint and a large fraction of free grains are not shown | — |
| G-02 (Major) | No dopant, no pinched or shifted loops | yes | none: "prove" and "no role" exceed this | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S2 was said to show no strong texture; it is a powder pattern (p. 11), which cannot | Texture now argued from processing and the single-crystal limit, and stated as untested | group_C, synthesis | C-07, C-08 | no |
| 2 | Synthesis said a "0.368 factor" appears in C-002; the source states a strain of 0.368% | Reworded | synthesis | C-07 | no |
| 3 | Main finding did not answer the reference-state, lattice-strain, surface-only and repeatability replies, or use the reversible unipolar values | Added | group_C, synthesis, methods | C-07, C-08 | no |
| 4 | B-05 was Contradicted although the sentence concerns loop shape, which is preserved in type (p. 5) | Partially Supported | group_B, synthesis, claims.json | B-05 | yes: Contradicted to Partially Supported |
| 5 | D-03 rested mainly on a temperature remark that the claim's own sentence does not make | Rests on C-08; temperature is secondary; confidence Medium | group_D, synthesis, claims.json | D-03 | no |
| 6 | He and Vanderbilt described without saying they leave 90° walls open | Reworded | group_F, ref_31, synthesis | F-03 | no |
| 7 | XPS finding did not answer the etching reply | Added | group_F, synthesis | F-01 | no |
| 8 | A-03 block implied that some unread references invoke dipoles | Reworded | group_A | A-03 | no |
| 9 | Remark that the printed η002 expression might be inverted; it reads as after over before, which is consistent | Removed | methods | none | no |
| 10 | Misquotation (F-04) and page of G-02 | Fixed | group_F, group_G, registry | F-04, G-02 | no |
| 11 | C-009 lacked identifier and authors; unread references were listed incompletely | Completed | citations.json, synthesis | F-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 ([29], cited by the paper for the vacancy assignment; only its title, a cerium oxide study, is reported); C-014 ([20], only that its title places it in the BiFeO3 family). No Contradicted verdict or Critical severity rests on either. The statement in C-07 that untemplated processing gives no strong texture is a judgement, not checked against a source.
