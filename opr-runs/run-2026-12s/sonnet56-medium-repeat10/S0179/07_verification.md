# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Qin et al. 2024 | abstract | error | misattributed | title corrected (Co1-x, copied from the paper's reference list, to Co2-x); no verdict depends on it |
| C-013 | Liu et al. 2020 (FePt) | abstract | error | other | the arXiv file recorded as full text is an earlier manuscript without the recorded quotation or a composition-gradient account; access lowered to the published abstract, which holds the quotation and supports B-01 and D-05 |
| C-014 | Erratum to Ouardi et al. 2019 | metadata | could not open (record only) | none | added as unverified; it was mentioned in Phases 1 and 4 without a table entry |
| C-015 | Correction to ref. [24] 2025 | metadata | could not open (record only) | none | added as unverified; same reason |

Valid: C-001 to C-008, C-010, C-012 (10 sources). C-009 is not used and no file refers to it. Records: 14 of 14 entries match by identifier lookup. Quotations for C-001, C-002, C-003 and C-012 were found in the arXiv full texts; those for C-004 to C-008, C-010, C-011 and C-013 in the OpenAlex or Crossref abstract or title. The C-006 and C-010 quotations did not name the compound or quantity and were replaced by the record titles, which do.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, F-02 | z* = 5.3 nm | 5.29 nm | ts ln(1 + tr/ts), ts = 1.61, tr = 41.4 | yes |
| I-1, F-01 | c0 = 0.64 Å, c∞ = 5.73 Å, residuals ≤ 0.016 Å | 0.640, 5.731, max 0.016 | least squares of Eq. (4) on 6.058, 6.160, 6.205, 6.183, 6.133 | yes |
| I-1, F-02 | c(t) - c(0) = +0.50, +0.54, +0.50, +0.40, +0.24 Å | +0.503, +0.541, +0.502, +0.395, +0.244 | c0 (1 - e^(-t/ts)) e^(-t/tr) | yes |
| I-1, F-02 | top-bottom c = +0.23, +0.20, +0.11, -0.02, -0.15 Å | +0.232, +0.199, +0.114, -0.023, -0.145 | numerical half-film averages | yes |
| I-1, F-02 | top-bottom SHC = +200, +290, +160, -110, -160 | +201, +292, +163, -108, -163 | linear interpolation, extrapolated above 6.21 Å | yes; extrapolation now stated (held constant: +191, +162, +97, -29, -117) |
| D-02, I-3 | xi ≈ -0.09 + 0.021 t/nm, zero near 4 nm | -0.091 + 0.0208 t, zero 4.4 nm | unweighted line through four points | yes |
| C-05 | xi_DL about 0.33 and -0.040 | 0.333; 0.331, -0.040 | Eq. (2); xi/t times t | yes |
| A-02 | pseudomorphic c about 5.87 Å | 5.870 | 5.77 (1 + 0.857 × 0.0203) | yes |
| A-07 | KU about 1.9e6 erg/cm3 | 1.86e6 | Hk = 8.6 kOe; Ms Hk/2 + 2πMs² | yes |
| D-08 | 83 % of peak elongation at 40 nm | 83 % | 0.363/0.435 | yes |
| B-03 | loop fractions 67, 17, 38, 16 % | same | loop height / twice AHE half amplitude | yes |

Figures 1, 3 and 4 were looked at again to check the values these rest on.

## 3. Quotations

All 41 claim texts were matched against the plain-text extraction: 41 exact. Eq. (3) to (5) were checked against a page image; Eq. (5) prints t in the second exponent, as the review says.

## 4. Consistency

