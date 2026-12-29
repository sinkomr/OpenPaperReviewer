# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-010 (8 sources). All eight DOI records match (`verify_citations.py`), and each recorded quotation was found in the downloaded arXiv text. The only Major finding (D-04, D-05) rests on the paper itself. The C-003 entry gained a note on the passage behind E-04.

## 2. Numbers

Fig. 4 values were re-derived from the vector marker coordinates of `pdftocairo -f 4 -l 4 -svg`, with axes taken from the tick marks (21 experimental and 24 simulated points).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, α 2.9-97 ms | 0.37(3) | 0.370(31) | unweighted log-log, 11 points | yes |
| C-03, "2.4-29 ms" | 0.44 | 0.442 | same result from 2.36 or 2.91 ms to 28.5 ms | yes |
| C-03, 3.56-97 / 4.9-97 / 9.7-97 ms | 0.34, 0.33, 0.27 | 0.335, 0.328, 0.267 | log-log | yes |
| C-03, start at 2.36 ms to 97 ms | not stated | 0.378(27) | log-log | added |
| C-03, drawn line | 0.367 from 3.56 ms | 0.367; linear-space fit 3.56-97 ms gives 0.362 with nearly the same endpoints | line path; least squares on n_d | yes; linear fit added |
| C-04, 1.87-120 / 3.75-120 / 7.5-120 / 1.87-30 ms | 0.30(2), 0.28(1), 0.26, 0.34 | 0.301(15), 0.282(14), 0.264, 0.342 | log-log | yes |
| C-04, linear fit and drawn line | 0.33, 0.322 | 0.327, 0.322 | as above | yes |
| C-04, local slope above 30 ms | 0.2-0.25 | 0.21, 0.25 | pairs 30-60 and 60-120 ms | yes |
| C-07, plateau | 0.13, 0.25, factor 1.9 | 0.127, 0.247, 1.94 | means below 0.9 and 0.5 ms | yes |
| C-07, slow-ramp ratios | 2.4-2.5; 0.024 near 100 ms | 2.45 (8 ms), 2.63 (10 ms), 2.60 (97 ms); 0.0247 at 97 ms | log interpolation | nearly; now "about 2.5-2.6" |
| C-01, range | 0.116-0.137 µm⁻¹ | 0.116-0.137 | markers below 0.9 ms | yes |
| D-04, ξs and bound | 0.54 µm, 0.46 µm⁻¹, 54 % | 0.541, 0.462, 0.53-0.54 | ξs = sqrt(ħ/2mΩc); σ = nħ sqrt(\|κ\|n/2m) rederived; Eexc/σL = 1/(4ξs) | yes |
| A-04, frozen window | -1.5 to +1.2 ms; factor 3.4 | -1.59 to +1.18 ms; 3.4 | numerical solution of Egap² < h\|dEgap/dt\| | corrected to -1.6 |
| A-03, nΔ/h | 750 Hz, 75 Hz | \|κ\| = Δ = 4.9 a0, so the same | from scattering lengths | yes |
| D-02, 1/k* and half wavelength | 0.76, 2.4 µm | 0.765, 2.40 | 1/k* = sqrt(2) ξs | yes |
| C-03, walls at slow end | about 3-8 | 2.9-8 | n_d × 300 µm, six slowest points | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 24 exact and 6 as words only (A-02, A-03, B-06, C-01, D-04, D-06). The numbers and symbols of those six were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks; `build_claims.py` reports no problems after the changes, and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The stated range τq ≳ 2 ms and the drawn line from 3.56 ms give a power law compatible with 1/3; the wide 0.27-0.44 range comes from windows that drop slow points | no | verdict lowered to Supported; "Blocked by C-03" removed | p.3 ("for slow ramps (τq ≳ 2 ms)") and Fig. 4(a): all windows keeping the points to 97 ms and starting at 2.4-4.9 ms give 0.33-0.38; later starts are within about 2 standard errors of 1/3 |
| C-03 (Major) | The quoted value is what a fit to the plotted points gives | partly | verdict lowered to Supported; unstated window and weighting kept as a minor point | p.3 and Fig. 4(a): 2.9-97 ms gives 0.370(31) |
| C-04 (Major) | The drawn line and a linear-space fit agree with 0.34(2), and the comparison is with 1/3 | partly | severity lowered to Minor; verdict unchanged | Fig. 4(b) line (slope 0.322, within 0.34(2)) and p.3 (α = 1/3): every value 0.30-0.34 leaves the KZ comparison standing; a log-log fit still gives 0.30, so the number needs its fit stated |
| C-07 (Major) | Agreement is claimed for behaviour and scaling; absolute density is non-universal and the paper says such quantities may differ | no | verdict lowered to Supported, confidence Medium; offset kept as a minor point | p.3 ("Qualitatively, experiments and simulations give the same behavior") and End Matter p.7 ("capture the scaling ... while non-universal quantities ... may differ"): no conclusion uses the absolute density |
| D-04 (Major) | The text says the condition was verified numerically, and the review's estimate is variational with an unknown simulation density | yes (block states the estimate is rough) | none | — |
| D-05 (Major) | The wording is "mainly determined", and energy conservation bounds the wall number | yes (a bound is not shown to be reached) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Window spread overstated the doubt on KZ scaling | C-02 re-judged; synthesis main problem removed | group_C, 06, claims.json | C-02 | yes: Partially Supported/Major to Supported |
| 2 | Same for the experimental exponent | C-03 re-judged; linear-space fit added | group_C, 05, 06, claims.json | C-03 | yes: Partially Supported/Major to Supported |
| 3 | Severity of the simulated exponent too high | Major to Minor | group_C, 06, claims.json | C-04 | severity only |
| 4 | Density offset rated against what the paper claims | C-07 re-judged; offset reported as minor | group_C, 06, claims.json | C-07 | yes: Partially Supported/Major to Supported |
| 5 | Density ratios and the 100 ms value slightly off | ratios given as 2.5-2.6; the 100 ms value dropped from the synthesis | group_C, 05, 06 | C-07 | no |
| 6 | Frozen window rounded to -1.5 ms | -1.6 ms | group_A | A-04 | no |
| 7 | E-04 said [26] "places the transition in that class"; [26] reports a theoretical expectation and leaves the quasi-1D case open | wording corrected | group_E, citations.json | E-04 | no |
| 8 | Run record said citation verification partial | set to all; finish date set | run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions.
