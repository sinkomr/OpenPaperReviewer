# Verification log

Done in a fresh context: yes (separate agent, same model; it had the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source had a result of error or could not open among those the review reports as confirmed. Record lookup (`verify_citations.py`): 13 of 13 records match (C-007's title was not compared by the script because of markup in the registry record).

Quotations for C-001, C-003, C-004, C-006, C-007, C-008, C-009 and C-011 were matched mechanically against the copies read in Phase 4. For C-002 and C-005 the abstracts were fetched again from OpenAlex and contain the recorded quotations. C-002 (Siemens et al.) stays at abstract level: a publisher PDF request had been denied by the tool's permission system, and no route to that PDF was tried in this phase. For C-001, the values the review uses were also checked in the arXiv copy: Table S1 positions (experimental column), Fig. 2b widths, and the Fig. S4 theory line.

Valid: C-001 to C-009, C-011 (10 sources). Unverified, not opened: C-010, C-012, C-013.

## 2. Numbers

Recomputed with scripts written in this phase (kept in the work folder, not in the output folder).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. 2 table (B-05, C-05) | 4/5 0.45 and 0.8; 5/6 0.27 and 0.75; upper 6/7 at most 0.15; 4/6, 4/7, 5/7 below 0.05 | 0.51 and 0.86; 0.27 and 0.75; 0.15; 0.02 | own colour-bar matching, 95th percentile in ±0.15 meV boxes | yes, within ±0.1 |
| B-08, C-05 | 6/7 below/above at least 2 | at least 1.8 | 0.27/0.15 | no; corrected |
| C-05 | model 4P row 0.85, 0.71, 0.62; 5/7 0.53; 7P diagonal 0.42; below/above 0.74, 0.85, 0.95 | the same | Eq. (1) with the stated parameters | yes |
| C-07 (old) | 1/V × 100 gives 4/5 ratio 2.2, others near 1 | 2.18, 0.96, 1.08; but 10¹⁷ cm⁻³ exceeds the all-absorbed bound 8.5×10¹⁶ | Eq. (1); A-03 arithmetic | arithmetic yes, inference no; corrected |
| D-02 | ratios to literature 1.2, 1.8, 2.3, 2.5 | 1.17, 1.83, 2.29, 2.49 | 0.35/0.30, 0.27/0.15, 0.21/0.09, 0.14/0.055 | yes |
| D-02 | truncated 0.055 → 0.083, 0.09 → 0.10 meV | 0.083, 0.101; 0.14 → 0.141 | product of two 50 ps truncated transforms | yes; effect at measured widths is small, now stated |
| D-06 | model-shape FWHM 1.41 γ, T2 factor 0.71 | 1.41 γ without inhomogeneity (equal cuts); 1.68 γ, factor 0.84–0.85, when diagonal/cross = 1.2 | Eq. (1) n = 4, 5 term sum convolved with a Gaussian | no: 0.71 is inconsistent with the measured ratio; corrected |
| D-06 | Lorentzian 2.48 γ, factor 1.24 | 2.52 γ, 1.26 (1.54 at ratio 1.85) | Voigt-type convolution | yes (rounding) |
| D-07 | inhomogeneous/homogeneous about 0.8 (Lorentzian), 0.6 (model shape) | 0.86; 0.62 | Gaussian FWHM over 2γ at ratio 1.2 | 0.8 corrected to 0.86 |
| C-02 | n a³ 0.055, 0.35, 1.6, 5.6 | the same | 10²¹ m⁻³ × a³ | yes |
| C-02 | per-state share reduces "perhaps by an order of magnitude, which would still leave n = 6–7 outside the dilute limit" | oscillator-strength shares give 0.01, 0.04, 0.11, 0.26 | μn² fractions over n = 3–7 | no; corrected |
| B-02 | shifts −0.06, −0.09, −0.11, −0.14 meV | the same | Table S1 experimental column | yes |
| A-03 | 8.5×10¹⁶ cm⁻³ if all absorbed | the same | 9.0×10⁷ photons in 1.06×10⁻⁹ cm³ | yes |
| B-07 | 6% by 0.2 ps; cross-peak about 0.1 of 6P diagonal | 6%; 0.12 | 1−exp(−0.2/3.2); × 3.3 × 0.6 | yes |
| C-04, D-04 | exponent about −1.6; ratios 1.20, 1.23, 1.24, 1.85 | −1.64; the same | log slope; widths read from Fig. 4 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text with `build_claims.py`: 34 exact. C-01 was checked by hand on the rendered page 3 and is verbatim (a PDF line break defeats the match). Quoted phrases in the blocks and synthesis were searched; one paraphrase in D-04 set in quotation marks was replaced by the paper's words. D-07 was located "Summary; abstract", but the abstract does not contain the quoted sentence; the registry location was corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No claim differed between block, synthesis table and `claims.json` after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The 6/7 box holds signal at the line crossing; the abstract claims only adjacent states in general | yes | none: the body names 6P–7P on both sides, and that must be narrowed | — |
| C-05 | p. 4 states the missing peaks and the asymmetry | partly | kept: "closely reproduce" (p. 4) is then used as strong support for C-06, so the stated limitation is not carried into the conclusion | — |
| C-06 | Uphill peaks at 5 K cannot come from transfer | yes, in B-06 and C-06 | none: this does not quantify "predominantly" or cover the below-diagonal side | — |
| C-07 | The wording is hedged, and elastic parameters cannot make the asymmetry | no | answered with evidence: parameter variations added, the unphysical density argument withdrawn; severity kept because p. 4 says "strongly suggests" and the Summary "are attributed" | — |
| D-02 | Excitation broadening is acknowledged, and is homogeneous broadening under these conditions | no | excitation part accepted; kept on the line-shape part, which the paper does not address (headline claim holding in narrower form). Near the Minor boundary | p. 4, "additional intensity-dependent contributions" answers only the excitation objection |
| D-06 | "Approximately"; inhomogeneity is small | partly | lower bound of the systematic raised from 0.7 to about 0.85; verdict and severity kept (the range, unquoted in the error bars, is about 0.85–1.25, more at n = 7). Near the Minor boundary | — |
| D-07 | The caption and p. 4 define the 20% as a width ratio and except n = 7 | partly | kept: the Summary calls it inhomogeneous broadening of about 20%, which is not the distribution width; block now cites the p. 4 wording | — |
| C-02 | Excitons are spread over states, so the gas is far more dilute; the derivation is in [38] | no | verdict Unsupported → Cannot Evaluate; severity Major → Minor | p. 3, the law μn² ∼ (n²−1)/n⁵, implies small per-state populations at high n; the comparison survives because Eq. (1) ratios barely change at tenfold lower density, and the justification is referred to [38], not supplied |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 dilute-limit argument overstated the per-state gas parameter | rewritten; Cannot Evaluate, Minor; synthesis I-4 moved to Section 4 | group_C, 06, 05 | C-02 | yes |
| 2 | T2 factor 0.71 assumed no inhomogeneity | about 0.85 at the measured width ratio | group_D, 06 | D-06 | no |
| 3 | C-07 relied on a density above the all-absorbed bound | argument replaced | group_C, 06 | C-07 | no |
| 4 | 6/7 asymmetry "at least 2" | at least 1.8; B-08 range 1.7–2.8 | group_B, group_C | B-08, C-05 | no |
| 5 | Inhomogeneous/homogeneous 0.8 | 0.86, stated as 0.6 to 0.9 | group_D, 06 | D-07 | no |
| 6 | Scan-window effect not sized against the measured widths | sized: at most about a third (n = 7) and a tenth (n = 6) of the excess | group_D | D-02, D-08 | no |
| 7 | Uphill transfer factor given only for 2.2 meV | 6% at 1.2 meV added | group_B, 06 | B-06 | no |
| 8 | D-07 location; D-04 paraphrase in quotation marks | corrected | 02, group_D | D-04, D-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([44] Borca), the paper's background attribution of stripes to continuum states (C-08 does not rest on it); C-012 ([33] Smallwood and Cundiff), the benchmark wording of checklist item P-9 and Methods Topic 1; C-013 ([39] Heckötter review), the paper's own literature comparison of line energies (B-02 rests on C-001 instead). C-002 and C-005 are confirmed at abstract level only.