No mismatch found between the scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the blocks after them. Counts: 9 Supported, 14 Partially Supported, 10 Unsupported, 3 Contradicted, 5 Cannot Evaluate; 4 Critical, 9 Major, 19 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | "Gradient" means ∂c/∂z at the top surface, which is positive at 3 nm and negative for thicker films | partly | answered with evidence; Critical kept, because the slope at one point does not give the claimed reversal of asymmetry across the film | — |
| F-02, F-03 | Unequal spin absorption at the two boundaries, as in [C-002] Eq. (3), moves the sign change to between 3 and 6 nm | no | answered with evidence: with σ rising with c and fixed β, sign(β_t σ(c(t)) - β_0 σ(c(0))) depends only on c(t); c(20) < c(3) < c(6), so 3 nm cannot be opposite to all of 6, 10 and 20 nm. Thickness-dependent β is not excluded and is not in the paper | — |
| F-02, F-03 | Spin diffusion weights only the regions near the surfaces | no | answered: symmetric weighting (0.5-10 nm) and 0.5-2 nm surface windows keep one sign at 3 and 6 nm | — |
| F-03 | The "dominant region" is where c(z) peaks, which is near the substrate in thick films | no | answered: the peak at 5.3 nm is in the lower half only above 10.6 nm | — |
| F-05 | The abstract claim is broader than Eq. (3): some distortion-induced asymmetry may set the polarity | no | verdict lowered from Contradicted to Unsupported; Critical kept (no narrower form is shown) | p.11, Eq. (5) paragraph is the only support offered; it fails but does not disprove every distortion mechanism |
| F-07 | Thickness does tune the torque polarity, so a narrower form stands, as for F-06 | partly | none; Critical kept. F-06's subject (the reversal) survives without the word strain; F-07's subject is strain-controlled symmetry itself, so thickness dependence is not a narrower form of it | — |
| F-04 | The calculation shows no sign change | yes | none; Major | — |
| F-06, B-02 | "Strained" refers to the steep build-up region of Eq. (3) in the 3 nm film | partly | none; Major. No strain is measured, and p.4 describes strain as accumulating from 3 to 10 nm | — |
| A-02 | Lattice mismatch and the build-up profile give the strain | yes | none; Major | — |
| D-02 | ξ/t does not fall as 1/t | yes | none; Major | — |
| D-05 | Composition gradients grow monotonically with thickness [C-013]; reversing the gradient changes nothing (S5) | yes | none; Major | — |
| D-06 | The control is in S5 | yes | none; Major, the supplement is not available | — |
| D-07 | The disorder remark is descriptive and no conclusion uses it | no | severity lowered to Minor | Abstract and Conclusion attribute the reversal to distortion, not order; the sign change rests on Fig. 3(c), so all conclusions stand |
| D-08 | c and KU fall at 40 nm and no switching occurs (Fig. 1f, 2c) | partly | verdict lowered from Contradicted to Unsupported, confidence to Medium; Major kept | Fig. 1(f) shows c does fall from 20 to 40 nm; no torque is measured at 40 nm (Fig. 3), so suppression is unshown, not disproved |
| D-09 | The sentence is hedged ("suggest") | partly | none; Major, since F-05 builds on it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Replies on top-surface slope and boundary weighting not answered | added | group_F, synthesis | F-02, F-03 | no |
| 2 | SHC extrapolation not stated | stated, with the alternative | group_F, synthesis | F-02 | no |
| 3 | F-05 rated as disproved | Unsupported | group_F, synthesis, claims.json | F-05 | yes |
| 4 | D-08 rated as disproved | Unsupported, Medium confidence | group_D, synthesis, claims.json | D-08 | yes |
| 5 | D-07 severity too high | Minor; moved out of I-3 | group_D, synthesis, claims.json | D-07 | severity only |
| 6 | E-08 confidence High on abstract-only sources | Medium | group_E, synthesis, claims.json | E-08 | confidence only |
| 7 | C-013 access and source wrong | abstract, corrected | citations.json, synthesis | B-01, D-05 | no |
| 8 | C-011 title wrong | corrected | citations.json, ref_33, synthesis | none | no |
| 9 | Weak quotations for C-006, C-010 | replaced | citations.json | E-04, E-08 | no |
| 10 | Two notices had no table entry | C-014, C-015 added | citations.json, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form. The Phase 4 note ref_33 already labels its access as abstract.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (erratum to ref. [26]) and C-015 (correction to ref. [24]), seen as records only. No finding rests on either. The arXiv versions, not the published ones, were read for C-001, C-002, C-003 and C-012. The 1/t comparison the paper cites ref. [33] for stays unchecked.
