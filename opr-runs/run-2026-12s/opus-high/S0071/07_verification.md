# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning behind them)
Web access: yes (arxiv.org, api.crossref.org, api.openalex.org; publisher sites return 403)

## 1. Sources

No source was found to be in error, and none was left unopened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-018 (18 sources).

- `verify_citations.py` matched 15 records. C-005, C-011 and C-015 failed with HTTP 429. Their records (authors, title, venue, volume, pages, year) and abstracts were confirmed by DOI lookup on api.openalex.org, and each recorded quotation appears in the abstract.
- C-009, C-010 and C-014 match on DOI, first author and year. The script could not compare titles because the reference text gives none; the records are the works described.
- Full-text sources behind Major findings were reopened from the local arXiv copies, and the quotations were found:
  - C-003: twisting-mode quote; m*e = 1.26, m*h = 0.61 m0; "relatively flat bands". Its Fig. 2 was re-read: the lowest optical branches at Γ are at ≈ 1.55, 1.6 and 2.45 THz, which supports the "≈ 1.5–2.5 THz" in E-03.
  - C-004: critical density range (0.45–1.8) × 10¹⁸ cm⁻³.
  - C-006: lone-pair displacive quote; 6.4(5) fs IRF; phase −0.05(2)π rad.
  - Also C-007, C-009, C-010, C-012 and C-013 (quotes found; line breaks only).
- Abstract-only sources (C-001, C-002, C-005, C-008, C-011, C-014 to C-018): each recorded quotation supports the narrower statement the review attaches to it. C-002 is used only for the existence of twisting coherent phonons, which its abstract states. The review already marks its frequencies as not read (E-03, Low confidence).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-3: period of the sine fit drawn in Fig. 4a | 0.56 ± 0.02 ps (≈ 1.8 THz) | 0.560 ps (1.79 THz) | Red-pixel least-squares sine fit on the 300 dpi render of p. 10. Axis ticks at x = 514 (0 ps) and 754 (1 ps), so 240 px/ps. Best period 0.560 ps; residual 6.9 against 954 at 0.27 ps | yes |
| E-01: FFT side peaks relative to the maximum (Fig. 4b) | 77 % and 85 % | 78 % and 85 % | Peak heights above the axis: 170/219 and 187/219 px | yes |
| E-04, I-3: t0 uncertainty as a phase at 3.6 THz | ±50° (summary), 52° for 40 fs (block) | ±45° for ±35 fs; 52° for 40 fs | 360° × 0.035 ps × 3.6 THz = 45.4° | no for the summary; corrected to ±45° |
| E-01: Nyquist frequency at a 71 fs step | ≈ 7.0 THz | 7.04 THz | 1/(2 × 0.071 ps) | yes |
| A-02: e–h pairs per cluster | ≈ 1.6 (≈ 1.2 with the DFT cell) | 1.57; 1.22 | 4.1 × 10⁻³ Å⁻³ × (6.57 × 6.62 × 8.80 = 382.7 Å³); × 6.67³ = 296.7 Å³ | yes |
| A-02: ratio to the polaron-saturation density [C-004] | ~2,000–9,000× | 2,278–9,111× | 4.1 × 10²¹ / (1.8 × 10¹⁸ and 0.45 × 10¹⁸) | yes |
| Group B, I-1: energy deposited | 1.05 kJ cm⁻³ | 1.051 kJ cm⁻³ | 4.1 × 10²¹ × (3.1 − 1.5) eV × 1.602 × 10⁻¹⁹ J/eV | yes |
| Group B, I-1: phonon-bath heating | ≈ 470–610 K | 471–607 K | C = 3R × 16 / N_A / V = 1.73 (measured cell) or 2.23 (DFT cell) J cm⁻³ K⁻¹; ΔT = 1051 / C | yes |
| B-07, C-06, I-1: Re electron-only model at Ee = 3.1 eV (Fig. 2c bottom) | "below −8 × 10⁻⁴ at 40–43 eV" | below −8 × 10⁻⁴ only near 40–40.7 eV; ≈ −7 to −2 × 10⁻⁴ over 41–43 eV | Re-read from the 300 dpi crop of p. 5. Hole-only spectra are ≈ 0 to −1 × 10⁻⁴ over 41–43 eV | no; wording corrected; argument unchanged |
| D-07, D-08, I-1: lowest-CB width in Fig. 1c | ≈ 0.4–0.5 eV | ≈ 0.25–0.5 eV | Re-read from the 300 dpi crop of p. 3: 0.45 → 0.65 eV, or → 0.85–0.95 eV if followed through the P–Γ crossing. Top VB −0.72 → −1.1 eV, as stated | in part; range widened; conclusion unchanged |
| C-05, I-1: decrease of the 59.3 eV bleach (Fig. 3d) | −2.5 → −1.4 × 10⁻⁴ (≈ 40 %) | ≈ −2.5 → −1.4 × 10⁻⁴ | Re-read from the 300 dpi crop of p. 7 | yes |

Random sample from the other derived values: the A-02 density ratio, the Nyquist frequency and the Dulong–Petit heat capacity are listed above. All agree.

## 3. Quotations

- `build_claims.py --paper` matched all 49 claim texts: 47 exactly and 2 as words only.
- The two word-only matches were checked by hand against `paper.txt`, and both are verbatim:
  - A-02: the superscript "10^21" is rendered "1021" in the extraction (p. 4, lines 118–119).
  - B-06: the sentence runs across the page break between pp. 6 and 7.
