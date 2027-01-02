# Methods deep-dive

## Topic 1: Strain-gauge magnetostriction and thermal strain

**What the paper does.** Strain gauge in a PPMS (p. 4); isotherms λ(H) (Fig. 3a) and temperature sweeps at fixed field (Fig. 4a).

**What standard practice requires.** Compensation of gauge apparent strain and magnetoresistance, a stated gauge factor and axis, both sweep directions (unverified judgement).

**Assessment.** Gap. The isothermal steps are large and clean, which is a strength. None of the calibration items is given, and the temperature sweeps differ from the isotherms. Estimate from Fig. 4a minus the 100 K reference (±30 ppm): 40 kOe minus 0 Oe is about +200 ppm at 250 K (λ = 118), +80 at 300 K (λ = 57), -110 at 320 K (λ = -32), and -370 at 350 K (no isotherm). The 10 kOe minus 0 Oe difference at 250 K is about +60 ppm where λ(10 kOe) is about 2.

**Claims affected.** C-01, C-04, E-03.

**What would close it.** Reference-gauge or dilatometer data; isothermal and isofield paths from one mounting shown to close; strain loops.

## Topic 2: Numerical derivative

**What the paper does.** Fig. 3d plots dλ/dH; no procedure is given.

**What standard practice requires.** The derivative must integrate back to the data; units stated.

**Assessment.** Gap, decisive. The plotted values are about ten times the slopes and the integrals about nine to ten times the steps of Fig. 3a (claim D-01).

**Claims affected.** D-01, D-02, D-03, D-04, G-02.

**What would close it.** Recompute with 1 ppm/kOe = 10 ppm/T.

## Topic 3: Magnetometry and transport, and critical-field extraction

**What the paper does.** MPMS M(T), M(H); PPMS MR; Fig. 3c.

**What standard practice requires.** One extraction rule, stated; demagnetization and thermometry considered.

**Assessment.** The magnetization and MR data are clear and consistent with published behaviour [C-001, C-002]. Gap in extraction: rule unstated, and step fields differ by up to 6 kOe at 240 K between the Fig. 3d peak and the MR step (Fig. 3c's own values agree within about 3 kOe). Transport geometry (current direction, contacts) is not given.

**Claims affected.** C-07.

**What would close it.** All three probes on one crystal with one rule.

## Topic 4: Raman

**What the paper does.** Temperature series 300-320 K; fits of one mode (Fig. 4b-d).

**What standard practice requires.** Fit model, calibration, laser heating check, errors smaller than the claimed feature (unverified judgement).

**Assessment.** Gap. Errors (0.13-0.37 cm^-1; 2-3 cm^-1 in width) exceed the features; a line fits both data sets within the bars (χ² 0.8 and 1.65 for 7 degrees of freedom); a break in the energy is at most a marginal hint on the scatter alone. Two spectra are shown but not fitted in (c), (d).

**Claims affected.** F-02, F-03, F-04, F-05.

**What would close it.** Longer integration, wider range, heating and cooling.

## Topic 5: Sample characterization

**What the paper does.** XRD, EDS, SAED, STEM (Fig. 1).

**Assessment.** Sound for phase and orientation. Gap: composition without uncertainty; number and dimensions of crystals per measurement not given.

**Claims affected.** A-02.

**What would close it.** Sample table.

## Topic 6: Data and reporting

**What the paper does.** No data or code statement; no repeats or uncertainties outside Fig. 4c,d. Fig. 3 caption describes a schematic and an order of panels that do not match the figure; the MR panel is not described. The text cites Fig. 3(a) for the thermal expansion, which is Fig. 4(a).

**Assessment.** Gap.

**Claims affected.** D-01, B-04.

**What would close it.** Deposit raw λ(H), M(H), R(H) files; correct captions and callouts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis steps described | departs | Topics 2, 3, 4 |
| P-3 | Uncertainties and calibration | departs | Topics 1, 5 |
| P-4 | Controls for strain | departs | Topic 1 |
| P-5 | Alternative explanations | not enough detail to tell | claims C-03, C-07 |
| P-6 | Evidence for tier-3 claims | departs | claims D-01, D-04, G-02 |
| P-7 | Internal consistency | departs | Topics 2, 3, 6 |
| P-8 | Sample numbers and repeats | departs | Topic 5 |
| P-9 | Scatter supports features | departs | Topic 4 |
| P-10 | Values beyond benchmarks | departs | claim D-01 |
| P-11 | Gauge compensation | not enough detail to tell | Topic 1 |
| P-12 | Both sweep directions | departs | claim G-02 |
| P-13 | Integral returns the step | departs | Topic 2 |
| P-14 | Matched critical fields | departs | Topic 3 |
| P-15 | Raman fit and heating | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
