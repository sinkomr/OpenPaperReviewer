# Verification log

Done in a fresh context: yes
Web access: yes

Method of the source check: record lookup (`verify_citations.py`, 11 of 11 match) and reading the copies Phase 4 downloaded. Published versions were not opened.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-011 (11 sources).

Notes: 10 of the 11 recorded quotations were found by plain text match; C-003's is split across two columns and was matched by eye. C-008's quotation did not contain the number it supports and was extended. One description of C-007 was reworded (correction 6); the source itself is not in error. The E-03 search result ("no earlier single-sweep report found") was not repeated; that verdict stays at Low confidence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | intercept −2.0 ± 0.26; rms 0.08 and 0.22 | −2.01 ± 0.26; 0.078, 0.225 | least squares of read-off λ on F^-1/2 (slope 4.96); proportional fit k = 2.64 | yes |
| D-02, I-1 | λ ∝ F^(−0.95 ± 0.07) | −0.945 ± 0.068 | fit of ln λ on ln F | yes |
| D-01 | Bc ∝ F^(0.50 ± 0.16) | 0.50 ± 0.09 | fit of ln Bc on ln F | exponent yes, uncertainty no |
| A-03 | 5.57×10^15, 1.38×10^16, 4.8×10^16, factor 8.7 | 5.572×10^15, 1.378×10^16, 4.82×10^16, 8.66 | (1/3π²)(2eF/ħ)^(3/2); geometric mean of 10.87, 0.99, 6.76 T | yes |
| D-05 | 2.52×10^16; λ = 1 at 3.2 or 4.0 T | 2.524×10^16; 3.17, 4.04 T | power-law fit; ln λ against F^-1/2 | yes |
| D-07 | d ln Bc/d ln F ≥ 1.5 − 1/L; L ≲ 1.1; a ≳ 5 nm | same | d ln Bc/d ln F = 0.5 + [G/(G−ħπ)][1 − D/(1+DL)], G = C/(F(1+DL)²); κa = e^-1.1 = 0.33, kF = 6.7×10^7 m^-1 at 1.5 T | yes |
| D-07 | s0 ≈ 5–18 | 5.8–13.4 for Fig. 4 | s0 = 2π/ln λ | no (range included angle data) |
| C-05 | e^(2π/s0) for fields | 3.20 at s0 = 5.4, against 3.16 in ref. 11 | e^(2π/5.4) | yes |
| B-05 | g ≈ 33 | 33.2 | 2 × 1.66 × 0.15 / 0.015 | yes |
| B-06 | amplitude ratios 0.09, 0.23, 0.03 | 0.089, 0.225, 0.031 | LK factor, coefficient 14.69 × 0.015 T/B | yes |
| C-06 | velocity ratios 2.6, 2.2 | 2.66, 2.21 | vF = ħ sqrt(2eF/ħ)/m* | first rounds to 2.7 |
| C-01 | 2D and ellipsoid differ by about 6% at 75° | 5% (a), 12% (c) | F3D formula against F_b/cos 75° | no (c side) |

## 3. Quotations

All 30 claim texts were compared with `paper_plain.txt` by `build_claims.py`: 20 exact; 5 as words only (A-02, B-02, C-04, D-01, D-05); 5 not found (B-01, C-01, C-05, D-02, D-04), caused by page numbers, line-break hyphens and equations. The headline and Major ones among these were checked by eye against the text and, for equations, page images: all verbatim and correctly located. The quotation "the first peak beyond the SdH QOs" (p. 5) is verbatim.

## 4. Consistency

Before the corrections, the scrutiny blocks and the synthesis table agreed (read side by side). `claims.json` was rebuilt from the registry and blocks after them and passes the validator, so no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | points lie on the line; a screening power law kF^(−p) fits | partly | answered with evidence: p ≈ 1.9 is fitted, not predicted | — |
| D-04 (Critical) | theory is semiquantitative; a screening form can be fitted | partly | answered: supports only the qualitative claim (D-03) | — |
| A-03 (Major) | assumption stated; used only to show variation | partly | verdict lowered to Partially Supported; severity lowered to Minor | p. 5, "the estimations here demonstrate the variation in carrier density". The λ(F) trend and Bc > BQL use F or ratios; the one absolute use (p. 9) is D-05, absent from Abstract and Discussion |
| C-04 (Major) | index plots in S8–S10; λ already lower at 75° | partly | none | — |
| C-05 (Major) | the formula is the radius ratio; no value is derived from it | partly | severity lowered to Minor (verdict kept) | p. 5 defines λ; p. 9 uses only ln λ ∝ 1/Z*, unchanged by a constant factor; no s0 or Z*α* is quoted |
| D-03 (Major) | worded "suggest" | no | answered: pp. 10–11 drop the hedge | — |
| D-05 (Major) | "suggests"; a side extrapolation | no | severity lowered to Minor | p. 9, "This threshold suggests"; not repeated in Abstract or Discussion, so the other conclusions stand without it |
| D-06 (Major) | both periodicity tests (Fig. 2c–d, f–g); no log maximum at 1.1 T | partly | added to block; none | — |
| D-07 (Major) | curve follows data; same argument in ref. 23 | partly | none | — |
| E-01 (Major) | established model, cited on p. 3 | yes | none: a headline claim with a narrower form is Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 judged against more than it says | Partially Supported, Minor | group_A, synthesis, ref_35 | A-03 | yes (and severity) |
| 2 | C-05 rated Major though no conclusion depends on it | Minor; ref. 11 evidence added | group_C, synthesis, ref_11 | C-05 | severity only |
| 3 | D-05 rated Major | Minor; ZrTe5 comparison qualified | group_D, synthesis | D-05 | severity only |
| 4 | E-02 marked Contradicted by a source that shows no simultaneous observation | Partially Supported | group_E, synthesis | E-02 | yes |
| 5 | Bc exponent uncertainty, s0 range, velocity ratio, 2D/ellipsoid difference | 0.09; 6–13; 2.7; 5% and 12% | group_C, group_D | D-01, D-07, C-06, C-01 | no |
| 6 | Ref. 35 described as reporting a mismatch | reworded: results close, differences possibly from anisotropy | group_A | A-03 | no |
| 7 | Missed: the paper cites ref. 11 for a Bc expression the version read does not contain | added | group_D, ref_11, synthesis | D-07 | no |
| 8 | C-008 quotation lacked the value; used-for lists incomplete | fixed | citations.json | B-05 | no |
| 9 | Verification line "partial" with all cited sources opened and confirmed | "all" | synthesis, run.json | — | no |

Final sweep: no source is marked as an error, so no phase file uses one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprint or arXiv versions (C-004 as the 2018 preprint). The paper's own citation of ref. 48 for a smaller b-axis velocity could not be confirmed, as C-06 states.
