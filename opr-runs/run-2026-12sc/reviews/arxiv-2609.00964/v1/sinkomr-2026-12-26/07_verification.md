# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error or could not be opened. Valid: C-001 to C-013 (13 sources).

- Records: `verify_citations.py` returned "matches" for all 13. For C-011 the title was not found by the script in the reference string because the record carries markup; authors and year agree and the titles agree by eye.
- Quotations: the recorded quotation of C-001 to C-008 and C-010 to C-013 was matched mechanically against the copy downloaded in this run; C-009's was matched against the OpenAlex abstract, fetched again.
- Sources under Critical and Major findings (C-001, C-002, C-005, C-007, C-008) were opened again at the passages used. C-003, C-004 and C-006 were checked by search.
- Refs. [68], [72], [73], [75], [76] and background references are the paper's own, were not opened, and are not relied on: Eq. (31) is tested as the paper prints it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, I-1: slope from Eq. (31), λ0 = 58, 195, 258, 387, 460 nm | 0.067, 0.76, 1.3, 3.0, 4.2 per K | 0.067, 0.76, 1.33, 2.99, 4.23 | 2 ln2 μ0 e² λ0² (n/d) (vF/vΔ) kB / (π ħ²), vF/vΔ = 2.6/0.0023, n/d = 1e9 m⁻¹ | yes |
| D-07: ratio to 0.07 per K | 11 to 60 | 11 to 60 | 0.76/0.069, 4.23/0.069 | yes |
| D-01, D-04: exponent | 1.26 (1.02-1.52) | 1.27 (1.01-1.54) | 33 points re-extracted by colour from a 600 dpi crop of Fig. 4d, c0 + c1 T^n | yes |
| D-01: straight-line slope | -6.6e-4 per K | -6.63e-4 per K | same points | yes |
| D-06: inset slope | 0.069 per K | 0.069 (end points); 0.066 (fit) | (1.000-0.982)/0.26 K; 100 x 6.63e-4 | yes |
| D-03, I-3: Lk0 and predicted frequency | 25 pH, 5.03 GHz, about -30 pH to match | 25.7 pH, 5.032 GHz, 5.137 GHz at -30 pH | l = vp/4f_ref = 5.61 mm; Lk0 = l Z0/(100 vp); tan(βl) = Z0/(ωLk - 1/ωCe) | yes |
| B-05, C-04, §4: frequencies A-D | 6.70, 5.72, 5.17, 5.08 GHz; Z0 = 42, 25, 21, 39 Ω | 6.70, 5.72, 5.17, 5.08; 42, 25, 21, 39 | same equation with Lk = 0 | yes |
| B-04 | 6.4, 5.8, 6.4, 7.8 mF/m² | 6.39, 5.78, 6.40, 7.78 | Ce / series area | yes |
| D-05: data/model at 0.4 K | 100 | about 330 | 0.4 / [sqrt(2πΔ/kT) exp(-Δ/kT)], Δ/k = 3.48 K | no; corrected |
| D-04: window over Tc | 0.07 | 0.06 | 0.26 K / 4.5 K | no; corrected |
| C-05 | 1.49 meV | 1.488 meV | 24 cm⁻¹ / 2 / 8.066 | yes |

The values of Δf/f0 above 0.3 K in Fig. 4c were not re-read.

## 3. Quotations

`build_claims.py` found 32 of 36 claim texts exactly in the text extraction. The other four (A-02, A-03, A-04, E-04) were checked by hand on the pages: verbatim and correctly located (two-column interruptions). Quoted phrases in the scrutiny blocks, synthesis and methods notes were matched mechanically; those not found were those same claim texts, a source quotation (matched in C-002) and one wording proposed by the review ("a niobium film"). The F-01 claim text begins at "such measurements"; its referent is the sentence's first half, "The superconducting gap structure is commonly probed via electrodynamic response".

## 4. Consistency

`claims.json` is built from the registry and the blocks. The first build read the citation ids of D-07's Basis line as Blocked-by entries, because an empty "Blocked by:" line preceded it; the empty lines were removed (correction 5). Synthesis Appendix A was edited for F-01; `validate_review.py` checks agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | "Resolving" refers to resolving the temperature dependence (p. 2); p. 6 says the data are consistent with anisotropic or nodal contributions and only constrain the gap | yes: the title names the gap structure, and the abstract and conclusion present a nodal reading | none | — |
| F-01 (was Critical) | "Such measurements" means the commonly used bulk probes; the paper itself says resonator circuits are widely used for kinetic inductance | partly; the review conceded the narrower form but kept Contradicted and Critical | verdict and severity lowered to Partially Supported, Major, confidence Medium | p. 1, introduction: flakes "restrict the applicability of conventional bulk probes"; p. 1: hybrid circuits "have been widely developed to investigate kinetic inductance". A narrower form stands, so the rubric's headline rule gives Major, not Critical |
| B-06 | Device D shows no TLS-type upshift; lower Q may come from larger flake participation | yes | none | — |
| D-03 | Eqs. 23-30 give the procedure and the shape does not depend on the constant | yes | none | — |
| D-04 | The near-linear shift is seen directly and repeats in a second sweep; the reference is flat | yes (D-02, Topic 4) | none | — |
| D-07 | SM VIII.3 calls the estimate an analogy, not a precise determination; p. 6 also says only "consistent with the overall experimental range" | yes: the caveat does not cover a factor of ten from the lower bound resting on a calculated λ0 | none | — |
| E-01 | "Consistent with" is weak wording; a node on a band of small weight could give a small slope | yes | none | — |
| E-03 | The data plainly differ from an isotropic gap and the text says "suggests" | yes: the open point is whether the shift is intrinsic | none | — |
| F-02 | The claim is a platform for probing response, not for calibrated superfluid density | yes: the narrower form is stated | none | — |
| D-06 (Contradicted, Minor) | A line forced through ns = 1 at T = 0 can give a slope near 0.04 | no | answered with evidence; verdict kept | Fig. 4d inset: that line does not follow the plotted points |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 rated Contradicted and Critical although a narrower form stands in the paper's own introduction | Partially Supported, Major, Medium | group_F.md, 06_synthesis.md, ref_16.md, claims.json | F-01 | yes |
| 2 | D-05 data/model ratio at 0.4 K given as 100 | about 300 | group_D.md | D-05 | no |
| 3 | D-04 window given as 0.07 Tc | 0.06 Tc | group_D.md | D-04 | no |
| 4 | All listed bulk studies described as finding anisotropic gaps with no sign change | "anisotropic or two-gap"; sign-change evidence attributed to C-003 | group_E.md, 06_synthesis.md | E-01 | no |
| 5 | Empty "Blocked by" lines broke the claims build | removed | group_B.md, group_D.md | B-06, D-03, D-07 | no |
| 6 | D-06 did not address how 0.04 might arise | alternative fit added | group_D.md | D-06 | no |
| 7 | Citation verification marked partial with all 13 sources confirmed | all | 06_synthesis.md, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use in error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in `citations.json`. Numeric penetration-depth values of C-006 (ref. [50]) were not checked; no finding rests on them.
