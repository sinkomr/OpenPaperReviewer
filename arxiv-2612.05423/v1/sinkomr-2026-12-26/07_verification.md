# Verification log

Done in a fresh context: yes
Web access: yes

Mechanical checks: `verify_citations.py` found 12 records matching and 1 without an identifier (C-010, a thesis); the C-008 title differs only by markup. `build_claims.py` reports 0 problems. The abstracts behind C-001, C-002, C-008 and C-013 were reopened through OpenAlex and contain the recorded quotations. Other sources rest on the quotation and URL recorded in Phase 4.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Lengle thesis (ref. 24) | none | could not open | none | kept as unverified; no finding rests on it |
| C-011 | Hong et al. 2000 (ref. 29) | metadata | could not open | none | kept as unverified |
| C-012 | Sze and Ng (ref. 26) | metadata | could not open | none | kept as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-013 (10 sources). C-001 is valid for what it is cited for; the verdict drawn from it was changed (section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, C-06 dark current | 1.1 pA | 1.07 pA | 1.6e-19 × 9.66e12 × 22.8 × (2 V / 6e-4 cm) × 9.08e-12 cm² | yes |
| F-02 density limit | about 2e12 cm^-3 | 1.8e12 | 9.66e12 × 0.2 / 1.07 | yes |
| C-01, I-2 hole diffusion length | 0.26 nm (3.7 nm, 120 nm) | 0.26, 3.7, 117 nm | D = 7.69e-11 × 0.02585 = 1.99e-12 cm²/s; sqrt(D / (C n)) at n = 2e20, 1e18, 1e15 | yes |
| I-2 lifetime and ratio | 0.34 ms; 3×10^5 | 0.345 ms; 3.4×10^5 | 1 / (1.45e-17 × 2e20); divided by 1 ns | yes |
| E-01, I-5 rate and density | 5.8e23; 6e14 | 5.8e23; 5.8e14 | C n²; rate × 1 ns | yes |
| I-5, methods Topic 2 electrostatics | 38 pF/m; 190 holes/µm; 2e17 and 5e17 cm^-3 | 37.7; 188; 2.1e17, 5.2e17 | 2πε0 × 2.45 / acosh(317/17); C'V/q; divided by π(17 nm)² | yes (grounded ITO is drawn in Fig. 1a) |
| D-03 electron count | 54; 0.05 | 54; 0.052 | density × π(17 nm)² × 6 µm | yes |
| E-03 mobility ratio | 11.5 orders | 11.47 | log10(22.8 / 7.69e-11) | yes |
| C-04 literature bound (synthesis section 6) | µ ≤ 4e-6 | 3.9e-6 | 1e-7 / 0.02585 | yes |
| E-04 field at x = 1 µm (Fig. 4a) | 7 and 9 kV/cm | 6.5 and 7 kV/cm | pixel slopes of Ec | no, corrected |
| E-04 drift currents | 12 and 3 pA | 11 and 2.3 pA | q µ A n E with n = 5.3e13 and 1.0e13 | no, corrected; conclusion unchanged |
| E-04 diffusion | 0.1 pA | 0.09 pA | q (µkT/q) A × 1e17 cm^-4 | yes |
| C-02, C-03 peak (Fig. 2a) | 1.1 and 1.7 µm; 1.07 and 0.92 V | 1.13 and 1.68 µm; 1.07 and 0.92 V | pixel crossings at 0.57 V | yes |
| C-12 (Fig. 2b dark) | up to 0.27 V | 0.27 at 4 µm, about 0.3 at 4.2 µm | pixel readings | refined to about 0.3 V |
| C-13 (Fig. 2b illuminated, 2 µm) | 0.80 and 0.57 V (0.23 V) | 0.81 and 0.60 V (0.21 V); 0.23 V near 1.8 µm | pixel readings | no, corrected |

## 3. Quotations

All 50 claim texts were matched mechanically: 44 exact and 4 as words only (A-04, C-09, D-04, F-06). C-03 and F-08 were not found by the script (line breaks) and were checked by hand: verbatim. Quoted passages in the synthesis, methods and scrutiny files were also matched; two synthesis fragments under B-04 and F-09 were not verbatim and were corrected.

## 4. Consistency

No mismatch was found on entry. After the changes, verdict, severity and confidence were updated in the blocks and the synthesis table, and `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01, C-09, F-07, F-08 | Initial values and iterations are in the SI; the repeat fit moves by under 0.3%; more conditions are in Fig. S7 | yes, I-1: a repeat from one solution does not test uniqueness, and the SI was not available | none | — |
| C-01, C-02, C-03, F-04 | Coarse parameter scans are in Fig. S3; slow hopping holes and poor overlap explain the values | yes, I-2: none is in the main text and the peak misfit is visible | none | — |
| C-06, F-02, D-01 | Nd,eff is an effective value under illumination; literature doping is about 10^16 | yes, I-3 | none | — |
| C-12, C-13, F-05 | End points, trends and near-drain peak agree | yes, I-4 | none | — |
| E-01, F-06 | These are stated as simulation results; geometry and contacts are in the SI (3D model, p. 14) | partly, I-5 | contact-geometry reply added | — |
| E-04 | Diffusion does carry the difference at the contact plane; the 1D account is called qualitative; the shape is attributed to the source-side concentration | contact-plane point was not conceded | severity lowered to Minor | p. 13, "voltage-dependent electron concentration close to the source contact can qualitatively explain the diode-like shape", and p. 14, "only a qualitative approach": the conclusion survives without the diffusion attribution, and no parameter or headline claim uses it |
| B-05 | Vbi is bracketed at 0.20-0.30 V, its effect is examined in the SI, and the main outputs do not rest on it | no | severity lowered to Minor | p. 8 (the peak depends almost exclusively on C and µh) and p. 10 (only a minor impact on µe and Nd,eff): headline values stand without the assignment |
| D-10 | It is offered only as a possible explanation | no | severity lowered to Minor | p. 11, "can be explained by", and p. 14, "consistent with": low C rests on the fit (C-02, F-04), not on the mechanism |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 was Contradicted on an abstract about InGaAs that is silent on GaAs; that shows missing support, not inconsistency | Verdict Unsupported, confidence Medium; reference verdict "Does not support" | group_D, synthesis, ref_31, claims.json | D-08 | yes |
| 2 | Field and drift-current readings for E-04; contact-plane reply missing | Readings corrected; reply added; Minor | group_E, synthesis, claims.json | E-04 | severity only |
| 3 | B-05 and D-10 rated above what the rubric test supports | Minor | group_B, group_D, synthesis, claims.json | B-05, D-10 | severity only |
| 4 | Fig. 2b differences (C-12, C-13, F-05) | Readings refined | group_C, group_F, 00_extraction, synthesis, claims.json | C-12, C-13, F-05 | no |
| 5 | E-01 drain-end density lacked the obvious reply | Contact-geometry caveat added | group_E, synthesis | E-01 | no |
| 6 | Two fragments quoted from the paper were not verbatim | Quoted exactly | synthesis | B-04, F-09 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (A-03, D-04), C-011 (D-05), C-012 (C-05, D-05). Most confirmed sources were read as abstracts only. No Critical or Major finding rests on an unverified source.
