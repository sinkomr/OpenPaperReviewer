# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper, the sources and the fitting code, not the reasoning behind them)
Web access: yes

## 1. Sources

No source was found in error. Every outside source cited in phases 1 to 6 has an entry in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-014 (14 sources). Notes:

- Records: `verify_citations.py` matched 11. C-002 and C-013 first failed with HTTP 429 and were found on retry. C-003 showed a year difference (arXiv 2002, journal 2003); the journal record matches.
- Quotations: those of the full-text sources behind Critical and Major findings (C-001 to C-004, C-012, C-014) were found in the downloaded texts. Abstract-only quotations (C-006 to C-010, C-013) support Minor, Cosmetic or Supported findings and were taken as recorded.
- C-014 (Minkov et al., dephasing at g of order 1) was added in this phase.
- The second ILP implementation used here was written from recollection of the closed series (reference 20 of the paper, not opened). No finding rests on that attribution: it is validated by its numerical agreement with the first implementation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, B-03, Topic 3: ILP model | Landau-level sum | same to 0.0003 e²/πh | closed series form, three (Lφ, Lso) pairs, five fields | yes |
| D-01 | curves imply Lso 31.5-37.0 nm | 31.3-36.7 nm | refit of Fig. 5(a) fit curves with free offset; rms 0.0001-0.0002 | yes |
| D-01 | printed lengths rms 0.020-0.035 | 0.020-0.036 (offset fixed); 0.007-0.010 (offset free) | best A at printed lengths | yes, range corrected |
| C-06 | Eq. (8) ratios 1.00 to 1.01; g 1.27-2.50 | same | g = σh/e²; g/√ln g; equation checked on the page image | yes |
| C-06 | Lφ/σ 980 to 700 nm/mS | 977, 698 | 48.05/0.0492, 67.54/0.0967 | yes |
| C-05 | Eq. (8) 170-190 nm; factor 4 to ref. 26 | 169-188 nm; 4 | m* = 0.4 me; page images | yes |
| D-02 | ratios 1.32-1.44 | same | Lso²/τso over Lφ²/τφ | yes |
| D-03 | Bso 0.111 to 0.083 T; α falls 13% (15% refit) | same | ħ/(4eL²); ħ²/(2m*L) | yes |
| B-03 | data +0.013, +0.048; model −0.10, −0.14 at 0.05, 0.1 T; dip 0.17 near 0.1 T | model −0.08, −0.14; dip 0.15 near 0.13 T | printed lengths, A = 0.648 | no, corrected |
| B-02, I-4 | windows 1, 2, 4 T: 52, 63, 113 nm | same | 50 uniform points | yes |
| B-03 | 90 nm with the paper's window | 90 (46 points) or 113 (50 uniform) | same data, same window | stated with its sampling dependence |
| Topic 3 | fit on "46 uniformly spaced fields" | not uniform | code | no, corrected |
| B-02 | (μB)² 2 × 10^-4 at 4 T | 2.2 × 10^-4 | μ = 37.4 cm²/Vs | yes |
| A-05 | ΔRH/RH 0.22 | 0.218 | 2.63/2.16 − 1 | yes |
| A-01 | 158 Å | 158 Å | 1.54/(0.0105 × 0.927) | yes |
| C-09 | about 1 × 10^13 cm^-2 | 1.0 × 10^13 | ε0 × 9 × 4 V/(e × 20 nm) | yes |
| B-06 | p 1.21-1.36 | same | log-log fits and pairwise slopes | yes |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py`: 27 exact, 4 on words only (C-02, C-03, C-04, C-06), 5 not found (B-03, B-08, C-05, C-08, E-03). The nine were compared by hand with the text or page image; the differences are symbols, superscripts and line-break hyphenation. None is mislocated.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after the rebuild from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | 4 T is a conservative limit inside the diffusive range | partly | none on severity; Btr ≈ 40 T added: the stated reason is still negligible and the window still matters | — |
| B-03 | the fit describes 0.11-4 T and the trend with T is clear | yes (strongest reading) | answered with evidence: the paper's own fit curve dips near 0.13 T; numbers corrected | — |
| B-04 | Lso(T) is only reported | no | severity lowered Major to Minor | p.7 and Conclusions: no conclusion is drawn from Lso(T), so a correction leaves them standing |
| B-05 | a spin-orbit form fits better than a form without (this review's own refit) | partly | answered with evidence; severity kept: the model's predicted low-field dip is absent | — |
| C-04 | a weak τφ trend is what interaction theory gives at g ≈ 1-3 | no | severity kept Major; reasoning revised; confidence High to Medium | — |
| C-06 | Eq. (8) is a large-g form; the theory treated properly gives the observed rise | no | verdict Contradicted to Partially Supported; severity Critical to Major; confidence to Medium | Fig. 5(d) data with p.8: the Lφ values agree within 4-17% with the self-consistent rate [C-014], so compatibility survives; the printed equation and linear fit do not |
| C-07 | gate and temperature dependence both fit interaction dephasing | partly | verdict Unsupported to Partially Supported; severity Critical to Major; confidence to Medium; block removed | Fig. 5(d) and p.7 (p = 1.32): the narrower claim of consistency stands; dominance does not |
| D-01 | the trend in Lso is the same in the refit | yes | none; independent implementation confirms | — |
| D-02 | τso matches what the plotted curves give; only Lso is wrong | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 5(a) fit curves and Fig. 5(c): refitted τso falls 5.3 to 3.7 ps with the paper's D, so the fall stands |
| D-03 | "coupling" could mean 2αkF, which may not fall if density rises | no | answered in the block; verdict and severity kept: p.8 ties the claim to Rashba coupling growing with field, and kF is not reported | — |
| D-04 | Lso barely changes while D doubles, the DP signature | partly | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 5(b,c) and p.8: consistency with DP survives; confirmation does not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The finding that interaction theory predicts a flat Lφ applied only to the large-g logarithm, unreliable at g = 1.3-2.5; a self-consistent rate reproduces the data approximately | C-06, C-07 re-judged; C-04 reasoning revised; C-014 added | group_C, 05, 06, ref_26, citations, claims | C-04, C-06, C-07 | yes (C-06, C-07) |
| 2 | DP claim rated as not standing although the review itself said the trend is consistent with DP | re-judged under the headline rule | group_D, 06, claims | D-04 | yes |
| 3 | τso counted as contradicted by the same inconsistency the curves attribute to Lso | re-judged | group_D, 06, claims | D-02 | yes |
| 4 | Severity of Lso(T) finding too high | Major to Minor | group_B, 06, claims | B-04 | no |
| 5 | Model low-field values and dip depth wrong | −0.08, −0.14; 0.15 near 0.13 T | group_B, 05, 06 | B-03 | no |
| 6 | Fit sampling described as uniform; 90 and 113 nm given for one window without explanation | described correctly | group_B, 05, 06 | B-02, B-03 | no |
| 7 | Derived prefactor's magnitude (60-67 nm, close to the data) not reported | added | group_C | C-05 | no |
| 8 | Citation verification marked partial with every table source confirmed | set to all | 06, run.json | — | no |

Final sweep: no source is marked as an error, and a search of the phase files found no remaining use of the corrected values.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the sources in the citations table. References of the paper that the review did not open (among them 15, 20 and 25) support no statement of the review. Sources read only as abstracts are listed in `citations.json`.
