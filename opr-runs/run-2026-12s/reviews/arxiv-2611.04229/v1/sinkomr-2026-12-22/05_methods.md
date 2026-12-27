# Methods deep-dive

## Topic 1: Magneto-Raman acquisition

**What the paper does.** Backscattering at 632.8 nm, 400 uW on about 2 um, He exchange gas, to 14 T; circular polarization (Sec. II B, III A).

**What standard practice requires.** Resolution, calibration, polarization optics and a heating check.

**Assessment.** Sound in design; fields and temperatures are sampled densely and raw spectra are shown from 10 to 130 K. Gap: resolution, calibration, polarization purity in field and a heating check are not given.

**Claims affected.** B-03, C-04.

**What would close it.** State these; show a Stokes/anti-Stokes or power-dependence check.

## Topic 2: Peak fitting and derived quantities

**What the paper does.** Voigt fits (one example, Fig. S4); Delta_min and Hc from the discrete field points (Fig. 3).

**What standard practice requires.** Uncertainties on positions, widths, and propagation into g, Delta0, eta.

**Assessment.** Gap. Only Delta at 80 and 90 K carries error bars; Fig. 3b-d carry none. Hc is quantized in 0.5 T steps. g at 90 K rests on one low point. Linewidths are absent, so the strong-coupling criterion is untested on warming.

**Claims affected.** B-04, C-04, C-07.

**What would close it.** A table of positions, widths and errors; g from a global fit with errors.

## Topic 3: Coupled-mode model

**What the paper does.** 2x2 Hamiltonian for M+ and P (Eq. 3), fitted per temperature.

**What standard practice requires.** A model with both magnon branches where both couple to the phonon [C-003].

**Assessment.** Largely sound. My refit of values read from Figs. 2b and 4a: two-mode g = 2.82 +- 0.03 (2 K), 2.92 +- 0.06 (70 K); three-mode 2.86 +- 0.02, 2.90 +- 0.04, with lower residuals and bare phonon higher by about 0.5 cm-1. The conclusion on g is insensitive to the choice. The fitted Zeeman slope (about 0.95-1.0 cm-1/T, g-factor about 2.0-2.2) is not reported. Fig. 4a's dashed lines are misdrawn.

**Claims affected.** D-02, D-03, C-06.

**What would close it.** Report slope, residuals and all fits; use the three-mode model.

## Topic 4: Supplement and raw data

**What the paper does.** Raw field series S5-S17.

**What standard practice requires.** Each panel shows its own data.

**Assessment.** Good practice in showing raw spectra. Gap: S10 and S11 are one image; the 70 K series is absent.

**Claims affected.** C-02, C-03.

**What would close it.** Replace the panel.

## Topic 5: Samples and replication

**What the paper does.** CVT crystals with XRD, EDS, susceptibility.

**What standard practice requires.** Number of crystals and repeat runs.

**Assessment.** Characterization sound; replication not stated.

**Claims affected.** C-03, C-04.

**What would close it.** State crystals and cooldowns, or show a second crystal.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** A repository with peak positions and fit code.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit spectra, positions and fitting script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in repository | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 3 |
| P-3 | Uncertainties stated | departs | Topic 2 |
| P-4 | Uncertainty propagation | departs | Topic 2 |
| P-5 | Calibration and resolution | departs | Topic 1 |
| P-6 | Null comparisons | complies | B-01 |
| P-7 | Alternatives tested | departs | E-02, Topic 1 |
| P-8 | Processing described | not enough detail to tell | Topic 2 |
| P-9 | Raw data shown | departs | Topic 4 |
| P-10 | Robust to fit choices | complies | Topic 3 (my refit) |
| P-11 | Proportional evidence | departs | E-03 |
| P-12 | Conclusions match results | departs | C-04, E-01 |
| P-13 | Consistent definitions | departs | C-06 |
| P-14 | Numbers recomputable | complies | B-03, D-05 |
| P-15 | Figures match text | departs | D-03 |
| P-16 | Separate data | departs | C-02 |
| P-17 | Samples and repeats | departs | Topic 5 |
| P-18 | Scatter against error bars | not enough detail to tell | Topic 2 |
| P-19 | Linewidth against 2g | departs | C-07 |
| P-20 | Both magnon branches | departs | Topic 3 |
| P-21 | Magnon identification | complies | B-01 |

## Effect on verdicts

No verdict changed.
