# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Bao et al., part II (2020) | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-011 | Gounko (2017) | metadata | could not open | none | stays unverified; E-03 rests on the paper's Fig. 5 |
| C-012 | della Ventura et al. (2025), ref. 36 | metadata | could not open (not opened) | none | added to the table, unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). Quotations and the statements that carry Major or Contradicted findings were checked against the copies fetched in this run. The record lookup matched every record with a DOI or arXiv id, C-012 included (C-009 has neither). C-005 is valid, but its recorded quotation did not bear on the statement; it was replaced (correction 8).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, D-05: nine-cell inflow | 44-442 g/s | 44-441 g/s | choked N2, 100 kPa, 300 K: 229 kg m⁻² s⁻¹ × L_A × π(0.035 m)² | yes |
| A-02: inflow against experiment | "lower-flux regime" | per bore area 11-115 against 36 kg m⁻² s⁻¹ | 0.0183 / (π × 0.0127²) = 36 | no: ranges overlap (correction 1) |
| D-05: threshold fraction | 2.3 %, 0.23 % | 2.26 %, 0.23 % | 1 / 44, 1 / 442 | yes |
| A-07: effect of 2.5 mm on V_w/A_i | factor 2 | 2.01 | (30.4² − 25.4²) / (28.0² − 25.4²) | yes |
| B-05: crossings, Fig. 2c and 2d | agree within 2 ms; S5−S6 60 and 41 ms | same | re-read at 600 dpi: blue 0, 0.152, 0.418, 0.455, 0.474, 0.535 s | yes |
| C-04: frost volume | 5.3, 11.0 cm³; 0.83 m² | 5.29, 10.95 cm³; 0.827 m² | Fig. 3c curve re-digitized and integrated over the TESLA half-cell profile | yes |
| C-04: density bound | 0.65 g/cm³ | 0.65 | 0.177 kg/s × 40 ms = 7.1 g; 7.1 / 10.95 | yes |
| D-04: fit | −4 to +9 %; R² 0.9992; b = −1.22, a = 5.0 | −3.6 to +9.3 %; 0.99924; −1.22, 5.05 | least squares on the six values the review read | yes |
| D-05: local exponents | 1.03-1.38 | 1.03-1.38 | successive log ratios | yes |
| D-06: mass supplied by t_trav | 8.5 to 5.4 g | 8.5 to 5.4 g | 0.177 × (L_A/0.2) × t_trav | yes |
| E-04: ranges and steps | 40.2-41.75 cm; about 0.14 cm | same | Fig. 5e,f at 500 dpi | yes |
| C-01, E-01: front past exit at 30 ms | yes | no: about 1.32 m, exit 1.34 m | Fig. 4a marker; exit 0.3 + 9 × 0.1154 | no (correction 7) |

## 3. Quotations

All 35 claim texts were run through the claim check: 31 exact. B-05, B-06, C-02 and D-04 were not found in the two-column text. Against a raw-order extraction B-05, B-06 and C-02 match. D-04 and A-06 differ only in the layout of formulas and were compared with the page by eye. The paper quotation in B-02 matches, and the quotation from [C-007] in B-04 and its reference file is verbatim.

## 4. Consistency

Before the changes below, no difference was found between blocks, synthesis and `claims.json`. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Validation is in two stages with h fixed; per bore area the inflow matches the experiment | partly; the flux comparison was misleading | answered with evidence; verdict and severity kept (multicell, shocks and frost untested) | — |
| A-07 | 2.5 mm is a misprint | yes | none: the paper gives no outer diameter to settle it | — |
| B-05 | A legend or caption slip; either way both series keep the order and agree to about 30 ms | partly | severity lowered Major → Minor; headline flag set to no | p. 4, Fig. 2d and inset: both series show S4, S6, S5 and lie within about 30 ms, so the comparison survives a correction |
| C-04 | The frost is porous; gas sink and frost growth use the same flux | no | severity lowered Major → Minor | p. 2, S_m = −ṁ_c/δ_grid and ∂δ_SN/∂t = ṁ_c/ρ_SN: deposited mass equals gas removed by construction, ρ_SN sets only thickness |
| D-01 | So thin a gas exerts little drag on particles | no | answered in the block; kept, since no estimate is given | — |
| D-03 | Fig. 4a shows strong condensation; the uniform tube is smooth | no | answered with evidence; kept, since the share of each cause in the plateaus is not shown | — |
| D-05 | "Robust" means across breach sizes, which were varied tenfold | yes | none: threshold, h and mesh are untested | — |
| D-07 | Discussion offers a means of assessing the window in realistic geometries | yes | none | — |
| E-03 | The disk stays at the first iris over a tenfold range of L_A, unlike a free jet | no | claim split; verdict raised to Supported | Fig. 5c,e: x_MD stays within 40.2-41.75 cm for all six L_A |
| E-04 | The linear trends are plainly in Fig. 5e,f | partly | none: range limited to 0.8-1.5 m and L_A-dependent scatter | — |

Re-rating on the rubric's tests: B-05 and C-04 call for a correction or a missing value after which the conclusions stand (Minor). A-02, A-07, D-01, D-03, D-05, D-07 and E-04 stay Major.

B-05 headline flag: the abstract's validation statement is registered as A-02; B-05 is the body sentence reporting one of its comparisons, as B-02 is.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Nine-cell runs called a much higher-flux regime than the experiment; per bore area the ranges overlap | Restated as differences in geometry, total flow and time scale | group_A, 05_methods, ref_25, synthesis | A-02, D-07 | no |
| 2 | B-05 rated Major for a figure-labelling fault | Minor, headline no; moved to minor points; Fig. 1d colour convention noted | group_B, registry, synthesis | B-05 | severity Major → Minor |
| 3 | C-04 rated Major without weighing that the equations tie frost to the gas sink | Minor; frost removed from the summary's main weakness | group_C, synthesis | C-04 | severity Major → Minor |
| 4 | E-03 said a fixed disk was expected anyway, overlooking the threefold change of rupture diameter | E-03 narrowed to the confinement statement; tracking judged in E-04 | registry, group_E, synthesis | E-03, E-04 | E-03 Partially Supported/Major → Supported |
| 5 | A-07 said 2.5 mm equals the difference of the diameters (it is 2.6 mm) | "Twice the wall thickness" | group_A | A-07 | no |
| 6 | Methods topic 1 attributed a sensor-response requirement to [C-009] | Citation limited to repeat runs and uncertainty | 05_methods | B-01, B-03 | no |
| 7 | Front said to be past the exit at 30 ms | It leaves between 30 and 40 ms | group_C, group_E | C-01, E-01 | no |
| 8 | Quotation recorded for C-005 did not support the use | Replaced with the passage on He II slowing | citations.json, ref_24 | A-05 | no |
| 9 | Ref. 36 missing from the table and said to be unreadable though not opened | Added as C-012, unverified; wording fixed | citations.json, group_F, synthesis | F-03 | no |
| 10 | The scaling law's D_i is ambiguous (25.4 mm tube against 70 mm bore) and this was not said | Added to D-07 and the minor points | group_D, synthesis | D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 16, thermal model; A-04 and A-06 rest on other sources and algebra), C-011 (ref. 35, confined Mach disks; no verdict), C-012 (ref. 36, elastic wave speed; F-03 rests on the paper's front speed and reviewer knowledge of sound speeds in metals).