- Quotations from the paper added in this phase were checked against `paper.txt`: "phenomenological state-filling cutoff energies that parameterize the modeled spectral sensitivity to hole and electron occupations" (p. 6) and the SI p. 19 wording.
- The I-1 to I-3 quotations were checked against `paper.txt` and found verbatim and correctly located: "higher energy electrons … element-specific nature of the core-level probe" (SI p. 19), "equivalent to" (p. 9) and "0.8 ± 0.4" (Fig. 3d caption). The Fig. 3d panel itself labels the value "0.8 ± 0.4 ps". Only the caption omits the unit, as Q-17 says.

## 4. Consistency

- `claims.json` was rebuilt by `build_claims.py --write` from the registry and the blocks, before and after the corrections. It reports 0 problems.
- The verdict, severity and confidence of all 49 claims agree between the blocks, Appendix A of the synthesis and `claims.json`. Counts: 15 Supported, 20 Partially Supported, 9 Unsupported, 5 Contradicted; 0 Critical, 16 Major, 14 Minor, 4 Cosmetic. These are unchanged.
- Every Major claim appears in exactly one issue heading of section 3: I-1 (B-07, C-05, C-06, D-02, D-07, D-08), I-2 (D-04, D-06), I-3 (E-01 to E-06) and I-4 (F-01, F-03).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (B-07, C-05, C-06, D-02) | The cutoffs are "phenomenological" parameters of each edge's spectral sensitivity, not carrier energies (p. 6; SI p. 19: they "parameterize the pump-accessible excited carrier manifold rather than directly visualize carrier energies"). So different values at the two edges are not a contradiction. | no | answered with evidence | — The paper's conclusions use the cutoffs as carrier energies: "requires 0.6 eV higher hole cutoff energies on Re sites" for hot holes on Re (p. 9), and "minimal electron thermalization" leading to flat CBs and "Electron Localization" (pp. 7, 9, 11, title). Read either way, the cross-edge inferences do not follow. The caveat is stated, but the conclusions ignore it, so Major stands. Added to C-06 and I-1. |
| I-1 (D-07, D-08) | DFT already shows heavier electrons, and the XUV data agree with it. | yes, in D-07/D-08 (C-003) | none | — The finding is that the XUV data do not independently establish flat CBs. The narrower form survives, so Major. |
| I-2 (D-04, D-06) | The paper says only "equivalent to" transfer (p. 9), meaning the change in hole character that comes with cooling toward a more Se-weighted VBM. | yes, in D-04 (point 6, strongest reading) | none; wording aligned | — The abstract ("identify hot hole transfer from Re to Se atoms") and the title ("Hole Transport") go beyond "equivalent to". A narrower form stands, so Major. The synthesis sentence "with no increase in the Se share" was inconsistent with D-04's strongest reading and was reworded. |
| I-3 (E-01) | The 270 fs value comes from the FFT maximum (Fig. 4b). The drawn fit curve is a plotting error. | yes, in E-01 (FFT peak one bin wide, side peaks 77–85 %) | none | — Contradicted stands: the paper's own Fig. 4a curve has a 0.560 ps period, recomputed here. Even on the FFT reading, the frequency is not established above the side peaks. |
| I-3 (E-03, E-04, E-05) | The cosine phase and the restriction to the positive signal point to a hole-driven DECP, as in Te [C-006]. | yes, in E-04/E-05 | none | — No phase, t0 or IRF is given (p. 10, Fig. 4a). The C-006 precedent measured both. Recomputed: ±35 fs is ±45° at 3.6 THz. The "cluster-tilt" mode identity is in the abstract, so E-03 stays Major. |
| I-4 (F-01, F-03) | The SVD and BSE do separate the contributions. | yes, in I-4 | none | — Separation is shown for holes at both edges only; phonons and BGR are shown at Re only (Supp. Note S3; Fig. 4a). |

Re-rating on the rubric's tests alone gave the same severities for all 16 Major findings. No caveat the paper states is left uncontested by its own conclusions, and none of the 16 leaves every conclusion standing. No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Re electron-only model at Ee = 3.1 eV was said to be below −8 × 10⁻⁴ "at 40–43 eV". It is below −8 only near 40.5 eV and −2 to −7 × 10⁻⁴ over 41–43 eV. | Values restated; noted that the hole spectra are near zero there | group_B.md, group_C.md, 06_synthesis.md | B-07, C-06 (I-1) | no |
| 2 | The paper's own "phenomenological" caveat on the cutoffs was not addressed | Defence answered in C-06 and I-1 | group_C.md, 06_synthesis.md | C-06 (I-1) | no |
| 3 | The lowest-CB width in Fig. 1c was given as ≈ 0.4–0.5 eV. It depends on band tracking: ≈ 0.25–0.5 eV. | Range widened in the group header, D-07, D-08 and I-1 | group_D.md, 06_synthesis.md | D-07, D-08 | no |
| 4 | I-2 said cooling gives the crossing "with no increase in the Se share of the holes", contradicting D-04's strongest reading | Reworded in D-04 (point 2) and I-2 | group_D.md, 06_synthesis.md | D-04 | no |
| 5 | The E-04 summary and I-3 gave ±35 fs as ≈ ±50° at 3.6 THz; it is ±45° | Corrected | group_E.md, 06_synthesis.md | E-04 | no |
| 6 | The synthesis header note and Appendix B described the citation status as pre-Phase 7 | Updated to the final status | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none can remain in use. A search of every phase file found no identifier or citation id outside C-001 to C-018. No stale value from corrections 1, 3, 4 or 5 remains.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ten sources were read as abstracts only: C-001, C-002, C-005, C-008, C-011 and C-014 to C-018. Their limits for the uses made are listed in Appendix C of the synthesis. Most notably, C-002's mode frequencies were not read, and E-03 keeps Low confidence.

`build_claims.py` warnings for A-02 and B-06 (word-only matches) remain. Both were checked by hand in section 3.
