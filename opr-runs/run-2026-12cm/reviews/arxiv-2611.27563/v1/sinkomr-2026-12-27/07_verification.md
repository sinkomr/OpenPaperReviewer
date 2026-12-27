# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Harper 1912 | metadata | could not open | | keep as unverified; F-03 stays Cannot Evaluate |
| C-006 | Zenodo dataset 24037401 | none | could not open | | keep as unverified; doi.org still returns 404 on 2026-12-27 |
| C-010 | Rodriguez et al. 1994 | metadata | could not open | | keep as unverified; checklist and methods only |
| C-011 | Mora & Boudaoud correction | metadata | could not open | | added in this phase (it was cited in Phase 1); record only |

Valid: C-001, C-003, C-004, C-005, C-007, C-008, C-009 (7 sources). Records: the script lookup matched every identifier except C-006; the C-004 and C-005 titles are shortened in the table and were compared by hand. Quotations: C-001, C-003, C-007 and C-009 were matched in the preprint copies; C-004, C-005 (Europe PMC) and C-008 (OpenAlex) against abstracts fetched in this phase. C-003 is the only outside source behind a Major finding (F-02) and supports the analogy it is used for.

## 2. Numbers

The Δg values were checked independently: Fig. 2(c) rendered at 600 dpi and read by pixel position, and the Fig. S2 curves parsed from a fresh SVG export with a new script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, Fig. 2(c) at dashed line | about 0.045 | 0.045 (inset), 0.046 (gp − gc) | line at ξ = 0.230; gp 0.198, gc 0.151 | yes |
| A-04, Fig. S2 at dashed line | 0.047 ± 0.020 | 0.0472 ± 0.0203 | per colony 0.037, 0.047, 0.086, 0.028, 0.041, 0.045 at ξ = 0.238 | yes |
| A-04, end of common range | 0.065 ± 0.025 at ξ = 0.38 | 0.0654 ± 0.0254 at ξ = 0.384 | same curves | yes |
| A-04, size needed for 0.065 | Lc ≈ 52 µm | 52.2 µm | 46.7/1.238 × 1.384 | yes |
| E-03 | Γc = (2.6 ± 1.1) × 10⁻³ | (2.58 ± 1.11) × 10⁻³ | Δg/(2 × 9.16) | yes |
| E-03, Lc ± 3.6 µm | 1.7 to 3.1 × 10⁻³ | 1.73 to 3.12 × 10⁻³ | Δg 0.032 and 0.057 | yes |
| E-04 | factor about 7.4 | 7.3 to 7.4 | 5.4 × 3.5/2.6 | yes |
| E-05 | h ≈ 0.36 H ± 0.08 | 0.36 H ± 0.08 | 0.42 × √(0.047/0.065); relative error 0.020/0.047/2 | yes |
| E-01 | q ≈ 0.135 at ε = 0.1 | 0.135 | Eq. (7), line fits over ξ 0.1–0.38 | yes |
| C-01 | P2 = 73.4 ± 8.6 % | 73.4 ± 8.6 % | six values of Fig. S4 | yes |
| B-02 | mean 0.52, SD 0.044 | 0.524, 0.044 | from the six listed exponents (refit not repeated) | yes |

The finite-element values in D-02 to D-05 equal the paper's own and support no Critical or Major finding; they were not recomputed.

## 3. Quotations

All 27 claim texts were matched against the text extraction: 22 exact, 1 (D-01) as words only, 4 not found (E-04, E-05, F-05, F-06). E-04, E-05, F-05, F-06 and D-01 were compared by hand with the layout text: the differences are hyphenation, superscripts and an ellipsis; each is verbatim and located as stated. The other quotations in A-04 and D-06 are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was compared with it by script after the edits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Δg = 0.065 is measured from each colony's L0, as the Theory text says, not from L* as plotted | no | answered in part; confidence High → Medium; severity stays Major | — (the value is stated at the dashed line of Fig. 2(c), where Eq. (2) defines Δg from L*) |
| A-04 | SM II C evaluates fitted curves, not raw ones | no | answered with evidence: line fits give about 0.044 at the line | — |
| D-06 | Δgc was computed from L0 data that are not plotted, so the statement is right | partly | alternative added; verdict and severity unchanged (Medium already) | — |
| E-03 | 2.6 × 10⁻³ lies within the quoted 3.5 ± 1.5 | no | stated in block and I-1; severity stays Major (headline claim, central value moves by about a quarter, about 1.5 standard errors, and the reference is unsettled); confidence High → Medium | — |
| E-05 | 0.36 H lies within 0.42 ± 0.10, and h below H/2 still holds | partly | stated in I-1; severity stays Major (headline claim supported only in narrower form) | — |
| F-02 | p.4 calls the matrix explanation only possible and proposes a test | yes, in I-3 | none: the abstract and the closing discussion state the ECM link without that caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The L0-referencing reading of 0.065 was not addressed | added as an alternative; confidence lowered | group_A, group_D, group_E, 06_synthesis | A-04, D-06, E-03, E-04 | no |
| 2 | A-04 argued from Fig. 3(c) that a 0.065 threshold gives zero amplitude; this does not separate the readings when each curve is evaluated at Lc | sentence removed | group_A | A-04 | no |
| 3 | The dashed lines of Fig. 2(c) (ξ = 0.230) and Fig. S2 (0.238) were treated as one | both stated | group_A | A-04 | no |
| 4 | "computed from the wrong point on a graph" asserted a cause not shown | plain-language sentence reworded | 06_synthesis | A-04 | no |
| 5 | Correction notice on reference [10] had no citation entry | C-011 added | citations.json, 06_synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (F-03, Cannot Evaluate); C-006 (that the dataset is not available, F-07, which rests on the failed DOI lookups); C-010 (the standard cited for the growth reference state in Methods topic 2; D-06 rests on the paper itself); C-011 (the existence of a correction notice; nothing rests on it).
