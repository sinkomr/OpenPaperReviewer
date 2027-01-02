# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records match (`verify_citations.py`; the "title not found" notes on C-001, C-002, C-003 and C-008 come from markup or formula characters in the registry titles). Each recorded quotation was found in the text of the arXiv version the review opened; published versions were not opened. For C-001 (dopant, pressure range, Drude plus smoothed-step fit, assumed [111] distortion) and C-007 (compensation near x = 0.4, inclusion size and fraction, magnetic temperatures, no hysteresis in transport, Cr 1–2 % below x = 0.4) the further statements attributed to them were also checked.

Added to the table so that every source named in the review has an entry: C-009 to C-019. C-009 to C-016: record lookup only, unverified. C-017 (Hu et al.) was opened and not used, marked removed. C-018 and C-019 carry no identifier, were not looked up and are unverified.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, D-03, E-06 | k_F ≈ 0.013 Å^-1 | 0.0127 Å^-1 | (2e·5.3/ħ)^1/2 | yes |
| Same | node separations 0.0015–0.004 Å^-1 | 0.0015, 0.0040, 0.0023 | distances between Table I rows; Fig. 11 axes (±0.002 Å^-1) confirm the unit; Fig. 10B contour radius 0.012–0.024 Å^-1 | yes |
| D-12, I-2 | k_BT 26 meV against 0.1–0.6 meV | 25.9 meV; about 0.2–0.6 meV | Fig. 11A–C at 300 dpi | yes |
| D-03 | μ ≈ 9 m²/Vs, μB ≈ 45 at 5 T | 8.9; 45 | 1/(ρne), ρ = 1e-6 Ωm, n = 7e23 m^-3 | yes |
| C-04, x = 0.40, 4 K | F_z 2.2e-19 against 2.2e-16 | 2.2e-19 (2.3e-19 with ρ_AHE read as 3.55e-8) | 4108·σ/n | yes |
| C-04, x = 0.38, 100 K | ρ_AHE 3.8e-7; F_z 1.0e-18 | ρ_AHE 4.2e-7; F_z 1.1e-18 | Fig. 2B re-read at 600 dpi | corrected |
| C-04, x = 0.29, 50 K (added) | factor "about 1000" for all | F_z about 1e-17 against 2.4e-15, about 200 | σ = 1.6e-8/(3e-6)², n = 5.5e23 | no for x = 0.29; corrected |
| C-04 slopes | n about 1000 times Fig. 5D | about 1000 to 4000 | low-field slopes of Fig. 2B | reworded "1000 times or more" |
| C-04 rescaling | x = 0.38 still 2e-16 | 2e-16; x = 0.29 4.5e-16 against 2.4e-15 | ρ_AHE × 1000 in Eq. S4 | yes; x = 0.29 added |
| A-05 | E_F ≈ 21 meV | 21.2 meV | ħeF/m* | yes |
| D-04 | largest about 66 % | about 66–67 % | Fig. 3F, 100 K | yes |
| D-11 | 180–190 ppm | about 190 ppm | Fig. 4B | yes |
| D-16 | 1300–1400 nm² | 1.4e-15 and 1.3e-15 m² | (h/e)·0.34 and (h/2e)·0.63 | yes |
| E-02, E-03 | 0.27 m²/Vs; 30 meV | 0.267; 29.9 | eτ/m*; 2ħ/τ | yes |
| E-04 | Dingle factor 1e-5 at 1 T, 0.045 at 3.7 T | 1.0e-5; 0.045 | exp(−14.69·0.029·27/B) | yes |

## 3. Quotations

`build_claims.py --paper raw.txt`: 46 of 47 claim texts found exactly; C-03 matched as words only (a page break and symbols) and was checked by hand: correct. Page locations were spot-checked for Critical and Major claims.

Not verbatim or wrong statement about the paper: E-04 and the synthesis said the phase formula γ changes sign between pages 19 and 20. Both pages, rendered at 300 dpi, give γ = 1/2 − Φ_B/2π + δ; the difference was a text-extraction artefact.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table, headline table and blocks agree on verdicts and severities (9 Supported, 20 Partially Supported, 11 Unsupported, 7 Contradicted; 5 Critical, 18 Major, 15 Minor).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Carrier minimum, Hall nonlinearity, negative MR, oscillation phase and DFT agree | yes | none | — |
| B-03 | DFT predicts sequential inversion and the carrier dip follows the window | yes | none | — |
| D-03 | Angle dependence, three probe pairs, DC/AC, and Fig. S4 (B∥J against B⊥J) | yes, except Fig. S4 | answered with evidence | — |
| D-12 | Fig. S4 shows the 285 K dip only for B∥J | no | answered with evidence; summary reworded | — |
| E-06 | Intercepts of ±1/8 repeat across temperature | yes: the Berry phase is assumed, p. 21 | none | — |
| A-05, B-01, G-01 | Low n near inversion; Weyl points found in cells | yes | none | — |
| C-01, C-02 | No hysteresis; two-carrier fit failed (S.II) | yes: no fit shown | none | — |
| C-03 | x = 0.24 is at the window edge | yes: edge then undefined | none | — |
| C-04 | Unit slip on the Hall axes | yes: rescaling does not repair x = 0.38 or 0.29 | none | — |
| C-05 | Trends co-vary in x = 0.26 and 0.38 | yes | none | — |
| D-04, D-10, D-13 | Features are visible in the figures | yes: narrower forms kept | none | — |
| D-06, D-07, D-14 | Angle and contact tests | yes | none | — |
| E-04 | B⊥E oscillations show only in a second derivative, so high-index extrema may be real | partly | block reworded to state this; verdict and severity kept, the signal is not shown | — |
| E-10 | The dip sits where the resistivity parameters predict | yes | none | — |
| F-02, F-03 | Behaviour follows the expected temperature-driven inversion | yes | none | — |

Severities re-rated on the rubric's tests: no change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "About 1000" Berry-curvature discrepancy applied to all three samples | About 200 (x = 0.29) to 1000 (x = 0.38, 0.40); x = 0.38 reading and result updated; slope statement reworded | group_C.md, 06_synthesis.md, 05_methods.md | C-04 | no |
| 2 | Claimed sign change of the γ formula (extraction artefact) | Statement removed | group_E.md, 06_synthesis.md | E-04 | no |
| 3 | E-04 compared B⊥E extrema (Fig. 8A) with the B∥E trace (Fig. 9A) | Stated as B⊥E, damping assumed from B∥E, B⊥E signal not shown | group_E.md, 06_synthesis.md | E-04 | no |
| 4 | Fig. S4 angular comparison at 285 K not weighed | Added, with its limits; D-12 summary reworded | group_D.md, 06_synthesis.md | D-03, D-12 | no |
| 5 | "One cool-down" is not stated by the paper | "No repeat run is reported" | group_D.md, 06_synthesis.md | D-10 | no |
| 6 | Sources named but absent from the citations table | C-009 to C-019 added | citations.json, 06_synthesis.md | D-15, F-03, E-08, E-09, D-03 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the WAL plus B² fit form named in D-15), C-011 and C-018 (F-03, E-09 mentions), C-013 (E-08 valley geometry), C-019 (D-03 alternative as the paper cites it), C-010, C-012, C-014 to C-016 (reference triage only). No Critical severity or Contradicted verdict rests on an unverified source. Not checked: published versions of the sources; raw data (none available).
