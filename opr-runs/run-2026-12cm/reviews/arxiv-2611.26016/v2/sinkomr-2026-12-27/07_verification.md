# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those a finding rests on. Every identifier matched its record (7 matches; C-003 has no DOI or arXiv identifier and was checked against the opened file).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Jeckelmann and Jeanneret, Rep. Prog. Phys. 64, 1603 (2001) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources). Quotations of C-001, C-002, C-003, C-006 and C-007 were matched mechanically against the stored source text; C-004 by hand (two-column layout); C-008 against the abstract fetched again in this phase.

The paper's [25] and [26], which C-07 concerns, were not read in full; [26] was not reached.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 table, ε/μ | 2.6e-3, 6.7e-3, 1.1e-3, 0.057, 0.021 | same | 6.45e-4/0.25; 1e-7/1.5e-5; 0.01/9; 100/1761; 1e5/4.80e6 | yes |
| I-1 table, Eq. 7 | 8.6e-9, 1.5e-7, 6.9e-10, 5.2e-6 (3e-7), 2.0e-9 (9e-8) | 8.59e-9, 1.48e-7, 6.86e-10, 5.20e-6 (2.95e-7), 1.96e-9 (9.4e-8) | (ε/μ)^n / 2 | yes |
| I-1, prior π (added here) | 2.2e-4, 8.6e-5, 5.2e-4, 1.0e-5, 2.8e-5 | same | 5.73e-7 / (ε/μ) | yes |
| C-04, I-4 | 0.030, 9.4e-4 | 0.0295, 9.42e-4 | (10ε/μ)^n / 2 | yes |
| D-03 | 0.25 Ω (19 µΩ/Ω), 0.11 Ω (13 µΩ/Ω) | 0.250 Ω (19.4), 0.111 Ω (12.9) | nodal analysis of the six-element network with 1 Ω added to one element | yes |
| D-03, section 2 | few mΩ | about 5 mΩ | 0.1 µΩ/Ω × 12906 Ω / 0.25 | yes |
| B-02 | 5.20 ε², 0.75 (ε/μ)², 0.58 | same | √3 × 3ε²; 3ε²/4μ²; 1/√3 | yes |
| C-06 | η_R 0.54, 0.054 | 0.539, 0.0539 | −log10[(0.01/μ)^3/2]/D_T | yes |
| B-05 | σ ≈ 0.051; pair means −0.03, 0.05, −0.04 | 0.051; −0.026, 0.050, −0.040 | ten DCC points re-read from Fig. 4(c) | yes |
| C-02 | 1761, 1936 Ω; 5.48, 4.80, 7.63, 5.15 MΩ | same | SM Sec. 5 derivatives | yes |

## 3. Quotations

All 37 claim texts were compared with the paper's text by `build_claims.py`: 29 exact, 5 as words only (B-07, C-07, D-04, D-06, D-09), 3 not found (C-06, C-08, E-03). All eight were compared by hand with the layout text and are on the stated pages; the mismatches come from line-break hyphenation and symbols.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the changes below, and the synthesis table was edited to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | Faults are rare, so the chance of a hidden one is π·ε/μ, far below ε/μ | no | answered with evidence: π needed for 5σ added to B-03 and I-1; verdict and severity stand | — |
| D-08 (Critical) | ρxx data independently confirm the chip | yes (D-07, I-2): they show health, not detection | none | — |
| B-04 | More arms add measurements that constrain faults | yes | none | — |
| B-05 | Offsets are assigned to the uncertainty budget; pair means lie within ±ε; the device value is insensitive to ε | partly | severity lowered Major → Minor | p. 10 (systematics in the budget), p. 12 and SM Sec. 3; Fig. 4(c). Φ stays beyond 5σ for ε up to four times larger, so no conclusion changes |
| C-03 | Eq. 8 does exceed the threshold for both designs | yes (Partially Supported) | none | — |
| C-04 | [25], [26] support the noise floor | yes | none; blocked by B-03 in any case | — |
| C-06 | SM Sec. 5 analyses the shunt fault, and single faults are also better exposed in star-mesh | no; "omits shunt faults" was too strong | text rewritten; verdict and severity stand, since the η_R gain does not hold and shunt faults need the nominal comparison | — |
| C-07 | The cited sources may show the floor | no: judged from an abstract | verdict Unsupported → Cannot Evaluate, confidence Low; severity stands | p. 7 cites [25], [26], neither read in full |
| D-03 | Chip data exclude large faults directly | yes | none | — |
| D-07 | ρxx at currents far above the bridge currents shows the chip is quantized, which is the result being validated | partly | severity lowered Major → Minor | p. 17 and SM Sec. 7, Figs. 3-SM, 4-SM. The chip conclusion stands; the detection gap is carried by D-08 |
| D-09 | The sentence is conditional on the confidence metric; Sec. V suggests sampled internal checks | yes: the metric fails and Sec. IV ignores the common-mode caveat | none | — |
| A-04 | Breakdown is abrupt, so 1 Ω is a low scale for a broken element; a mΩ limit is a compliance level | partly | verdict Unsupported → Partially Supported, confidence High → Medium; severity stands | SM Sec. 4. The narrower statement is a low scale for hard breakdown, not protection at metrological accuracy |
| A-06 | Independence is stated as an assumption and Sec. V mentions common-mode terms | yes: the conclusions still claim 5σ | none | — |
| E-03 | Cyclic comparison is a real, cheap check | yes, in the block, but the verdict was harsher than for E-05 | verdict Unsupported → Partially Supported; severity stands | p. 3, Sec. III, Fig. 4(c): a consistency check for unequal faults, not a solution to verification |
| E-05 | p. 10 compares with nominal, which catches common faults | partly | text clarified; verdict and severity stand (ε as implemented is a spread) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Single-fault figures did not say they assume a fault is present | Added the prior needed for 5σ | group_B, synthesis | B-03 | no |
| 2 | "Φ scales as μ^n" (sign of the exponent) | P(A) scales as μ^-n | group_A, synthesis | A-04 | no |
| 3 | C-06 said the model omits shunt faults; SM Sec. 5 analyses them | Rewritten | group_C | C-06 | no |
| 4 | A-04 verdict and confidence; [27] unread | Partially Supported, Medium | group_A, synthesis | A-04 | yes |
| 5 | C-07 judged on unread sources | Cannot Evaluate, Low | group_C, synthesis | C-07 | yes |
| 6 | E-03 inconsistent with E-05 | Partially Supported | group_E, synthesis | E-03 | yes |
| 7 | B-05 and D-07 rated above the rubric's test | Minor; former issue I-4 moved to section 4, I-6 became I-5 and covers D-09 only | group_B, group_D, synthesis | B-05, D-07 | severity only |
| 8 | B-07 basis page incomplete | pp. 18–19 added | group_B | B-07 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([27]) is listed as one of the sources of the 1 Ω scale (A-04) and was not read; no finding rests on what it says.
