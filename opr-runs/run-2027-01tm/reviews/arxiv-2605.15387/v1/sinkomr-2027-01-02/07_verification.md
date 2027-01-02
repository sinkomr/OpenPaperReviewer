# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Yang et al. 2018 | none | could not open | none | stays unverified; 72 pm is marked unchecked and no verdict rests on it alone |
| C-011 | Lin et al. 2017 | metadata | could not open | none | stays unverified; no statement rests on it |

Valid: C-001, C-003 to C-010, C-012 (10 sources). Records of all 12 entries matched by DOI lookup. The quotations of C-001 and C-003 to C-010 were found in the downloaded copies; C-012 was re-read in PMC through a fetch tool.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3 power threshold | about 9 nW, within about 10 % | 8.4 to 9.6 nW overlap | successes 3.8×2.2 = 8.4, 1×9 = 9; failures 0.3×32 = 9.6, 1×9 = 9, 3.8×2.35 = 8.9 (Fig. 5 re-read) | yes |
| B-04 implied z | 0.74 to 1.19 nm | same | 0.5/0.68 = 0.74; 3.8/3.2 = 1.19 | yes |
| B-04 setpoint for z = 1.0 nm | about 10 fA | 8 fA | 500 pA × exp(−22 × 0.5) | yes |
| B-10 ratios | 3.7, 4.7, 5.6 | same | (3.8/0.5)(z0+0.235)/(z0+0.69) | yes |
| D-01 lock-in phase | 29°, 50 pm | 29.2°, 51 pm | atan(19 sin38 / (6+19 cos38)); ×628 pm/360 | yes |
| F-01 strain | about 8 % | 8.5 % | 102 pm / (1.7 nm × cos45°) | yes |
| F-06 carriers and densities | 0.6; 3×10^20; 3×10^17 | same | Iτ/e = 0.62; /2 nm^3; /2090 nm^3 | yes |
| App. E density | 3.1×10^20 | 3.1×10^20 | 5×10^10 A m^-2 × 10 ps / (e × 10 nm) | yes |
| C-04 halo height | about 12 pm | 11.9 pm | ln 1.3 / 22 nm^-1 | yes |
| F-04 against 2.2 pm | "same order" | 23 times larger | 50/2.2 | no, corrected |

## 3. Quotations

All 40 claim texts were matched against the paper's text by `build_claims.py`: 37 exact, 2 as words only (B-09, F-04), 1 not found (B-04, symbols). The three were checked by hand and are verbatim.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` on arrival. `claims.json` was rebuilt after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | Worded "indicative" and "suspected"; carrier-driven switching need not follow polarity | partly | answered with evidence: no measurement or test supports either route | — |
| F-02 | Worded "suggesting" | yes | none: it rests wholly on F-01 | — |
| B-03 | Both variables visibly matter | yes: the objection is to naming field | none | — |
| B-04 | Field values are stated to be estimates | yes: the caveat covers the value, not field against bias | none | — |
| B-10 | Order of points survives; raw bias is plotted | no | severity lowered, Major to Minor | Fig. 5 and App. C show the same separation against raw bias with no z model; App. B already calls absolute fields estimates |
| C-05, D-06 | Sec. III.B says unit-cell LDOS variation is pronounced only below −400 meV | yes | answered with evidence: size of the electronic change needed | — |
| D-01 | Paper says "apparent" | partly | answered: Secs. III.B and IV drop the word | — |
| F-03 | Worded "can be interpreted" | yes: it feeds the sliding comparison | none | — |
| F-04 | Conclusion compares magnitudes only | yes | wording on 2.2 pm corrected | — |
| F-05 | Worded "could be" | yes: Sec. V repeats the Weyl comparison | none | — |
| F-06 | Labelled an order-of-magnitude estimate for a possible mechanism | no | severity lowered, Major to Minor; confidence High to Medium (a quasi-1D channel is a matter of judgement) | Sec. IV "may stabilize", App. E; Abstract and Sec. V use no mechanism, so every conclusion there stands |
| F-07 | Proposed as a possibility only | no | severity lowered, Major to Minor | Sec. IV "may stabilize" and "may further stabilize"; Abstract and Sec. V do not state the mechanism |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Lock-in artefact said to vanish for contrast centred on the original rows; unequal weighting of two rows also moves the phase | condition restated as equal Fourier phase | group_D, synthesis | D-01 | no |
| 2 | 2.2 pm described as the same order as 50 pm | about 23 times | group_F | F-04 | no |
| 3 | "Field is never varied apart from bias" | at fixed bias it varies by about 20 %, with current | synthesis | B-04 | no |
| 4 | Li et al. energy range for unit-cell modulation rested on supplementary maps not opened | restated from their Fig. 4 and main text | group_C | C-06 | no |
| 5 | Sharma et al. "bulk-derived" switching imprecise; Sie et al. negative shear stated without its limit | 15 nm flake; "moderate" negative shear, Lifshitz transition noted | group_F, ref_13, ref_14, synthesis | F-01, F-05 | no |
| 6 | Fig. 5 described as plotting \|Vs\| | shows bias magnitudes only | group_B | B-08 | no |
| 7 | Severities in the defence pass | B-10, F-06, F-07 to Minor; I-6 moved to section 4; B-10 moved out of I-3 | groups B and F, synthesis, claims.json | B-10, F-06, F-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the 72 pm sliding value, in F-01 and F-04, marked as unchecked); C-011 (none).
