# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, without the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Heron et al. 2014 | abstract | error | unsupported | patched: "verified by imaging" removed from C-01, methods Topic 5 and synthesis; the two-step path is supported |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). All 11 records match an identifier lookup (`verify_citations.py`), after years were added to the C-003 and C-008 reference texts and the preprint year to C-004.

Access raised in this phase: C-003 abstract to full text; C-006 abstract to full text (preprint arXiv:1408.2942, which gives the Model 2 parameters the review had said it could not check); C-011 metadata to full text (preprint arXiv:1911.04023, passages). Quotations for C-005 and C-008 were replaced by ones that bear on the use.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09 points (Fig. 2g, 900 dpi) | 0.03, 0.17, 0.22, 0.67, 1.28, 1.30, 1.42 (×10⁻²) | 0.02, 0.17, 0.23, 0.67, 1.28, 1.30, 1.42 | pixel positions against axis ticks | yes |
| B-09 weighted sine fit | A = 0.87, χ² = 52 | A = 0.86, χ² = 56 | re-read error bars; difference is reading precision | yes |
| B-09 added tests | not in review | χ² = 55 with a free phase; 17 and 6 with 0.1 and 0.2 ×10⁻² added in quadrature; domain fraction 0.70 to match the 30° point | A sin φE + B cos φE; (1−2w) = (0.158 − 0.5)/0.866 | added |
| B-08 J_rf | 3.4×10⁹ A/m² | 3.44×10⁹ | 2.26 mA/16 µm × 70/(421×5 + 70×11) nm⁻¹ | yes |
| B-08 I_rf from SI Fig. S2a,b | not in review | about 2.6 mA | √2 × 2 mA × √((959−952.2)/(960−952.2)) | added |
| D-02 current density | 2.1×10⁶ A/cm² | 2.12×10⁶ | 2.8 mA/(12 µm × 11 nm) | yes |
| C-01 leakage change | about 5 % | about 6 % | (3.575 − 3.37)/3.47 | no, corrected |
| A-03 crossing energy | 1.56 meV | 1.56 | 347.295/2 × 0.0090 | yes |
| B-06 efficiencies | 0.046-0.051, 0.045-0.053, 0.010-0.023 | same | ED Figs. 5, 6d; ref. 42 Fig. 3f | yes |
| C-03 loop shifts | +0.06/+0.07, −0.07/−0.09 mT | 0.058/0.070, −0.067/−0.090 | Fig. 3f, 500 dpi | yes |
| D-01 switched levels | ±26 Ω against ±16 Ω | same | Figs. 3d,e, 4c | yes |
| B-12 ratio "σ_z/σ_x = 2 against ξz/ξy ≈ 0.3" | a discrepancy | not a discrepancy | ξy includes the unprojected σ_s part (p6), so the projector ratio does not bound ξz/ξy | no, removed |

## 3. Quotations

