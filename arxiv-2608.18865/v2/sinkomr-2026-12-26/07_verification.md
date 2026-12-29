# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source had an error that changes what it is cited for, and none was left unopened. Valid: C-001 to C-025 (25 sources). The record lookup matched all 25.

- C-024 (c-BN equation of state) was unverified, with recalled constants. An open preprint (arXiv:cond-mat/0702656) was found and read; it gives the constants used.
- C-025 (paper's Ref. [5]) was cited in F-03 without a table entry. It was opened and added.
- C-016: the published version was re-read in full (Europe PMC XML). The note was tightened: it mentions annealed samples in connection with Tc, but attributes no resistance change to annealing. The statement in E-06 holds.
- Recorded quotations were matched against the local copies. Those that did not match mechanically (C-003, C-011, C-014, C-018, C-020, C-022) were found by hand; two-column text and symbols caused the misses.

## 2. Numbers

There are no Critical or Major findings. All figures behind the two verdicts first recorded as Contradicted (D-09, D-10) and a sample of others were checked.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-09, D-10 (Fig. S11a, rendered) | DAC 1 90–10%: 0.0244 to 0.0294; DAC 2: 0.0185 to 0.0188; DAC 1 90–50%: 0.0075, 0.0108, 0.0097, 0.0139 | same | read from the figure | yes |
| A-03 | 33.66, 32.99 Å³/La | same | 5.1254³/4; 5.0909³/4 | yes |
| D-05 | WHH 162, 157 T; other form 234, 227 T | same | 0.693·Tc·slope; Tc·slope | yes |
| D-05 | 'GL' values "equal" 117, 113 T | paper gives 120, 116 T | Tc·slope/2 | within 3%, not equal: wording corrected |
| D-07 | 1.40–1.66 nm; 2.50–2.96×10⁵ m/s | same | (Φ0/2πHc2)^½; ξ·1.76πkBTc/ħ | yes |
| D-08 | Table I slopes differ by 0.07–0.12 T/K | 0.02–0.12 | 0.95, 0.92 against 0.90, 0.83 | no: corrected |
| C-08 | 9.1 mΩ, 120 times | same | 3.9e-6/(26e-6 × 213.5e-9) × 1.3e-8 = 9.1 mΩ; /74 µΩ = 123 | yes (ρ is recalled) |
| C-09 | 12.5 nV; 12.5 Ω | same | 125 µΩ × 100 µA; 12.5 nV × 10⁵ / 100 µA | yes |
| E-04 | observed +0.26 Å³/La (days 84–243) | +0.22 (days 84–243); +0.26 is the full spread | (135.20 − 134.33)/4; (135.24 − 134.2)/4 | no: corrected |
| E-04 | 0.27–0.32 and about 0.75 Å³/La | 0.27–0.32, 0.76 | 0.054 × 5, 6, 14 GPa | yes |
| E-05 | deficit about 0.5 Å³/La, 0.3 H | 0.50–0.54, 0.30–0.32 | (0.76 − observed)/1.67 | yes |
| E-06 | 46% fall | 45.6% | (1.49 − 0.81)/1.49 | yes |
| A-05 | 2θ = 11.23° | 11.232° | Vinet, a0 3.6152 Å, B0 395, B0′ 3.62, 168 GPa | yes |

## 3. Quotations

All 44 claim texts were matched against the paper: 42 exact, B-02 matching as words only and C-09 not found. Both were checked by hand (§II.A and the Fig. S10 caption) and are verbatim apart from line breaks and symbols.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. D-09 and E-08 were changed in block and synthesis together. Result: 29 Supported, 9 Partially Supported, 5 Unsupported, 1 Contradicted; 29 none, 15 Minor.

## 5. Defence pass

No finding is Critical or Major. The defence pass was applied to the two Contradicted verdicts and to findings the paper itself might answer.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-09 | "Above 14 T" is a slip for "at 14 T"; the paper says 14 T is the maximum | partly | verdict lowered to Unsupported: absent data do not contradict | Fig. S11 caption ("begin to broaden at 14 T"); §II.C, last sentence; the sentence as written still names an unmeasured range |
| D-10 | The dip is about 0.3 K and may be scatter | yes | none: no uncertainty is given and the plotted points are not monotonic | — |
| E-08 | The claim says only "reinforcing", and §III cites formation from LaH3 | no | verdict raised to Supported | §III (Refs. [2, 36]) and §IV |
| E-04 | The two gauges differ by a known 5–15 GPa | no | answered in block: an offset does not explain changes of 6 and 14 GPa | §V |
| A-03 | The volumes lie within the literature scatter | yes | none. Under-rating considered: the abstract says "excellent agreement", but no conclusion depends on it (phase identity rests on indexing and Tc), so Minor, not headline | — |

The seven headline claims were re-read against their blocks and the paper; none was changed. E-01 rests on diffraction only to day 243 (DAC 1) and about day 103 (DAC 2), which its block states.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted used where there are no data | Unsupported, Minor | group_D, synthesis | D-09 | yes |
| 2 | "Reinforcing" read as "establishing" | Supported | group_E, synthesis, 05_methods | E-08 | yes |
| 3 | Slope difference range | 0.02–0.12 T/K | group_D | D-08 | no |
| 4 | Observed volume rise mislabelled; §V gauge offset not mentioned | both values given; passage added | group_E | E-04 | no |
| 5 | 'GL' values called equal | within 3% | group_D | D-05 | no |
| 6 | c-BN constants recalled | checked (C-024) | group_A, citations, synthesis | A-05 | no |
| 7 | Ref. [5] cited, unopened, not in table | opened, added as C-025; description of the film corrected | group_F, citations, synthesis | F-03 | no |
| 8 | Notes on C-001, C-007, C-015, C-016 and ref_16 incomplete | updated | citations, ref_16 | E-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Not covered by it: the copper resistivity used to recompute C-08 is recalled, and the SIM921 and SR560 specifications were not checked (C-07, C-09).
