# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened among C-001 to C-008. C-009 was not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Saint-James and de Gennes 1963 | metadata | could not open (record only) | — | kept as unverified; marked "not opened" in the synthesis |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records looked up by DOI: 9 of 9 match after adding the year to C-006. Recorded quotations were found in the downloaded arXiv texts (C-003 and C-005 needed a non-layout extraction). The statements attached to C-001 to C-005 were spot-checked against the same texts. C-002 has a registered correction whose content was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | 4.29 | 4.29 | 3.9/0.91 | yes |
| F-01 | anisotropy 1.31, ξ 10.7 nm, d 28 nm | 1.31, 10.7, 28.2 | 3.8/2.9; ξ=[Φ0/(2π·2.9)]^½; d=√12Φ0/(2π·3.8·ξ) | yes |
| F-02 | exponents 1.07–1.23 | 1.07–1.21 (8–50 mA); local slope about 1.5 above 35 mA at 7.91 K | colour-pixel fit of Fig. 7c, 300 dpi | yes, note added |
| D-05 | 12.0, 30 nm; parent 22, 37 nm | 11.96, 30.3; 21.7, 37.0 | uniaxial GL | yes |
| D-07 | 358, 258 nm; ratio 1.1 | 358, 258; 1.08 | λ²=Φ0(lnκ+0.5)/(4πHc1) | yes |
| C-02 | 0.042, 0.15 J/mol K | 0.0417, 0.147 | 1.43γTc | yes |
| C-04 | excess entropy +0.017 J/mol K (3.0–4.1 K) | about 0.017 | trapezoids on the Fig. 3b inset | yes |
| A-05 | Δc 0.15 Å | 0.146 Å | 11.49×(sin15.55°/sin15.35° − 1) | yes |
| C-05 | 2.67; 0.76 | 2.67; 0.76 | 0.038/(γ·3.95) | yes |
| C-06 | −0.073 emu/g; N 0.07, 0.47 | −0.073; 0.076, 0.475 | density 10.9 g/cm³ | yes |
| D-04 | 7.6 T | 7.6 T | 1.86×4.1 | yes |

## 3. Quotations

All 38 claim texts were matched against a plain-text extraction: 33 exact, 1 as words only (D-04), 4 not found (B-01, F-03, F-04, F-06). The five were checked by hand against the paper text and are verbatim apart from line breaks and the superscript asterisk of T*c.

## 4. Consistency

F-02 was a headline claim judged Contradicted with severity Major, against the rubric's headline rule, although its block said a narrower form stands. It is now Partially Supported, Major. claims.json was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | p.22 calls the ratios qualitative and proposes b<0, which allows surface nucleation above bulk Tc | caveat yes (Critical stands because abstract and p.26 quote 4.3 without it); b<0 no | answered with evidence | — |
| F-03 | A surface layer shunted by normal bulk need not give zero resistance | partly (F-05) | answered with evidence | — |
| F-04 | The Tinkham cusp is a standard 2D diagnostic | partly | answered; confidence High to Medium; severity kept | — |
| F-05 | Parent control, magnetization and angular data together point to a surface state | yes (I-1) | none | — |
| F-06 | Pb dependence is shown by the parent control | yes: narrower form kept at Major | none | — |
| F-01 | The plotted points follow the red curve | yes | none | — |
| F-02 | The curves are visibly curved, so "nonlinear" holds | partly | verdict Contradicted to Partially Supported; severity Major | Fig. 7c: the narrower statement is mild nonlinearity |
| E-03 | Resistance stays below normal beyond bulk Hc2 | yes | none | — |
| B-03 | p.10 reports several crystals and batches | yes: data not available | none | — |
| B-04 | "Weak" is relative to the in-plane drop | yes (27% against 35%) | evidence added (contact geometry) | — |
| B-05 | ρcc finite shows weak interlayer coupling | yes | answered with evidence (non-local contacts) | — |
| C-02 | Non-bulk character also rests on magnetization | yes | severity Major to Minor | Sec. 2.4, p.13 (Fig. 4): the non-bulk conclusion stands without Cp |
| C-04 | γ is not used by any conclusion | no | severity Major to Minor | Sec. 3, pp.25–26, and Fig. 4: bulk transition near 4 K stands without γ |
| D-05 | Qualitative statements about ξ and anisotropy are unaffected | yes in "Strongest reading" | severity Major to Minor | Eqs. (8), (13), pp.19–20: anisotropy 2.5 and the reduction of both ξ against the parent survive; Sec. 3 does not use ξ |
| D-07 | Not used in abstract or conclusion; p.20 asks for direct λ measurements | partly | none: the 2.7-fold enhancement and the p.20 inference from it do not survive | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 verdict broke the headline rule | Partially Supported; wording "mildly curved" | group_F, synthesis, claims.json | F-02, F-04 (blocked-by now F-03 only) | yes (F-02) |
| 2 | C-02, C-04, D-05 rated Major although every conclusion stands | Minor; synthesis sections merged and renumbered | group_C, group_D, synthesis | C-02, C-04, D-05 | no |
| 3 | ρcc contact geometry not described: as drawn, voltage pads are away from the current path | Added | group_B, synthesis, 05_methods | B-04, B-05 | no |
| 4 | "Cannot exist at twice Tc" ignored the b<0 case | Narrowed to conventional surface superconductivity | group_E, synthesis | E-02 | no |
| 5 | Pb–Bi Hc2 given as 2–4 T; source values are 1.85–3.9 T | 1.9–3.9 T | group_E, group_F, synthesis | E-02, F-05 | no |
| 6 | [31] described as cited for Bi2212 on p.8 too | Only p.13 | group_F, 04_references/ref_31, synthesis | F-08 | no |
| 7 | F-04 confidence High on a judgement experts could weigh differently | Medium | group_F, synthesis | F-04 | no |
| 8 | C-006 reference lacked a year | Added (2019) | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the synthesis note that the original 1.695 paper is not cited; no verdict depends on it). Textbook relations (Tinkham, anisotropic GL, Halperin–Nelson, entropy balance) were not checked against an opened source.
