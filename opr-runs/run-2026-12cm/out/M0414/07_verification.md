# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source checked has an error. Not opened (record only): C-013 to C-017, added in this phase. They are refs 26, 33, 32, 29 and 30, which E-03 and D-01 mention by title only.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 to C-017 | paper's refs 26, 33, 32, 29, 30 | metadata | could not open (not attempted beyond the record) | none | listed as unverified; no Critical or Major finding rests on them |

Valid: C-001 to C-012 (12 sources). The record lookup matched all 12 DOIs; the title mismatches it noted for C-001 and C-009 are markup in the record or reference format. Records for C-013 to C-017 were confirmed against the paper's list by the Phase 1 lookup.

Reopened here because Major findings rest on them: C-001 (saved preprint text, Eqs. 3 and 4), C-003 and C-009 (abstracts, OpenAlex), C-008 (abstract, Europe PMC; quotation extended to cover "laminated").

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Table 3 refit, MoS2 | 1.19 ± 0.32, r^2 0.88; WF 0.53 ± 0.15, 0.86 | 1.185 ± 0.315, 0.876; 0.531 ± 0.152, 0.859 | least squares on the four rows | yes |
| Table 3 refit, WSe2 | 1.22 ± 0.98, 0.44; WF 0.84 ± 0.11, 0.97 | 1.224 ± 0.981, 0.438; 0.844 ± 0.111, 0.966 | as above | yes |
| Slope without Bi | 0.51 (MoS2), -0.54 (WSe2) | 0.509, -0.543 | three-point fit | yes |
| Parameter-free miss (added) | eWF 0.13, 0.31; WF 0.41, 0.52 eV | same | rms of (WF or eWF) - chi - SBH, chi = 4.2, 3.5 | new |
| Unit slope, free offset (added) | eWF 0.11, 0.31; WF 0.27, 0.10 eV | same | rms of the above about its mean | new |
| D-05 Au shift | 0.12 of 0.42 eV | same | 0.89 - 0.77; 1.19 - 0.77 | yes |
| D-05 rms with and without vacancies (added) | 0.28 eV both | 0.282, 0.275 | STS minus same-cell DFT for Au, Pd, Pt | new |
| D-03 Pt defect level | 0.40 eV | 0.40 | 0.95 - 0.55, Fig. 5b | yes |
| D-04, Fig. S6 | Pd, Pt 4.50-4.51 at zero; Au 4.25 to 4.49 | same | figure re-read | yes |
| E-02, Fig. 6a | eWF 4.4 to 4.8, SBH 0.2 to 0.7 eV | same | figure re-read, 2.5 to 1.6 A | yes |
| C-05, Fig. S4 | MoS2 core levels follow the barriers | only in part | Mo 3d5/2: Au 229.25, Pd 228.85, Pt 228.80, Bi 229.47 eV; shifts from Bi 0.22, 0.62, 0.67 against barrier steps 0.57, 0.76, 0.69 | no; corrected |
| E-05 | -4.6%, +5.4% | same | 0.704/0.738, 0.778/0.738 | yes |
| B-02 (random) | about 0.5 eV | 0.45 V | 1e17 m^-2 x e x 2.5 A / eps0 | yes |
| A-04 (random) | text values are the Pd row | same | Table 1: Pd 5.01, 4.80, 4.47 | yes |

## 3. Quotations

All 38 claim texts were matched mechanically: 29 exact, 6 as words only (A-02, B-03, B-04, C-08, C-09, E-02), 3 not found (B-05, C-04, F-02). All nine were compared by hand with the paper's text. Each is verbatim apart from line-break hyphenation, page numbers, superscript reference marks and subscript spacing.

## 4. Consistency

No mismatch was found before the changes below. `claims.json` was rebuilt from the registry and the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Schottky-Mott fixes slope 1 and intercept -chi; on that test eWF is closer than WF for both materials | no | verdict lowered to Partially Supported; severity lowered to Major | p. 6, ΦSBH + χ = WM/2D with χ values, and Table 3. A narrower statement stands (closer to the unit-slope line, clearly for MoS2). It does not stand for the WSe2 trend; p. 5 allows a constant offset, and with one free WF does better there |
| D-05 (Critical) | Au and Pd, with XPS and STM vacancy signatures, deviate most; the paper says "a main cause" and lists others | no | verdict lowered from Contradicted to Unsupported; severity stays Critical | Figs. 4d, 5a, S5 and p. 10 show a correlation, so the data do not contradict the claim; they do not establish it |
| D-04 (Major) | The values do converge, and Au rises from 4.25 to 4.49 eV | partly | verdict lowered from Contradicted to Unsupported; severity stays Major | Fig. S6: the stated convergence is there; the inference to pinning is not shown when Pd and Pt start there |
| C-02 | Dropping Au, Pd or Pt leaves the slope at 1.25-1.29 | yes, in its block | none; noted that the paper prints 1.12 and the refit gives 1.19 | — |
| C-05 | "largely affirm"; MoS2 within about 0.2 eV | yes | none; core-level statement corrected | — |
| C-06 | The DFT relation is rigorous | yes | none | — |
| C-07 | Four barriers within 0.21 eV of eWF - 4.2 eV | yes | none | — |
| B-05 | Lennard-Jones balance sets the separation, which sets the dipole (p. 7, p. 11) | yes, strongest reading | none | — |
| E-02 | Pd/MoS2 has a plateau; no headline depends on this | first part yes | none; wording on Pd made precise. Kept Major as a stated result on the pinning limit that must be narrowed | — |
| E-07 | Edge eWF 5.4 eV is close to the Pd film WF 5.3 eV | no | answered in the block and synthesis; verdict and severity kept | — |
| F-03 | p. 2 credits an "effective" work function to ref. 5 | no | answered in the block and synthesis; kept, since p. 3 presents the definition as introduced here | — |
| F-04 | DFT tables work as a lookup | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 tested only fitted lines and ignored the parameter-free comparison | Added both unit-slope tests; rewrote synthesis summary and main problem | group_C, synthesis | C-04, C-06, F-04 (wording) | C-04: Contradicted, Critical, High to Partially Supported, Major, Medium |
| 2 | D-05 and D-04 stronger than the evidence | Added the authors' correlation; relabelled | group_D, synthesis | D-04, D-05 | both Contradicted, High to Unsupported, Medium |
| 3 | Fig. S4 MoS2 core levels said to follow the barriers for all metals | Au misses by 0.35 eV | group_C, 05_methods, synthesis | C-05 | no |
| 4 | Pd/MoS2 flat range not located | Stated as around the optimum distance | group_E, synthesis | E-02 | no |
| 5 | Authors' replies missing for E-07 and F-03; C-001 form of the barrier equation compressed | Added | group_E, group_F, synthesis | E-07, F-03 | no |
| 6 | Refs 26, 29, 30, 32, 33 mentioned without citation entries | Added as unverified | citations.json, synthesis | D-01, E-03 | no |
| 7 | C-008 quotation did not cover "laminated" | Extended | citations.json | C-05, F-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 and C-014 (E-03, that refs 26 and 33 concern film-thickness effects); C-015 (D-01, that ref. 32 concerns natural MoS2); C-016 and C-017 (D-01, refs on interface chemistry). No verdict depends on them.
