# Methods

## Topic 1: TDTR on delayered layers

**What the paper does.** Plasma-FIB delayering, Al transducer, 5x and 20x lenses (Figs. 3-6).

**What standard practice requires.** State frequency, spot size, transducer properties, C and an error budget [C-010].

**Assessment.** Sound: delayering gives access to each layer and two spot sizes give overlapping point values. Gap: frequency, spot size, Al thickness and error budget absent.

**Claims affected.** A-02, A-05, A-06, A-07

**What would close it.** A settings table and full sensitivity analysis.

## Topic 2: Heat capacity and composition

**What the paper does.** Cu fraction from SEM and TEM; C from a mixing rule (Fig. 5).

**What standard practice requires.** Measured or justified C [C-010].

**Assessment.** The M5 Cu fraction is reproducible from the figure. Gap: dielectric C (implied 1.66 J/cm^3-K) unstated and identical across layers; a related study reports lower layer C [C-009].

**Claims affected.** A-03, A-04, A-07

**What would close it.** Measure C.

## Topic 3: Effective-medium and empirical fits

**What the paper does.** EMT fit (Fig. 8); empirical formula with B and w0 (Fig. 9).

**What standard practice requires.** Stated model, fewer parameters than data, uncertainties and residuals.

**Assessment.** Gap (B-03, C-02). Reviewer reading of Fig. 9(a) is tabulated below: w from the log axis; κ = 4 x colour-bar value (about ±20%); model = paper equation with B = 2.56e4 nm (reviewer), κ_Cu = 401, κ_die = 0.95, A = 39 nm, w0 = 120 nm, which reproduces the drawn contours. The drawn contour colours match the colour bar only with the ×4 (Phase 7 check).

| w (nm) | f | data κ (W/m-K) | model κ (W/m-K) |
|---|---|---|---|
| 23 | 0.24 | 1.57 | 0.16 |
| 30 | 0.24 | 1.09 | 0.25 |
| 33 | 0.32 | 1.26 | 0.31 |
| 39 | 0.34 | 1.41 | 0.41 |
| 50 | 0.30 | 1.61 | 0.63 |
| 56 | 0.32 | 1.51 | 0.75 |
| 63 | 0.34 | 1.47 | 0.93 |
| 78 | 0.33 | 1.41 | 1.33 |
| 96 | 0.31 | 1.75 | 1.89 |
| 67 | 0.29 | 1.41 | 1.03 |
| 72 | 0.26 | 1.45 | 1.15 |
| 86 | 0.24 | 1.68 | 1.58 |
| 63 | 0.21 | 1.06 | 0.92 |
| 92 | 0.20 | 1 | 1.77 |
| 101 | 0.21 | 1.02 | 2.07 |
| 104 | 0.19 | 0.67 | 2.14 |
| 91 | 0.16 | 1.07 | 1.72 |
| 112 | 0.23 | 0.49 | 2.43 |
| 168 | 0.35 | 1.26 | 4.92 |
| 178 | 0.31 | 1.04 | 5.39 |
| 146 | 0.25 | 1.23 | 3.82 |
| 171 | 0.23 | 1.02 | 4.98 |
| 214 | 0.13 | 2.6 | 6.8 |
| 341 | 0.75 | 14.7 | 17 |
| 1001 | 0.69 | 194 | 93 |
| 1330 | 0.78 | 235 | 135 |
| 2509 | 0.82 | 288 | 235 |
| 10127 | 0.32 | 15.5 | 129 |

**Claims affected.** B-03, C-02 to C-07

**What would close it.** Data table, parity plot, held-out test.

## Topic 4: Mapping and layout reconstruction

**What the paper does.** Figs. 10 and 11.

**What standard practice requires.** Described mapping inversion and co-registered comparison.

**Assessment.** Sound: mapping resolves stripes about 20 µm apart that correspond to layout features. Gap: 5x and 20x levels differ; predicted and measured values are not compared quantitatively (colour readings put M2-M4 predictions between the two lenses).

**Claims affected.** D-01 to D-04

**What would close it.** Residual maps and a repeat with both lenses.

## Topic 5: Finite-element analysis

**What the paper does.** COMSOL comparison of resolutions (Fig. 12).

**What standard practice requires.** Set-up stated, one variable changed at a time, mesh check.

**Assessment.** Gap: κ and heat source co-varied; set-up absent.

**Claims affected.** E-01 to E-03

**What would close it.** Factorial runs with a mesh check.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data table or repository for the fitted values.

**Assessment.** Gap: the headline model cannot be reproduced from the text.

**Claims affected.** C-01, C-02

**What would close it.** Release the dataset and fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties propagated | departs | Topics 1, 3 |
| P-3 | Calibration described | departs | Topic 1 |
| P-4 | Controls and alternatives | departs | A-08, E-02 |
| P-5 | Processing described | departs | Topics 3-5 |
| P-6 | Conclusions match results | departs | E-04, E-06 |
| P-7 | Physical bounds respected | departs | B-02, C-02 |
| P-8 | Text, figures, model agree | departs | C-03, D-03 |
| P-9 | Sample numbers stated | departs | C-01 |
| P-10 | Heat capacity justified | departs | Topic 2 |
| P-11 | Frequency and penetration depth | departs | A-02 |
| P-12 | Sensitivity to all inputs | departs | A-06 |
| P-13 | EMT geometry and parameter count | departs | B-03 |

## Effect on verdicts

No verdict changed.
