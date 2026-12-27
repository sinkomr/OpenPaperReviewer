# Methods deep-dive

## Topic 1: Two-photon photocurrent and its normalisation

**What the paper does.** Records current at 3 V in 2 nm steps from 680 to 1080 nm, and divides by a separately measured average power (Secs. II.E, III.C; Fig. A5).

**What standard practice requires.** Current against power at fixed wavelength, showing slope 2 and separating a linear defect term [C-011]; a stated dark-current subtraction; normalisation by the square of the power, or constant power.

**Assessment.** Gap. The laser power varies about 70-fold (0.44 to 31.6 mW) with three deep minima. Recovered current, PR x P:

| Photon energy (eV) | PR (nA/W, median) | P (mW) | PR x P (pA) | |
|---|---|---|---|---|
| 1.155 | 1.96 | 0.48 | 0.95 | peak 1, power minimum |
| 1.175 | 0.32 | 2.97 | 0.94 | |
| 1.190 | 0.34 | 5.07 | 1.7 | power maximum |
| 1.228 | 0.75 | 0.91 | 0.67 | peak 2, power minimum |
| 1.262 | 0.32 | 7.45 | 2.4 | power maximum |
| 1.312 | 0.57 | 2.88 | 1.6 | peak 3, beside power minimum |
| 1.360 | 0.30 | 15.7 | 4.8 | |
| 1.450 | 0.39 | 31.6 | 12 | |
| 1.600 | 0.84 | 26.1 | 22 | |
| 1.700 | 1.43 | 17.5 | 25 | |

PR is the median within 0.004 eV, so it is lower than the peak tops. A least-squares fit of PR = I0/P + b below 1.345 eV gives I0 = 0.81 pA, b = 0.18 nA/W, R2 = 0.94 (correlation of PR with 1/P: 0.97). The current has no maximum at the "peaks". The b term shows that part of the current does follow the power, down to the maximum at about 1.19 eV. Above about 1.35 eV there is a real photocurrent.

**Claims affected.** C-01, C-02, C-04, C-05, C-06.

**What would close it.** Raw light-on and light-off current; power series at fixed wavelength; a repeat at constant power.

## Topic 2: Zero-bias photocurrent in the vertical device

**What the paper does.** Zero-bias spectrum, polarization and power dependence on one 90 nm device with graphite contacts (Sec. III.D).

**What standard practice requires.** Tests that separate bulk from interface: polarized absorption [C-005], thickness, reversed illumination, open-circuit voltage, calculated tensor (as in refs. [36], [41]).

**Assessment.** The opposite-sign power curves in Fig. 3d are good evidence that the polarization-dependent sign is real. The gap is attribution. The device has opposed Schottky junctions by the paper's own account. Quantum efficiency at 405 nm is 2.5e-9 A/W x 3.06 V = 7.7e-9 electrons per photon, so a very small imbalance would do.

**Claims affected.** D-03, D-04, D-06, D-08, D-09.

**What would close it.** Reversed illumination and a thickness series, with polarized absorption on the same flake.

## Topic 3: Fits and assignments in linear spectroscopy

**What the paper does.** Sums of Gaussians (PL, PR) and Lorentzians (reflectance); PR starting values from the other two spectra (Sec. III.A).

**What standard practice requires.** Component number justified, uncertainties, same temperature, and assignment by calculated oscillator strength.

**Assessment.** Sound for the lowest reflectance feature and the two high-energy features, which are visible without a fit. Gap for DB2 to DB4, for direct or indirect labels, and for the gap uncertainty. A spike in PL at 3.11 eV sits at the pump's second harmonic (400 nm, 3.10 eV).

**Claims affected.** B-02, B-03, B-05, B-06.

**What would close it.** Independent fits with residuals, a substrate blank, temperature-matched data.

## Topic 4: Calibration of light sources

**What the paper does.** Measures lamp wavelength, width and power at every step, laser power, and polarization extinction (Appendix 3).

**What standard practice requires.** What was done, plus correct statement of widths.

**Assessment.** Sound. The full disclosure of the power spectra is what makes Topic 1 checkable. One slip: standard deviation quoted as FWHM.

**Claims affected.** A-07, A-08.

**What would close it.** Correct the FWHM statement and the Fig. A4 caption.

## Topic 5: Samples, structure and replication

**What the paper does.** One lateral and one vertical device; structure by citation; two different growth routes stated.

**What standard practice requires.** One provenance, structure of the batch, number of devices.

**Assessment.** Gap. The space group decides whether a bulk shift current is allowed, and two cited sources call the crystal centrosymmetric [C-001, C-002].

**Claims affected.** A-01 to A-05, D-08, E-01.

**What would close it.** The XRD refinement for these crystals and the device count.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on quantities | departs | B-02, C-06, A-02 |
| P-2 | Figures match the text | complies | B-01, C-03, D-02, D-05 |
| P-3 | Source calibration | complies | A-07, A-08; Topic 4 |
| P-4 | Control where effect vanishes | departs | C-02; Topics 1, 2 |
| P-5 | Processing described, raw data | departs | C-02, C-04; Topic 1 |
| P-6 | Fit functions and robustness | departs | B-03, D-07; Topic 3 |
| P-7 | Alternatives tested by measurement | departs | C-04, D-03, D-04, D-08 |
| P-8 | Evidence matches size of claim | departs | C-04, D-08, D-09, E-01 |
| P-9 | Internal consistency, recomputation | departs | A-03, A-07, B-07, C-05, C-07 |
| P-10 | Citations say what is claimed | departs | A-04, D-06; 04_references |
| P-11 | Quadratic power dependence of 2PA | departs | C-01; Topic 1 |
| P-12 | Polar space group established | departs | A-04, A-05; Topic 5 |
| P-13 | Number and choice of devices | not enough detail to tell | D-01, E-01; Topic 5 |
| P-14 | Scatter against measurement noise | complies | C-04: noise grows where power is low, as expected |
| P-15 | Bulk and interface separated | departs | D-04, D-06, D-08; Topic 2 |
| P-16 | Data and code available | departs | on request only (p. 7); Appendix C of the synthesis |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed C-02, C-06 and D-03; see `07_verification.md`.
