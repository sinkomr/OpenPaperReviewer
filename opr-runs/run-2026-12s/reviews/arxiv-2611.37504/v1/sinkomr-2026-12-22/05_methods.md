# Methods deep-dive

## Topic 1: What the posted file contains

**What the paper does.** Posts a file headed "Supporting Information" whose displayed equations are blank (pp. 1–8). No main text.

**What standard practice requires.** A preprint carries its main results and a legible derivation.

**Assessment.** Gap. Spectra, enhancement, mapping, controls and the derivation cannot be checked.

**Claims affected.** A-02, B-01, B-02, C-02, C-05, C-06, D-10, E-02.

**What would close it.** A replacement version with the main article and rendered equations.

## Topic 2: Raman power series

**What the paper does.** Nine powers, one value each, no error bars, no replicates stated (Fig. S1a).

**What standard practice requires.** Controls for heating and photochemistry of the protein itself [C-006], and spectra with marker assignments [C-007].

**Assessment.** The SI describes this dataset as one with greater scatter (p. 6); the main text may hold others. Gap. No spectra, no time series, no return to low power, no temperature estimate, no statement of spot size or integration time. The direction of the ratio change agrees with the marker assignments, which is sound.

**Claims affected.** C-01, C-03, C-04, E-01.

**What would close it.** Replicated up-and-down power cycles with spectra, plus solution and silicon-free controls at matched irradiance.

## Topic 3: Fitting and linearisation

**What the paper does.** Fits a saturating model and a Michaelis–Menten form, then re-plots the data in reciprocal coordinates (Figs. S1–S3).

**What standard practice requires.** Identifiable parameters with uncertainties and a comparison that could reject the model.

**Assessment.** Gap. Refits of digitised points (this review): free offset η0 = −1.3 ± 6, ηmax = 24 ± 9, half-saturation 6.7 ± 12 mW (linearised standard errors); without the 14 mW point, half-saturation 11 ± 8 mW and η0 = 0.1 ± 1.6, so the negative offset is not significant. α and β are degenerate at αP ≤ 6e-4. The fits themselves are reproducible from the figures, and the paper shows the scattered dataset openly.

**Claims affected.** D-01, D-02, D-06, D-07, D-08.

**What would close it.** Fit in η0, ηmax, P1/2 with uncertainties and weights.

## Topic 4: Electromagnetic simulation

**What the paper does.** COMSOL frequency-domain simulation with stated indices and thicknesses (pp. 10–14).

**What standard practice requires.** Stated inputs, normalised outputs, and comparison with a measured spectrum [C-005].

**Assessment.** Inputs are complete enough to reproduce positions and field shape, which is sound. Gaps: plotted transmission exceeds 1 in Fig. S5a and S5c (about 1.05 and 1.02), which a passive absorbing structure cannot do, so the normalisation or boundary setup needs checking; the transfer-matrix calculation here gives peak transmission of about 0.25 (air both sides) or 0.55 (water and silicon) for the water case against about 0.60 plotted. Field values in V/m are not referred to the incident amplitude (port power 1 W and Ex = 1 V/m are both stated), so no enhancement factor follows. No measured spectrum.

**Claims affected.** A-01 to A-06.

**What would close it.** Normalised transmission and |E/E0| at 532, 554 and 583 nm, with a measured spectrum.

## Topic 5: Cavity spectral response and the band ratio

**What the paper does.** Uses I750/I1635 as the reduction measure, inside a cavity designed to reshape emission.

**What standard practice requires.** Correction or control for wavelength-dependent cavity response.

**Assessment.** Gap. In the transfer-matrix model the mean cavity |E|² ratio between 554 and 583 nm is 0.64 at the design resonance and about 0.2 to 1.7 for resonance positions 575 to 566 nm. This is a normal-incidence estimate from reciprocity, not a full emission calculation. It bears on absolute ratios and comparisons between samples, not on the power dependence at a fixed spot unless the resonance moves with power.

**Claims affected.** A-06, C-02.

**What would close it.** A non-redox reference molecule with bands near both wavelengths in the same cavity.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and main results available | departs | Topic 1 |
| P-2 | Analysis repeatable | departs | D-10; Topic 3 |
| P-3 | Values agree everywhere | not enough detail to tell | C-02, C-03 |
| P-4 | Numbers recompute | departs | D-03, D-04 |
| P-5 | Figures match text | departs | D-09; Topic 4 |
| P-6 | Controls shown | not enough detail to tell | C-05 |
| P-7 | Alternatives measured | not enough detail to tell | E-01; Topic 2 |
| P-8 | Processing stated | departs | Topic 2 |
| P-9 | Proportionate, independent evidence | departs | E-02 |
| P-10 | Conclusions within results | departs | A-06, D-06 |
| P-11 | Sample size stated | departs | Topic 2 |
| P-12 | Scatter and exclusions | departs | C-04; Topic 3 |
| P-13 | Uncertainties | departs | C-03, D-02 |
| P-14 | Heating and direct photoreduction | not enough detail to tell | C-01; Topic 2 |
| P-15 | Band assignment and spectra | not enough detail to tell | C-01 |
| P-16 | Cavity response at each band | departs | A-06; Topic 5 |
| P-17 | Measured resonance | not enough detail to tell | A-02 |
| P-18 | Identifiable parameters | departs | D-02; Topic 3 |

## Effect on verdicts

No verdict changed.
