# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Record lookup (scripts/verify_citations.py): 8 of 8 match. The titles of C-003, C-005 and C-007 were compared by hand with the returned records; they agree (the record for C-005 has a longer title than the table gives).

Quotations: C-001, C-002, C-003 and C-006 were matched against the arXiv text held from Phase 4. C-004, C-005, C-007 and C-008 rest on published abstracts; their recorded quotations and URLs were checked for fit with the statement attached and the abstracts were not fetched again. No Major finding or Contradicted verdict rests on an outside source.

The paper's refs. [25], [32], [33] and [35] are mentioned in the review as not opened. No finding relies on them, so they have no entry.

## 2. Numbers

Recomputed with new code from the points read from the vector figures. The points were not re-read; Fig. 4 was looked at once and agrees with the values used (minimum near 13.5 T, 1.6103 eV at 0 T).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | unweighted ħω0 20.39, µ* 0.0827, V 5.95, δ 11.89, ΔC -2.53; rms 6.9 µeV | 20.390, 0.08266, 5.947, 11.895, -2.529; 6.89 | joint least squares, Eqs. (3), (7), 78 points | yes |
| C-02, I-1 | all five quoted values recovered within about 0.4 % with 3X residuals x 0.22 | Eg 1578.70, ħω0 19.73, µ* 0.08391, δ 11.31, ΔC -2.150; largest deviation 0.41 % (µ*) | same fit, 3X residuals multiplied by 0.22 | yes |
| C-02, I-1 | ħω0 17.3-20.4 for weights 0.01-100 | 17.26 to 20.42 | weights 0.01 to 100 | yes; the low end misses the 3X curve (rms 45 µeV) |
| C-02, I-2 | X alone 17.2 ± 0.4, µ* 0.0893; 3X alone 19.2 ± 0.7, 0.0869 | 17.23 ± 0.41, 0.08926; 19.19 ± 0.70, 0.08685 | single-line fits | yes |
| C-02 | correlations 0.97-1.00 | 0.967 to 1.000 | covariance of joint fit | yes |
| C-02 | factor 0.9 or 1.1 gives ħω0 26.5 or 15.9 | 26.52, 15.91 | orbital term of Eq. (7) scaled | yes |
| C-03 | V 4.6-6.0 over the tests | 4.56 to 5.96; 5.5-6.0 where both lines are described; 3X alone 4.8-7.4 for factors 0.9-1.2 | as above | yes, but the low end comes from a fit that misses 3X (see 6) |
| C-05, I-2 | 3X rms 7 to 45 µeV with X-alone values | 7.1, 44.9 | 3X fit with ħω0, µ* fixed | yes |
| C-05 | pooled rms 5.8 to 6.9; F about 14 (2, 71) | 5.84, 6.89; F = 13.97 | ((SSjoint - SSsep)/2)/(SSsep/71) | yes |
| C-05, I-2 | factor 0.9 to 1.2 moves 3X-alone ħω0 from 22 to 16 while rms falls | 21.9 to 16.3; rms 7.42 to 6.41 µeV | 3X-alone fits | yes |
| D-01 (chosen at random) | 1.122, 3.287 | 1.122, 3.287 | slope through origin, B ≤ 8 T | yes |
| D-04 (chosen) | 0.933, 0.0300, 5.5 µeV | 0.9332, 0.02997, 5.48 | Eq. (10) fit | yes |
| D-07 (chosen) | 15.8 against 12.6 µeV | 15.76, 12.59 | quadratic and Eq. (12) fits | yes |
| D-08 (chosen) | 3.561, 14.81 T | 3.561, 14.81 | Eq. (12) fit | yes |
| B-04 (chosen) | 13.58 T | 13.580 | Eq. (8) with quoted values | yes |

## 3. Quotations

All 35 claim texts were compared mechanically with the paper's text (build_claims.py): 29 exact, 4 matching as words only (B-05, D-04, D-08, E-03: symbols), 2 not found (E-01, E-07). E-01 and E-07 were checked by hand and are verbatim; line-end hyphenation and two-column layout defeat the match. Claim locations were compared page by page; no mislocation was found.

## 4. Consistency

Scrutiny blocks, synthesis appendix and claims.json agreed before the corrections. claims.json was rebuilt from the registry and blocks afterwards; build_claims.py reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The values are approximate, effective parameters, not to be identified with single-particle quantities; the unweighted fit moves ħω0 by only 3 %; down-weighting noisier 3X data is legitimate | partly | answered with evidence: the caveats concern meaning, not determination; the scatter of single-line fits implies a weight near 0.6, not 0.22; X alone gives 17.2 ± 0.4 meV without the two-level model. Verdict and severity kept | — |
| C-03 | "Approximately 5.7 meV" is stated as an effective coupling inside a two-level model, and every fit that describes both lines gives 5.5-6.0 meV | no | verdict raised to Supported, severity Major removed, confidence High to Medium; the over-precise ±0.055 meV is kept as a minor point | Sec. III.B, p. 5 (Vmix effectively accounts for Coulomb and anisotropy effects) and Sec. IV, p. 7 (value given within the effective two-level model; microscopic identification left open). The claim survives because the value holds wherever both lines are fitted within that model |
| C-05 | Both lines come from one dot, so the potential is the same; the paper speaks of a common effective scale | yes, in the block and I-2 | none: the abstract says the results reveal a common scale, which needs narrowing to compatibility; no passage states that limit. Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 was judged Partially Supported, Major, partly on a 4.6 meV value from a fit that misses the 3X data | Supported, Medium confidence; block, tables and finding I-1 rewritten | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-03 | yes: Partially Supported to Supported, Major to none |
| 2 | "Other reasonable choices" covered weightings that fit only one line | The range is now described as running from X alone to the unweighted joint fit | 06_synthesis.md | C-02 | no |
| 3 | C-02 did not answer the paper's "effective parameter" caveat or a scatter-based weighting | Two sentences added to the block | 03_scrutiny/group_C.md | C-02 | no |
| 4 | Citation verification was marked partial although every source in the table is confirmed | Set to all; the abstract-only limit is still stated | 06_synthesis.md, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-005, C-007 and C-008 were read as abstracts only, and C-001, C-002, C-003 and C-006 as arXiv versions.
