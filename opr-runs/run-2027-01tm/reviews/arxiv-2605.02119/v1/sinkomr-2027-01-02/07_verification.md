# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 12 of 12 records match by DOI, first author and year. Quotations of C-001, C-002, C-004, C-006 to C-011 match the text of the copies read in Phase 4; C-003 matches the Crossref abstract, fetched again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhang et al., PRL 122, 206401 (arXiv v5) | full_text | error | other | quotation was spliced, not verbatim; replaced by a verbatim sentence; F-03 unchanged |
| C-012 | Murakami et al., PRB 100, 195103 | none | could not open | - | stays unverified; Phase 4 logged the search; C-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Shoenberg [54] is named in checklist item P-11 only as not opened; no statement rests on it, so it has no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | c 40.64 and 40.27 A, 0.9% | 40.641, 40.272 A, 0.91% | c = 6 x 1.5406 / (2 sin theta) at 2theta 13.06, 13.18 | yes |
| A-03 | stated c give 12.989, 13.013 deg | 12.989, 13.013 deg (0.18% in c) | 2 asin(6 x 1.5406 / 2c) | yes |
| D-05 | RH 0.026-0.031 cm3/C, n 2-2.4e20 | 0.0260, 0.0314; 2.40e20, 1.99e20 | 5.2e-8 Ohm m / 2 T; 4.4e-7 / 14 T; 1/(RH e) | yes |
| B-02, B-05 | C 14% of 4.38; mu_eff 2.25 | 14.5%; 2.250 | 0.125 x 35 = 4.377; sqrt(8 x 0.633) | yes |
| B-04 | C about 0.64 from Fig. 2b | 0.64 | (300 - 11.7)/450 | yes |
| C-02 | Eq. (1): 135 (3,2), 184 (4,3) at 200 K; 41, 58 at 25 K | 135.4, 184.0; 40.7, 57.9 | numerical Debye integral plus Einstein term plus 0.071 T | yes |
| C-03 | residual at 20 K: 9.5, -2 | 9.5, -2.1 | 36.6 - 27.1; 36.6 - 38.7 | yes |
| E-05 | kF 0.347 /nm; n 1.4e18, 1.4e19 | 0.3473; 1.42e18, 1.41e19 (spin-degenerate) | S = 2 pi e F / hbar; k^3/3pi^2; k^2/(2 pi c/3) | yes |
| E-06 | Berry phase 0.85 pi, 0.60 pi (paper) | 0.85, 0.60 | 2 pi (0.3 + 1/8); 2 pi x 0.3 | yes |
| B-06 | 2.6 meV; kT 84 meV | 2.60; 83.8 | 2 x 0.05788 x 2.5 x 9; 0.08617 x 973 | yes |
| B-07 | 1.7 uB/f.u. | 1.67 (S = 5/2); 0.33 (S = 1/2) | one third of layer moment | yes; S = 1/2 case added |
| B-02 (new) | 0.17 uB per MnBi2Te4 mass | 0.166 | 0.09 x 1.5 x 983.3/800.8 | added |

Values read off Figs. 1c, 2d, 2g, 2h, 3e, 4 and 5 were checked again on the rendered pages.

## 3. Quotations

`build_claims.py`: 40 of 40 claim texts found exactly in the paper text. Quotations inside B-06 and G-01 were checked against the text.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | XRD indexes as MnBi2Te4 | yes | none | - |
| A-02 | Nine (00l) reflections match R-3m | yes | shoulder position added | - |
| B-02 | XRD excludes Bi2Te3-type or n=3 phases as the bulk; torque also shows a net moment | no | answered with evidence; candidates narrowed; Critical kept (ground state not shown) | - |
| B-03 | Torque low-field step and the Cp/T slope change are confirmations | no | answered with evidence; Major kept | - |
| B-05 | Defects are offered as an alternative; spin state is not carried to the conclusions | partly | severity lowered Major to Minor | p.9 "Another possibility is that defects change the Mn valence"; abstract and Sec. 3 make no spin-state statement, so every conclusion stands |
| B-06 | The paper itself doubts the low-spin route | partly | verdict Contradicted to Unsupported (no paper datum or opened source contradicts; the energy argument is the reviewer's estimate); severity Major to Minor | p.8-9 "the crysal field splitting does not compete with Hund's coupling"; Sec. 3 has no orbital statement |
| B-07 | With S = 1/2 the full-moment estimate does not apply | no | answered with evidence (0.33, also not 0.65); Major kept, carried into Sec. 3 | - |
| C-02 | nD, nE are a misprint (4,3) | yes | Major kept: C-03 rests on the fit and does not reproduce either way | - |
| C-03 | Cp/T slope change at TC | yes | none | - |
| E-01 | Opposite signs at both symmetry angles; low-field step | partly | step added; Unsupported, Major kept (B-03's torque confirmation leans on it) | - |
| E-02 | Step shows a net moment; a layered compensated state would spin-flop too | no | verdict Contradicted to Unsupported; confidence High to Medium; Major kept | Fig. 4a-c and p.13: torque is compatible with, but does not select, the claim |
| E-04 | FFT and fan give the same frequency | yes | none: both use the same background-subtracted trace | - |
| E-05 | Hall sign is positive; paper asks for detailed topology | yes | none | - |
| E-06 | Both 2D and 3D phases are nontrivial | yes | none: both use the same uncertain intercept | - |
| F-05 | DFT shows FM MnBi2Te4 is a metal with a hole band | partly | answered in F-05; Critical kept | - |
| F-06 | Hall sign differs | yes | none | - |
| G-01, G-02 | Field-grown crystals clearly differ | yes | Critical kept: no control or composition ties the difference to field or phase | - |

Headline flags (A-02, B-02, B-03, E-04, F-05, G-01, G-02) match the abstract, title and conclusions.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said zero-field crystals follow a different recipe, though [28] was not read | says recipe is in [28], not read | group_G, 05_methods, synthesis | G-01 | no |
| 2 | Torque low-field step, present only in field-grown data, was omitted | added | group_B, group_E, synthesis | B-02, B-03, E-01, E-02 | E-02 yes |
| 3 | Mn-doped Bi2Te3 and MnBi8Te13 presented as ready explanations | narrowed: too weak at reported doping; no XRD series | group_B, ref_hor, ref_hu813, 01, synthesis | B-02 | no |
| 4 | E-02 Contradicted overreached | Unsupported, Medium | group_E, synthesis | E-02 | yes |
| 5 | B-06 Contradicted rested on a textbook estimate | Unsupported, Minor | group_B, synthesis | B-06 | yes |
| 6 | B-05 rated Major | Minor | group_B, synthesis | B-05 | severity |
| 7 | 25 T said to match an antiferromagnet field from C-001 | removed; only 3.7, 8.1, 10.9 T compared | group_B, synthesis | B-02, E-02 | no |
| 8 | B-07 omitted the S = 1/2 case | added | group_B, synthesis | B-07 | no |
| 9 | C-005 quotation not verbatim | replaced; status corrected | citations.json, ref_55 | F-03 | no |
| 10 | Garbled sentence in A-04; small wording (C-01, D-07, E-05, F-05) | fixed | group_A, C, D, E, F | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-005 stays in use with the corrected quotation).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Murakami et al.): only C-04, which is Cannot Evaluate. The published versions of sources read on arXiv were not opened; F-03 rests on the preprint of [55].
