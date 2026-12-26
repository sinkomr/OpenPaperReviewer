# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open. All 11 records matched in the lookup (four titles with math markup compared by eye).

Valid: C-001 to C-011 (11 sources). The statements attributed to them were compared with the downloaded arXiv texts; published versions were not opened. Notes from the comparison, none of which makes a source an error:

- C-001 (Ni et al.): the electron-valley statement, the focus of the model on holes and the weaker electron tunnelling are as reported. The review's "several electron-side branches" was made precise (three PL branches, one in reflectance).
- C-003, C-004, C-002 (Robert, Froehlicher, Lezama): each says what the review attributes to it.
- C-005 (Back et al.): polarization, density, field and enhancement are as reported; the text does not use the word "singlet" (note added to ref_54).
- C-006: the lookup shows a corrigendum, which phases 1 and 4 had recorded as "none found". It corrects band labels only; noted.
- C-007: the quotation fails a plain text match because a formula interrupts the line; read by hand.
- C-011: quotation replaced by one that carries the 14 meV value. The source says theory overestimates by a factor of two, the paper says about three.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | spin splitting 1.21 meV | 1.213 meV | 2 x 2.62 x 57.88 ueV/T x 4 T | yes |
| D-04 | non-interacting P 0.063; enhancement about 16 | 0.063; 16 | 0.62 x 2.09e14 = 1.30e14 /(eV cm^2); x 1.213e-3 eV / 2.5e12; 2.5e12/1.30e14 = 19.2 meV | yes |
| D-07 | -9.04, -3.72, -6.4 | -9.04, -3.72, -6.38 | -2(4.48+0.04); -2(4.48-2.62); -2(4.48-1.29) | yes |
| D-08 | rise 2.0-2.7 meV (0 to 8 T) | 1.9-2.7 | Supp. Fig. 2 read at 400 dpi: 8.05-6.1 and 6.45-3.75 | yes |
| D-08 | Zeeman -1.2 meV; unexplained 3-4 meV; DFT/estimate 4-6 | -1.22; 3.2-3.9; 4.3-5.7 | (-9+3.72) x 0.05788 x 8/2; 34/8, 34/6 | yes |
| D-03, D-06 (Supp. Fig. 3) | means -0.26, -0.40, -0.20, 0.00, +0.01; g -9.1, -8.8, -8.5, -7.4, -7.5 | means -0.30, -0.43, -0.27, -0.04, +0.01; g -9.0, -8.6, -8.2, -7.7, -7.6 | peak positions from the vector curves in the PDF; split / (4 T x muB) | within reading error; values replaced |
| D-06 (Fig. 4e) | -8.5 to -9.7 over 2.9-7e12 | about -8 to -9.5 from 3.5e12 | crop at 400 dpi; the panel starts at 3.5e12 | no; corrected |
| C-04 | HB shifts about 30% less than HT | 28% | 2.58 meV per 1e12 (HT) - 0.71 = 1.87 | yes |
| A-05 | 1.63e12 cm^-2/V | 1.632e12 | 2 x 8.854e-12 x 3.1 / (1.602e-19 x 21e-9) | yes |
| B-04 | g = -4.0 | -4.04 | -1.87 / (8 x 0.05788) | yes |

The dispersive-Lorentzian refits added to D-03 (windows +-3 to +-8 meV, linear or quadratic background) are this review's own and not the authors' procedure in detail.

## 3. Quotations

All 31 claim texts were compared with two text extractions. 30 match the raw-order extraction. D-03 is split only by a page number. The five flagged by build_claims.py (B-01, C-02, D-02, D-03, E-04) are hyphenation, symbol or page-break artefacts; all are verbatim.

## 4. Consistency

claims.json was rebuilt from the blocks; the synthesis table was compared with it mechanically after the edits. No differences remain.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | "Direct bandgap" means the optical gap | no | answered with evidence: p. 3 uses the electronic reading | — |
| A-04 | Field selection rules and g-factors fit K-valley states | no | answered in the block | — |
| C-02 | Density sweeps at three D (Figs. 1e-g) and the change at second-layer filling show the minority layer's role | partly | answered; confidence High to Medium | — |
| C-03 | HT needs both layers; a shift alone cannot give two branches; field selection rules match | no | alternative narrowed to one bound electron; reply answered | — |
| D-04 | HB in one helicity only (Fig. 4b) shows the sea is polarized | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 6 and Fig. 4b: HB, which in the model needs opposite-spin electrons, is absent in sigma-; the arguments that use polarization survive with "strongly" for "fully", and D-05 keeps its own finding |
| D-05 | Strong polarization plus no blueshift at any density disfavours a second pair | partly | verdict Unsupported to Partially Supported; block on D-04 removed; severity stays Major | — |
| D-07 | The claim is only numerical consistency | no | severity Major to Minor | p. 7, Fig. 4d: the match holds at 5e12; the HT assignment rests on the gate, layer and helicity data of pp. 4-6, so a caveat suffices |
| D-08 | Called a rough estimate, taken at high field | no | answered in the block | — |
| E-01 | Interlayer tunnelling is forbidden at K and D polarizes the carriers | yes, in the block | none | — |
| E-02 | Two new branches and the twisted control | yes, in the block and C-03 | none | — |
| E-03 | Symmetry allows the coupling away from K | yes | none; size is still not shown | — |
| E-04 | The 8 degree device removes interlayer coupling | yes | none | — |
| E-05 | Field control of the spectrum is demonstrated | yes | none | — |
| E-06 | Note added distinguishes the concurrent study | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 ignored the HB helicity evidence | added; narrower form stated | group_D, synthesis, 05 | D-04 | yes (verdict and severity) |
| 2 | D-05 rested on D-04 as not shown | rewritten | group_D, synthesis | D-05 | yes (verdict) |
| 3 | D-07 rated Major for a consistency statement | Minor | group_D, synthesis | D-07 | severity |
| 4 | "Ten-body and eight-body" analogies attributed to C-009 | six- and eight-body | group_D | D-05 | no |
| 5 | Fig. 4e range; "temperatures" offered as a cause (both data sets 3.2 K) | corrected; Supp. Fig. 3 values from vector curves | group_D, synthesis | D-03, D-06 | no |
| 6 | Interlayer redshift located on p. 3; it is on p. 2 | corrected | group_B, group_C | B-03, C-03 | no |
| 7 | B-03 said the difference from Ni et al. was mostly naming | narrowed | group_B | B-03 | no |
| 8 | Defence replies missing | added | groups A, C, D; synthesis | A-01, A-04, C-02, C-03, D-07, D-08 | confidence of C-02 |
| 9 | Corrigendum on C-006 not recorded; C-005, C-011 notes incomplete | noted | ref_43, ref_54, ref_61, ref_63, citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the review's sources. The paper's reference [50] is unpublished; E-03 is Cannot Evaluate for that reason.
