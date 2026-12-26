# Methods deep-dive

## Topic 1: Reporting of methods and data

**What the paper does.** Refers to a Methods section (p.4) that is absent. S1–S10 are referred to and not supplied. No data or code statement.

**What standard practice requires.** Instrument settings, sample list, processing steps and data access.

**Assessment.** Gap. PFM mode and drive, electrical instrument, waveform, electrode area, compensation and analysis are all unstated. The review's charge estimates have to assume a waveform.

**Claims affected.** A-04, A-11, B-03, E-05.

**What would close it.** The Methods section, the supplement and the raw current and PFM data.

## Topic 2: PFM imaging

**What the paper does.** Amplitude and phase maps on Au and FLG (Fig. 1). The AFM step heights and the CIPS/IPS contrast are clear, and the IPS areas act as a built-in non-ferroelectric reference.

**What standard practice requires.** Separation of piezoresponse from electrostatic and background signals, and more than loops to establish switching [C-008, C-009].

**Assessment.** Gap. The Au substrate reads a higher amplitude than the thin flake areas, phase scales are far narrower than 180°, and no calibration, off-resonance check or written domain is shown. The IPS reference is not used for background subtraction.

**Claims affected.** A-04, A-05, A-06, A-07.

**What would close it.** Vector PFM signal with the background measured on substrate and IPS removed, drive-amplitude series, and written domains re-imaged over time.

## Topic 3: Domain-width analysis

**What the paper does.** Mean linear intercept; power-law fit to 14 points (Fig. 1i).

**What standard practice requires.** Stated counts and thresholds, standard errors, a stated fit method, and a test against the alternative exponent [C-005].

**Assessment.** Partly sound: the trend is clear and the quoted exponent is reproduced from the plotted points (0.73 ± 0.08 weighted). Gap: error bars are spreads of the order of the values, thickness has a hole from 13 to 33 nm, two substrates are pooled, and the slope within either thickness group is poorly constrained.

**Claims affected.** B-03, B-05, B-07.

**What would close it.** More flakes between 13 and 33 nm on one substrate and a fractal-dimension analysis.

## Topic 4: Electrical polarization measurements

**What the paper does.** P–E and J–E integration and PUND on FLG/CIPS/Au devices. The paper says that its P–E loops include leakage and capacitance.

**What standard practice requires.** Compensation or separation of leakage and capacitance; switched charge that saturates at about 2Ps [C-003].

**Assessment.** Gap, decisive. P–E: rounded loops, Pr above Pmax, Pr ∝ 1/f. J–E: peak charge about 30 to 150 times 2Ps (estimate with an assumed triangular sweep). PUND: dP asymmetric, unsaturated and up to +27 µC/cm²; an undefined "Pr" up to +52 µC/cm². These point to conduction and do not show switched polarization.

**Claims affected.** C-04, C-05, C-08, C-11, C-12, D-02, E-01, E-02, E-04, E-07.

**What would close it.** Leakage-subtracted current transients, electrode area, a paraelectric (IPS or h-BN) control device, PUND with preset and delay series, and a low-temperature repeat that freezes ion motion.

## Topic 5: Consistency between techniques and figures

**What the paper does.** Presents PFM, P–E, J–E and PUND as one account of domain dynamics.

**What standard practice requires.** Values and field scales that agree, on related samples.

**Assessment.** Gap. Field values of Fig. 2d legend and Fig. 2f differ; Fig. 3f plots an undefined Pr, about ten times the dP of Fig. 3e at 60 µs; Fig. 3c does not show the frequency dependence cited for it; composition is given two ways; no measurement images domains under the electrical drive.

**Claims affected.** A-01, D-05, E-02, F-01, F-04.

**What would close it.** One table of devices with thickness, area and drive, and PFM on those devices before and after pulses.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 1 |
| P-2 | Analysis repeatable | departs | Topic 1; claim A-11 |
| P-3 | Uncertainties stated | departs | claims B-04, B-10 |
| P-4 | Calibration described | departs | Topic 2 |
| P-5 | Control where effect absent | not enough detail to tell | claim A-02; Topic 4 |
| P-6 | Alternatives tested | departs | claims C-12, B-07 |
| P-7 | Raw data, processing robustness | not enough detail to tell | Topic 1 |
| P-8 | Independent methods agree | departs | Topic 5 |
| P-9 | Conclusions match results | departs | claims F-01, F-02, F-04 |
| P-10 | Values beyond limits | departs | claims E-02, E-07 |
| P-11 | Samples and values consistent | departs | claims A-01, A-10 |
| P-12 | Numbers recomputable | complies | claims B-04, D-04 |
| P-13 | Figures show what text says | departs | claims A-09, D-05 |
| P-14 | Separate panels, separate data | complies | Fig. 3a and the 21 nm trace of 3c are the same data, as expected for one device; no other repeat seen |
| P-15 | Number of samples stated | departs | claim B-03 |
| P-16 | Scatter and error bars | not enough detail to tell | claim B-03; Topic 3 |
| P-17 | PFM background separated | departs | Topic 2 |
| P-18 | Switching shown by writing | departs | claims A-04, F-02 |
| P-19 | Switching charge separated | departs | Topic 4 |
| P-20 | Exponent tested | departs | claim B-05 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in verification are listed in 07_verification.md.
