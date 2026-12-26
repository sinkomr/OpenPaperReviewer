# Methods deep-dive

## Topic 1: Second-harmonic thermoelectric measurement

**What the paper does.** 11 Hz current in a top Pt heater, V2ω from NbSe2 (p. 11); in-plane field along y.

**What standard practice requires.** Stated lock-in channel and lead polarity, linearity of V2ω with heater power, and a known sign reference. This is the reviewer's judgement; the usual review [C-011] was not opened.

**Assessment.** Gap. The measurement is well suited to the question and the field-odd lobes are large against noise. Neither phase nor polarity is given, and no power dependence is shown, although currents of 0.1–1 mA are listed.

**Claims affected.** B-04, B-05, C-05.

**What would close it.** Wiring diagram, phase convention, and V2ω against heater power for both devices.

## Topic 2: Thermometry and self-heating

**What the paper does.** Temperatures are bath temperatures; R is measured with the heater on.

**What standard practice requires.** An estimate of sample temperature and ∇T, for example from R itself.

**Assessment.** Gap. From plot readings, the LAFO device at 2.5 K bath behaves like the unheated device near 4.5 K (R ≈ 0.87 R_N at 11 T), while the SiO2 device at 4.25 K shows a much smaller shift. No ∇T is given, so magnitudes cannot be compared between devices or with theory.

**Claims affected.** A-08, B-07, E-01.

**What would close it.** R-based thermometry of the flake under heating and a thermal model for ∇T.

## Topic 3: Controls

**What the paper does.** One NbSe2 device on SiO2; a Pt/LAFO spin Seebeck check and a gradient inversion in the supplement.

**What standard practice requires.** A spacer that blocks spin transfer while keeping the substrate, as used by Umeda et al. [C-005].

**Assessment.** Gap. This is the decisive missing control. The SiO2 device differs in resistance, Tc, transition shape, thickness and thermal path.

**Claims affected.** A-08, C-05, D-02, D-06, E-01.

**What would close it.** NbSe2/spacer/LAFO against NbSe2/LAFO from one flake.

## Topic 4: Data processing

**What the paper does.** Fig. 4 is antisymmetrized in field; processing of Figs. 2 and 3 is not stated.

**What standard practice requires.** Every step stated.

**Assessment.** Antisymmetrization is appropriate and removes field-even thermopower. Gap: Hc2 extraction for SiO2 does not match the stated 80 % rule; dashed lines in Fig. 4 are guides and at several fields cut short of the measured extrema (for example SiO2 6 T).

**Claims affected.** B-07, B-09.

**What would close it.** R(H, T) data, R_N values and processing statement.

## Topic 5: Replication and uncertainty

**What the paper does.** One device of each type in the main text; others cited to Supplementary Note 5. No error bars.

**What standard practice requires.** Number of devices and their results.

**Assessment.** Gap for a new-mechanism claim.

**Claims affected.** B-06, E-01.

**What would close it.** A device table with sign, thickness, contacts and substrate.

## Topic 6: Sample preparation

**What the paper does.** PLD LAFO; dry transfer in an argon glove box with h-BN cap.

**What standard practice requires.** Film and interface characterization.

**Assessment.** The encapsulation and inert-atmosphere handling are sound. Film data are in the supplement; the interface is not characterized.

**Claims affected.** A-01, A-02, A-04.

**What would close it.** The supplement and an interface measurement.

## Topic 7: Availability

**What the paper does.** States that all data are in the paper or supplement (p. 16).

**What standard practice requires.** Numerical data in a repository.

**Assessment.** Gap: no numerical data; supplement not on arXiv.

**Claims affected.** All that are Cannot Evaluate.

**What would close it.** Post the supplement and data files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topic 5 |
| P-3 | Controls isolate the magnet | departs | A-08; Topic 3 |
| P-4 | Processing steps stated | departs | Topic 4 |
| P-5 | Evidence proportional to claim | departs | E-01, D-02 |
| P-6 | Text, figures, definitions agree | departs | B-03, B-07, B-08, B-09 |
| P-7 | Device number and reproducibility | not enough detail to tell | B-06 |
| P-8 | Temperature and gradient calibrated | departs | Topic 2 |
| P-9 | Absolute Nernst sign fixed | departs | Topic 1 |
| P-10 | Gradient-reversal or symmetry test | not enough detail to tell | D-03, D-04 |
| P-11 | Quasiparticle control below Tc | departs | D-06 |
| P-12 | One definition for Tc and Hc2 | departs | B-09 |

## Effect on verdicts

No verdict changed.
