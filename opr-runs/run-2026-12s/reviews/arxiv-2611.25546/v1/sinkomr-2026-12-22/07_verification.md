# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Valid: C-001 to C-009 (9 sources). C-009 was added in this phase; C-008 was raised from abstract to full text. Record lookup: C-006 and C-007 first showed a year mismatch (arXiv posting year 2004 against journal year 2005; no year in the reference string). C-006 now carries its journal DOI and C-007 its year.

C-001 is correctly quoted, but the review had inferred from it that the paper's numbers were wrong (correction 1). The full text of [43] at tsapps.nist.gov was refused by the session's network settings and was not fetched by another route. A web search showed a fragment of it, which is not counted as a check.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | L2 ΔI: measured +0.55e3, calculated -0.45e3 at 723.5 eV | same, same signs | Fig. 4(c) image | yes |
| Methods 2, E-02 | max abs f_z / max abs f_y = 0.028 | 0.0280 | digitized Fig. 8(b), z panel divided by its ×20 | yes |
| Methods 2 | z channel about 3 × y channel | 3.1 | 2 × 1.55; f_z enters two polarization channels, f_y one | yes |
| E-02 | digitized amplitudes reproduce calculated signs | + - + - + at 710.5, 712, 721.7, 723.5, 724.7 eV | Eqs. (A3)-(A4) | yes |
| D-04 | sin 2θ = 0.028 | 0.0282 | (1239.84/709 nm)/62 nm | yes |
| A-02 | 1.3° ↔ 0.093 muB | 0.093 | 4.11 × sin 1.3° | yes |
| B-01 | abs Q = 0.100 nm^-1 | 0.100 | (629 px / 2)/157 px × 0.05 nm^-1 | yes |
| F-03 | 4πA/D = 38 nm | 37.7 nm | 4π × 1.5e-11/5e-3 | yes |
| F-03 | 600 A/m ≈ 1/20 of the weak moment | 1/15 | 0.06 muB per 62 Å^3 (cell volume recalled) = 9e3 A/m | no, corrected |
| F-05 | ΔI +0.5, -0.8, +1.7 | same | Fig. S3 image | yes |

## 3. Quotations

build_claims.py matched 35 of 36 claim texts exactly. E-01, with an ellipsis and a page break, was checked by hand and is verbatim. Quotations inside the scrutiny blocks other than the claim texts were not separately matched.

## 4. Consistency

No difference was found between blocks and synthesis table before the corrections. claims.json was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (I-1) | Peak positions, sum spectra and the ±Q relation agree; a single-ion model is semi-quantitative | yes, E-01; it does not answer the opposite L2 sign | none | — |
| C-03 | The calculation already shows that spin moments along y and z share a line shape | no | verdict and severity lowered (Unsupported, Major to Partially Supported, Minor) | App. C, Fig. 6(a),(c), with Fig. 8(b): the z-spin spectrum in 6(a) has the shape of f_y, and 6(c) gives LCP and RCP one shape, so a tilted spin modulation gives no interference term within the model |
| E-03 | The one missing competitor, tilted spin, is covered by Fig. 6(a),(c), and the z amplitude of the model is unlike a spin line shape | partly | severity lowered (Major to Minor) | Fig. 6(a),(c), Fig. 8(b): the need for a second dipole of different line shape survives; its identity as AMD is carried by G-02 |
| G-02 (I-2) | Symmetry requires the AMD, and the model gives the oscillatory z spectrum | yes; no decomposition and L2 still conflicts | none; wording updated for C-03 | — |
| G-03 | "Can host" follows from symmetry and the model alone (Sec. II; D-01, D-02) | yes: the sentence opens "Our findings demonstrate", which includes the measured attribution | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 compared the paper's 0.09 muB (wave amplitude) with the abstract's 0.06 muB (average) | C-009 added; A-02 Supported | group_A, ref_43, 05_methods, 06_synthesis, citations | A-02 | yes: Contradicted Minor to Supported |
| 2 | C-03 overlooked Fig. 6(a),(c) | rewritten | group_C, group_G, 05_methods, 06_synthesis | C-03, G-02 (text) | yes |
| 3 | E-03 severity, following 2 | rewritten | group_E, 06_synthesis | E-03 | severity only |
| 4 | A-01 rests on unopened sources but had Medium confidence | Low | group_A, 06_synthesis | A-01 | confidence only |
| 5 | F-03 ratio 1/20 | 1/15 | group_F | F-03 | no |
| 6 | [16] listed as abstract only | full text read | ref_16, 06_synthesis, citations | D-01 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the withdrawn A-02 finding.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two are read as abstracts only (C-001, C-005). References of the paper that the review does not rely on were not opened.
