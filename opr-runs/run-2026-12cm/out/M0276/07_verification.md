# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Booij and Thoone 1982 | metadata | could not open (recorded in Phase 4; not retried) | — | no verdict rests on it; the relation is derived in the review |
| C-007 | Kim et al. 2021 | none | could not open (not retried) | — | not a basis |
| C-008 | Cheng et al. 2020 | metadata | could not open (not retried) | — | C-10 stays Cannot Evaluate |
| C-009 | Hassan et al. 2022 | metadata | could not open (not retried) | — | background |
| C-010 | Li et al. 2019 | metadata | could not open (not retried) | — | not a basis |
| C-011 | Gao et al. 2018 | metadata | could not open (not retried) | — | not a basis |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-001, C-002 and C-004 were fetched again; the C-003 quotation and limits were matched against the saved full text; C-005 rests on the Phase 4 quotation and no verdict depends on it. The record lookup matched all 11 entries. The source for the load cell describes one laboratory's machine; the manufacturer's pages could not be reached.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | tan δ 0.46 at 10 Hz; crosses 0.5 at 40–50 Hz | 0.47; about 20 Hz | marker centres on an enlarged crop of the embedded 458-ppi figure | no, corrected |
| C-01 | data end 10^12.6 Hz | 10^12.55 | x calibration 59 px per decade | yes |
| C-01 | n ≈ 0.13 above 10^10.7 Hz, tan δ ≈ 0.2 | 0.12, 0.19; with \|E*\| 0.09, 0.14 | E' 10^4.96 to 10^5.16 over 1.65 decades | yes |
| C-01 | n ≈ 0.47 at 10^7–10^9 Hz, about 0.9 | 0.45, 0.87 | E' 10^3.83 to 10^4.67 over 1.85 decades | yes |
| C-02 | n ≈ 0.65 at −20 °C, about 1.6 | 0.64, 1.57 | E' 10^2.60 to 10^3.68 over 1.69 decades | yes |
| C-04 | moduli 150–250 GPa | E' 146, E'' 245 GPa | 10^5.16, 10^5.39 MPa | yes |
| C-04 | E' 7–12 MPa; 20–40 times the tensile modulus | 7–10 MPa; about 20–30 times 0.3–0.4 MPa | Fig. 3a; initial slopes of Figs. 2a, 2e | no, corrected |
| C-05 | about 11 decades; APFG to 10^7 Hz | 11.3 (Fig. 3a), about 13 (Fig. 3b); APFG 11.7 in Fig. 3b | 10^1.3 to 10^12.6; 10^1.35 to 10^14.7; 10^-4 to 10^7.7 | partly, verdict lowered |
| D-07 | 132 J; about 3 J; 27 cm | 132.5 J; 3 J (3.6 J at the text's 600 N); 22–27 cm | mgh; force times 6–6.5 mm; E/F | yes, text's 600 N added |
| B-04 | 10.2 kN; 2.55 kN if diameter | 10.2; 2.55 kN | 90.2 × 113 and × 28.3 | yes |
| B-04 | true stress would give a lower force | it gives a higher force (about 20-fold) | F = σ_true A0/(1−ε) | no, corrected |
| B-06 | 4.2 kN; 25 h | 4.2 kN; 25 h | 37 × 113; 5000 × 18 s | yes |
| C-09 | 3.4 Np/mm; 118 dB | 3.4; 118 dB | ln(1/0.033); 20 log10(e^13.6) | yes |
| D-04 | impulses 0.57 and 0.97 N s; minimum 0.66 and 1.07 | 0.50–0.57 and 0.88–1.00; 0.655 and 1.07 | colour digitisation, without and with baseline correction | yes with baseline correction; wording adjusted |
| D-01 | about 8-fold stress rise | about 5.5-fold | 13 / 2.3 MPa | no, corrected |
| A-02 | water/monomer about 5; initiator 3.6×10⁻⁴ | 5.1; 3.6×10⁻⁴ | 6.54 × 55 / 70.3; 25 / 70300 | yes |

## 3. Quotations

All 34 claim texts were matched by script: 31 exact, 2 as words only (C-03, D-07; dashes), 1 not found (A-04). A-04, C-03 and D-07 agree with the paper's text by eye; the differences are line-break hyphenation and dashes.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the edits. The synthesis table and group summaries were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | End points are rounding; the slope relation is only approximate; extrapolated TTS is customary | partly | answered with evidence: \|E*\| gives the same result, within single isothermal sweeps, slope off by about a factor of 5; end gaps now described as small. Only about 20–100 Hz is above 0.5 in the measured 20 °C window, so no broadband narrower form. Critical kept | — |
| C-02 | The relation is rough near a peak; raw instrument ratio exceeds 3 | yes | none (Unsupported, Medium already reflects this); Critical kept as no passage answers it | — |
| C-04 | The sentence only says curves were constructed | partly | none: moduli of 150–250 GPa cannot be CL-HEN's, whatever the construction | — |
| C-05 | 12 decades exceeds 11; peak is higher | no | verdict lowered to Unsupported; Major kept | Fig. 3b: the curve shows a margin, but only through a range Fig. 3a does not contain |
| D-07 | A stopper caught the weight; photographs (Fig. S14) show no hole; the displacement is derived by the tower | partly | answered: force would persist at a stop; the energy gap stands. Confidence lowered to Medium (photographs unseen). Contradicted and Critical kept | — |
| A-02 | Low-water synthesis without crosslinker gives entanglements; tensile behaviour differs | yes | none: all three share the water/monomer ratio | — |
| B-04 | Radius is a typo for diameter, or another load cell | yes | wrong true-stress alternative removed; Unsupported, Major kept | — |
| B-06 | The paper itself reports the fall to about 80% | no | severity Major to Minor; load range is carried by B-04 | Results p. 9–10, Fig. 2i: the fall is stated; recovery over 5,000 cycles survives |
| C-09 | Identical acquisition settings, so gain cancels in the ratio | no | severity Major to Minor | Methods, Acoustic attenuation ("identical excitation and acquisition conditions"), Fig. 3h: the ratio and strong attenuation stand; uncertainty is a caveat |
| D-01 | Equilibrium may be in Fig. S8 | partly | S8 noted; Major kept | — |
| D-09 | A 1 mm gel weighs about the same as the heaviest polyurea–Kevlar target (128.8 m/s) | partly | answered: projectile and fixture differ; added to block | — |
| E-01, E-02 | Recovery and low hysteresis are measured | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 0.5 crossing read too high; end gaps overweighted | about 20 Hz; consistency check stated as the main ground | group_C, synthesis | C-01 | no |
| 2 | Low-rate modulus range and ratio | 7–10 MPa, 20–30 times | group_C, synthesis | C-04 | no |
| 3 | Bandwidth comparison overstated | 11.3 and 13 decades; APFG 11–12 | group_C, synthesis, ref_13 | C-05 | yes: Contradicted to Unsupported |
| 4 | True-stress remark had the wrong sign | replaced | group_B, synthesis | B-04 | no |
| 5 | Stated limitation rated Major | Minor | group_B, synthesis | B-06 | no (severity) |
| 6 | Attenuation finding over-rated; equal settings not credited | Minor | group_C, synthesis | C-09 | no (severity) |
| 7 | Energy-balance defences incomplete; confidence High | 600 N, stopper argument added; Medium | group_D, synthesis | D-07 | no (confidence) |
| 8 | 8-fold rise | 5.5-fold | group_D | D-01 | no |
| 9 | Areal density defence missing | added | group_D, synthesis | D-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the approximation behind checklist item P-8; derived independently), C-007 to C-011 (background, C-10 Cannot Evaluate, and the alignment notes on the spectral and entanglement references). No Contradicted verdict or Critical severity rests on any outside source. The manufacturer's load-cell rating for the testing machine is also unconfirmed.