All 31 claim texts were compared with the paper. `build_claims.py` with the pdftotext output finds 16 exactly and 2 as words only. The other 13 (A-02, A-06, B-01, B-07, B-08, B-09, B-10, B-12, C-01, C-03, C-04, D-03, E-01) contain mathematical glyphs the extraction drops or words split across lines; each was checked by eye against page images (pp. 4-13 and SI). Three were not verbatim and were corrected: B-09 (superscript z missing), B-10 (subject ξ^y_DL omitted), B-12 (the paper says "measured τ^z_DL", not ξ). The symbols of A-03 and C-02 (words only) agree with the page images. The quotations from pp. 14, 20 and 24 used in blocks were found in the text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was built from the registry and the blocks, and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-12 (Critical) | The spin-wave kernel matches the projector; spectroscopy is stated as future work; splitting could act through dephasing | partly | answered with evidence; wording narrowed to "odd, sign-carrying part"; stays Critical | — (the p14 caveat does not reword the fingerprint claim) |
| E-01 (Critical) | The abstract says "transport evidence", and p14 states its limits | yes | none; summary reworded | — |
| C-06 (Critical) | Model and definitions give reversal of D and of the splitting for 180° reversal at fixed q; p10 words it as expected | no | verdict lowered to Partially Supported, severity to Major | Eqs. 1, 9, 14 (pp20-23), p4, p10: the narrower, theoretical statement stands, so the headline rule gives Major |
| A-02 (Major) | σ_D is odd in δk·q, so the node of the polarization is protected; the abstract claims only the odd dependence | no | severity lowered to Minor | ED Table 1 (p45), Abstract: every headline conclusion stands with "polarization node" in place of "degeneracy" |
| A-03 (Major) | The p-wave assignment rests on the odd polarization texture | partly | severity lowered to Minor | ED Table 1; Eq. 9: the assignment survives as a texture statement |
| B-01 (Major) | "Spin-degenerate channel" means an isotropic one | yes (strongest reading) | none; C-003 now read in full | — |
| B-06 (Major) | No z torque without BiFeO3 (ED Fig. 6e) | yes | none | — |
| B-09 (Major) | Error bars omit device scatter; unequal domain populations shift the phase (Eq. 23, ED Fig. 7) | partly | answered with evidence; confidence lowered to Medium; stays Major | — |
| C-01 (Major) | Ref. 53 and the diode loop support 180° switching | yes | none | — |
| C-03 (Major) | Raw loops show the reversal; the switching sense reverses with the gate and repeats over two gate cycles | no | verdict lowered to Supported | Fig. 3d-f, Fig. 4c-e: the sign reversal and its repeatability are shown; ΔBz repeat statistics are a note |
| C-05 (Major) | The sign change is shown by two methods | partly | stays Major; C-03 removed from blocked-by | — (angular law and 180° reversal still open) |
| D-01 (Major) | Sharp bistable loops with gate-set sense; 16 expected readings at ±2.8 mA | no | verdict lowered to Supported | Fig. 4c-e, p31: the sentence claims deterministic zero-field switching, not complete reversal |

Minor and Contradicted findings also changed: C-04 verdict Contradicted to Partially Supported (Fig. 3f supports detection from about 1.3 mA; a narrower form of "approximately 1 mA" stands). D-02 stays Contradicted, confidence High to Medium (Fig. 4d switches at 2.4-2.8 mA, although the sentence is about Fig. 4c).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three claim texts not verbatim | corrected to the page images | 02, claims.json | B-09, B-10, B-12 | no |
| 2 | Heron said to have verified by imaging | reworded | group_C, 05, 06, citations | C-01 | no |
| 3 | "About 5 %" diode change | about 6 % | 00, group_C, 06 | C-01 | no |
| 4 | "No measured quantity depends on the splitting"; "odd splitting averages out" too broad | limited to parity and sign; dephasing noted | group_B, group_E, 06 | B-12, E-01 | no |
| 5 | Ratio σ_z/σ_x compared with ξz/ξy | removed | group_B | B-12 | no |
| 6 | Mirror argument worded as "σ_z from σ_x" | restated: linear response in the in-plane current gives exactly sin φE | group_B, 06 | B-12 | no |
| 7 | Ref. 61 parameters said to be uncheckable; ref. 31 unopened | both read; confirmed | group_A, 04/ref_61, 04/ref_31, 06, citations | A-02, A-04, A-05, C-06 | no |
| 8 | J area said to be unstated | width is on p28 | 00, group_D | D-02 | no |
| 9 | Defence pass | see section 5 | group_A to group_D, 05, 06, claims.json | A-02, A-03, B-09, C-03, C-04, C-05, C-06, D-01, D-02 | A-02, A-03 severity; C-03, D-01 to Supported; C-04, C-06 to Partially Supported |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. 29's bibliographic record was not checked; no statement of the review rests on it. The Zenodo record remains unread.

Verdicts after verification: 13 Supported, 9 Partially Supported, 6 Unsupported, 3 Contradicted. Severities: 2 Critical, 6 Major, 9 Minor, 1 Cosmetic.
