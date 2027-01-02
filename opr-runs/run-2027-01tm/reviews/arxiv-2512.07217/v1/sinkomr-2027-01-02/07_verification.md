# Verification log

Done in a fresh context: yes (same model as the other phases, separate context)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Li et al., Nature 625, 494 (2024), the paper's Ref. [31] | abstract | error | unsupported | Phase 1 said from the title that it was not an STS method paper; the abstract reports valley-resolved STS of tWSe2. Statement corrected in 01 and the synthesis |

Valid: C-001 to C-008 and C-010 (9 sources). C-005 to C-008, C-009 and C-010 were added in this phase: the review made statements about them and they had no entry. The journal version of the reviewed paper (doi:10.1103/1jks-ld4b) is a version of the paper, not a source, and has no entry.

Open sources: C-001 read again (PubMed Central page for the text; arXiv:2311.12776v3 Figs. 2 and 4 viewed). C-002, C-003, C-004 read in the downloaded preprints; the recorded quotations and the statements attached to them were found. The wording "report no reversal above" (C-003) was narrowed to "report no zero-field Chern insulator of either sign above".

Record lookup: 10 of 10 match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, I-2: periods in Fig. 2e | 12.7, 14.3, 14.5 nm | 12.6, 14.1, 14.6 nm | FFT of the embedded image (independent of the autocorrelation used before) | yes |
| Same: twist angles | 1.48, 1.31, 1.30° | 1.49, 1.34, 1.29° | θ = 2 asin(0.328 / 2D) | yes |
| A-02: periods in Fig. 2c, 2d | 14.2–16.2; 14.3–15.6 nm | 14.6–16.6; 14.8–15.7 nm | FFT | within 0.5 nm; stated uncertainty widened from ±0.4 to ±0.5 nm |
| A-02: Fig. 2b segments | horizontal 17.1 to 11.5 nm; 1.10–1.64°; area 1.16–1.42° | 17.2 to 11.6 nm; 1.10–1.63°; area 1.16–1.41° | FFT per segment; area-equivalent D = √(2A/√3) | yes (1.42 changed to 1.41) |
| New in A-02, C-01, I-2: Fig. 2e cell area | not stated | D = 13.7 nm, 1.37° | as above; drawn cell gives 13.8 nm | added |
| D-01: thermal width | 23.5 meV; about 24 meV | 23.5; 24 | 3.5 × 0.08617 × 78; quadrature with the modulation | yes |
| D-01: calculated bandwidth and spacing | 2.5 meV; within about 12 meV | same | read from C-001 Fig. 2c, 1.25° | yes |
| C-001 Chern numbers and top-layer sites | −1, 0, +1 at 1.25, 1.54, 1.70°; XM, MM, MX | same | C-001 Figs. 2c and 4 (γ point) | yes; at 1.54° the second band is at MX, now noted |
| B-05, B-06: Fig. 3a–c profiles | XM/MX/MM values | same within 0.03 a.u. | figure read again | yes |
| B-06: normalized MX, Ext. Fig. 9 | 0.63 at 1.48° | 0.49, 0.66, 1.0, 0.63 | figure read | yes |
| B-02 and synthesis: K–Γ separation | 0.25–0.30 V | 0.23–0.28 V | 1.50 − 1.27 to 1.50 − 1.22 | no; corrected |
| B-01: Γ modulation | 0.14, 0.19 V | same | 1.64 − 1.50; 1.71 − 1.52 | yes |
| B-04, B-10: peak ratios | 2/3; 2.2 and 1.5 | 0.67; 2.2, 1.5 | 1.10/1.65; 2.17/1.0 | yes |

## 3. Quotations

All 27 claim texts were matched against the paper's text by `build_claims.py`: 27 exact, none unmatched.

## 4. Consistency

`claims.json` was built from the registry and blocks; 0 problems and 0 warnings. The synthesis table was updated for the three changed verdicts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | The result is presented as agreement with theory; MX above XM at 1.48° shows a flipped pseudospin | partly | answered with evidence (C-001 puts the two top bands at MM and MX where C = 0); blocked-by removed, since the claim does not fail only because of B-05 and C-01 | — |
| D-03, F-03 (Critical) | Theory [6] explains both materials through polarization | yes | none | — |
| F-02 (Critical) | A graded sample samples angle continuously | yes | none | — |
| A-02 (Major) | Variation is attributed to residual strain and quoted with ± | yes | answered with evidence (cell area) | — |
| A-03 (Major) | The continuous gradient lets the sites be followed (p. 4) | no | answered in the block and I-3 | — |
| B-05 (Major) | Four angles and the Ext. Fig. 9 trend show the change | yes | none | — |
| B-06 (Major) | Enhancement is relative to XM; currents differ | partly | answered with evidence (normalized MX also falls from 1.42° to 1.48°) | — |
| B-08 (Major) | The contrast is largest at the uppermost peak of each set and holds over a wide window | no | verdict raised to Supported, severity removed | Ext. Figs. 4a, 6a, 8a: XM − MX is largest near −1.26 and −1.22 V (XM peaks) and MX − XM near −1.27 V (MM peak); the inversion holds above −1.29 V, over at least 0.1 V |
| C-01 (Major) | "~1.42°" is bracketed by 1.25° and 1.48° | yes | none | — |
| D-02 (Major) | Only the z-component is said to be tracked (p. 4) | no | answered in the block and I-5; the abstract still claims the texture, so Major stands | — |
| D-04 (Major) | The pattern visibly moves between regions | yes | none | — |
| B-04 (Major) | MX and XM are C2x partners that swap layers, so a top-surface difference implies opposite layer weight | no | verdict Unsupported → Partially Supported; severity Major → Minor | p. 4: the layer-dependent configuration "protected by time-reversal symmetry T and C₂x symmetry"; with p. 5 (Γ states show no MX/XM difference) the relative layer weight stands, and no conclusion uses the dipole direction beyond it |
| E-03 (Major) | An MM-centred state is also symmetric between MX and XM | no | answered: the paper places the weight in MX and XM, and its 1.42° data have MM as the minimum | — |

E-02 (Minor) was also re-judged: the sentence reports what the abstract of [6] states and does not say "topmost". Partially Supported → Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 said no uppermost peak exists for the contrast to be largest at | Contrast is largest near the MM peak at 1.48° | group_B, synthesis | B-08 | Partially Supported/Major → Supported/none |
| 2 | B-04 did not weigh the symmetry argument | Rewritten | group_B, synthesis | B-04 | Unsupported/Major → Partially Supported/Minor |
| 3 | E-02 judged a narrower reading than the sentence | Rewritten | group_E, synthesis, ref_6 | E-02 | Partially Supported/Minor → Supported/none |
| 4 | Ref. [31] described from its title | Corrected from abstract | 01, synthesis | none | no |
| 5 | K–Γ separation range | 0.23–0.28 V | group_B, synthesis | B-02 | no |
| 6 | Period reading uncertainty | ±0.5 nm | 00, group_A, synthesis | A-02 | no |
| 7 | Authors' replies missing | Added with answers | group_A, B, D, E, synthesis | A-03, B-06, D-01, D-02, E-03 | no |
| 8 | D-01 listed blocked-by although it fails on its own | Removed | group_D | D-01 | no |
| 9 | Sources without citation entries | C-005 to C-010 added | citations.json, synthesis | E-01, references | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 to C-010 were read as abstracts only; C-002, C-003 and C-004 as preprints without their supplements.
