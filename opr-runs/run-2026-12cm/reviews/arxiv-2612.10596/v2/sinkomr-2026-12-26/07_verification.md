# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record lookup (`verify_citations.py`) matched all seven. Each quotation was found mechanically in the text of the version read, as saved during the review (preprints; published versions not opened). For C-001 and C-002, on which parts of Major findings rest, the supporting passages were also searched in the source text. A named mention in B-06 of a work that was not opened and not relied on was replaced by the paper's reference number.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 thermal widths | 1.2 % and 9.3 % of a | 1.1 % and 9 % | √(kB·1 µK/m) = 9.8 mm/s; frequencies × √(50/750) to 21 and 2.6 kHz; σ = v/(2πf) | yes |
| A-05 spread of V0 | 0.47 and 0.11 | 0.47 and 0.11 | Monte Carlo of (a/r)⁶, script rerun after reading it | yes |
| A-05 "matching 12 %" | thermal 0.11 matches measured 12 % | not a like-for-like comparison | p. 15 figure is a static bond-to-bond spread; √(0.11² + 0.12²) = 0.16 | no, corrected |
| Synthesis I-2, widths elsewhere | both smaller | radial smaller, axial equal | C-002: 120 nm = 1.8 % and 1 µm = 15 % of a | no, corrected |
| A-04 | 0.021 V0 | 0.021 V0 | 3⁻³ − 2⁻⁶ = 0.0370 − 0.0156 | yes |
| B-06 semi-infinite chain | about 10 sites at 1 µs, no turnover | 10.4 | Eq. (15), 200 sites, script rerun | yes |
| B-06 fitted chains | N = 10 rms 0.26; semi-infinite T ≈ 0.062 V0 | same | scan of T and N against values read from Fig. 2e; the figure shows a peak near 6.5 at 0.75 µs | yes |
| D-02 toy null | 18-23 % removed, \|ρ\| to about 0.005 | same | script rerun | yes |
| C-04 | 2 shots at three times, 6 in all | same | digitized markers × 400; bumps visible in Fig. 3d | yes |
| C-05 | one N between 370 and 430 at each time | all but Δx = a at 1.0 µs, which fits 600 | smallest N giving integer counts, each time and Δx | no, corrected |
| C-08 | p ≈ 0.85; pooled 20/45/36 | 0.847; 0.196/0.446/0.358 | pooled counts, chi-square, script rerun | yes |

## 3. Quotations

All 32 claim texts were matched against the extracted paper text: 31 exactly. A-03 was not matched because of a line-break hyphen ("gaugecharge") and reads correctly on p. 2. The new B-06 text is on p. 6.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-05; no other difference was found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The widths are an effective noise model that also covers static spacing non-uniformity; agreement with data supports them. | partly | answered with evidence: static 12 % plus thermal 11 % gives about 16 %, not 47 %; the text attributes the widths to the trap frequencies | — |
| B-06 | An ideal linear potential does oscillate; a finite chain matches the array's longest string. | no | claim text narrowed to the damping sentence, where the finding applies; type changed to interpretation; finite-array reply added. Verdict and severity kept: the explanation of the plateau has to be withdrawn or rewritten | — |
| B-07 | Coherence times far exceed 1 µs, SPAM is mitigated, and TDVP reproduces the data without a force term (p. 11). | no | reply added and answered; kept, since the agreement was obtained with widths that do not follow from the trap | — |
| C-10 | The paper says "consistent with" (abstract) and "at the present couplings" (p. 7). | partly | kept Major: the conclusion states causation without the hedge, so it has to be weakened | — |
| D-02 | The non-crossing rule changes the hopping amplitudes by construction, TDVP agrees, and only about 10 % of shots are removed (p. 7). | yes, in the block and I-1 | none: survives only in narrower form; no null under the same cut | — |
| D-03 | The asymmetry follows the locking mechanism of p. 7. | yes | none: depletion next to the reference string is built into the retained shots | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The static 12 % spread was used as a check on thermal widths | stated as a separate static contribution | group_A, synthesis | A-05 | no |
| 2 | Widths elsewhere called smaller in both directions | radial smaller, axial equal | group_A, synthesis | A-05 | no |
| 3 | B-06 judged a sentence that is correct for the ideal case | claim text moved to the damping sentence; context and reply added | registry, group_B, synthesis | B-06 | no |
| 4 | C-05 read "1000 shots" as contradicted although p. 14 states post-selection, which answers part of it; "each time" overstated the N range | Partially Supported, confidence Medium; one point with N = 600 noted | group_C, methods, synthesis | C-05 | yes: Contradicted to Partially Supported |
| 5 | Replies of the authors not recorded | added | group_B, group_C | B-07, C-10 | no |
| 6 | Citation verification recorded as partial although every source relied on was opened | set to all | run.json, synthesis | — | no |

No severity changed. Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Some of the paper's own references and its novelty statement were not checked; no finding rests on them.
