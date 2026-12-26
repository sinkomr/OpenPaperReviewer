# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, not the reasoning that produced them; same model)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Kittiwatanakul et al., arXiv:1708.03380 | full_text | error (found before Phase 7, already patched) | misattributed | title corrected; argument unaffected |
| C-005 | Wang et al., J. Appl. Phys. 79, 7837 (1996) | abstract | error | unsupported | "on MgO" removed from C-01; the abstract supports 16 K on unheated substrates |
| C-006 | Thakoor et al., J. Appl. Phys. 58, 4643 (1985) | metadata | could not open | — | stays unverified; OpenAlex lists no open copy, arXiv title search finds none, NASA report server blocked by network settings |

Valid: C-001, C-002, C-004, C-007, C-008, C-009, C-010 (7 sources). Record lookup: all 10 records match. Opened again in this phase: C-001 and C-002 (full text, Critical and Major findings), C-007, C-010 and C-003 (quoted passages in the downloaded copies), abstracts of C-004, C-005 and C-009 (OpenAlex), C-008 (text search of the preprint).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, extraction: Fig. 2a 50% points | 14.64, 14.72, 12.33, 8.42, 8.19 K | 14.77, 14.84, 12.43, 8.46, 8.22 K | path data, temperature axis from the SVG tick marks (8 K at 133.13 pt, 16 K at 277.68 pt) | no, corrected; they match Table 1 |
| C-10, I-2: 10–90% widths, 10% and conventional films | 0.15, 0.14 K | 0.16, 0.14 K (25–75%: 0.07, 0.09 K) | linear interpolation of the same data | nearly; corrected and 25–75% added |
| C-06 | 8% and 10% films not separated | Fig. 3a = Fig. 3b 8% series | 50% points of Fig. 3a against marker positions of Fig. 3b, ten fields, differences ≤ 0.01 K | new finding |
| C-07: GL fit | 47.4 T from Fig. 3a midpoints | Fig. 3a gives 45 T; the 10% series gives 47.4 T | Hc2(0)(1−t²)/(1+t²), Tc free | no, corrected |
| C-07, C-08: WHH | 34 T (30–38 T) | 35 T (31–42 T) | 0.69 × 14.76 K × 3.48 T/K; subset slopes 3.05–4.09 | no, corrected |
| C-08 | ξ = 2.65 nm; 3.1 nm | 2.65; 3.07 nm | √(Φ0/(2π·Hc2)) | yes |
| C-11 | 4.5 times | 4.54 | 0.418/0.092 | yes |
| C-02 | 2.4 K | 2.40 K | 14.84 − 12.44 | yes |
| B-01 | (110) at 38.55°; a = 3.56 Å; 7.8% | 38.55°; 3.558 Å; 7.8% | Bragg, Cu Kα1, a(Nb) = 3.30 Å | yes |
| B-05 | 0.612, 0.867 | 0.612, 0.867 | √3/√8; 2.200/2.537 | yes |
| B-08 | split 0.46° | 0.46° | 2 tan θ Δλ/λ, θ = 58.3° | yes |
| A-04 | 4% | 4.3% | 5.8/135.4 | yes |
| A-07 | 25% N2 | 25% | 3/12 | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's text: 36 exactly and 2 (A-08, D-04) apart from numbers or symbols. A-06, C-11 and E-02 were not matched because of hyphenation at line breaks; each was checked by eye in the text and is verbatim.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | Fig. 1a shows a far narrower distribution, and the source was characterized earlier | yes (A-04, ref. 13 comparison) | none | — |
| C-11 | the comparison is meant at optimum N2; non-optimized films are broader (p. 5) | partly | answered with evidence in the block | — |
| A-03 | "introduce" means to NbN growth | yes | none | — |
| A-05, D-04, E-04, F-03 | source on versus off changes phases at 8% | yes | none | — |
| A-07 | the Methods line is one base recipe; labels are consistent everywhere | no | severity lowered, Major to Minor | p. 3, pairs grown "under otherwise identical conditions", with the labels of Figs. 1b, 2 and Table 1: a per-film flow table corrects the record and every comparison stands |
| B-01, B-04 | interstitial nitrogen expands the Nb lattice | yes | none | — |
| B-03, B-07, C-02 | the matched 8% pair and the best films differ clearly | yes | none | — |
| C-06 | the other film behaves the same in field | no | severity lowered, Major to Minor | Fig. 3b and Table 1: the 8% and 10% series differ by at most 0.1 K and give 45 and 47 T, so relabelling Fig. 3a leaves high in-field performance standing |
| C-07 | the formula is stated and reproduces the value | yes | numbers corrected | — |
| C-10 | a narrower criterion gives the tabulated order | partly | answered with evidence (25–75% widths, Fig. 2a against 3a) | — |
| C-13 | S3 is best among ion films, and the paper states that S1 has a high Hc2 | no | verdict lowered, Contradicted to Partially Supported; severity unchanged | p. 5, "while S1 exhibits a relatively high upper critical field", and the S3 row of Table 1: the Tc gain at 8–10% N2 survives; a joint gain in Hc2 and width does not |
| D-03 | oxide peaks do not move, so the shift is real | yes (D-02) | none | — |
| E-01, E-02, E-03 | the ion-assisted curves lie higher | yes (metric undefined, substrate not null) | E-01 answer added | — |

B-07 is a borderline case between Unsupported and Partially Supported (the two processes do differ at 8% and 17%); it was left as judged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2a temperatures were offset by about 0.1 K, and Table 1 Tc was said to sit near onset | Table 1 Tc matches the 50% points | group_C, 00_extraction, synthesis | C-01 | no |
| 2 | Fig. 3a was not identified | it carries the Fig. 3b 8% data | group_C, 05_methods, 00_extraction, synthesis | C-06, C-10 | no; C-06 Major to Minor |
| 3 | the 47.4 T fit and WHH values were taken from the 8% data | redone on the 10% series | group_C, synthesis, 05_methods | C-07, C-08 | no |
| 4 | widths given for one criterion only | 25–75% values and the Fig. 3a comparison added | group_C, synthesis | C-10, C-11 | no |
| 5 | A-07 severity | Major to Minor; moved to Minor points | group_A, synthesis | A-07 | no |
| 6 | C-13 did not account for p. 5 | verdict lowered | group_C, synthesis | C-13 | Contradicted to Partially Supported |
| 7 | "on MgO" not in the source read | removed; C-005 marked corrected | group_C, citations.json, synthesis | C-01 | no |
| 8 | C-003 shown as confirmed in Appendix B | shown as corrected | synthesis | — | no |
| 9 | substrate sharpness described too strongly; E-01 reply missing; "field sweeps" for five films | reworded | group_E, synthesis, 05_methods | E-01, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 33): the 15.7 K room-temperature value in the C-01 literature line, labelled unverified there. No verdict or severity rests on it.
