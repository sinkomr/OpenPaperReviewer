# Phase 5: Methods deep-dive

## Topic 1: Samples, growth and structure

**What the paper does.** Flux growth from Cu, Sc and P2S5 (Sec. II.A, p. 2); EDS "stoichiometric, within error" without values; XRD described but not shown; the Results call the flakes CVT-grown (p. 2); Raman fingerprint (Fig. A1); structure (Cc) taken from [3, 4]. One lateral flake (≈200 nm) and one vertical flake (≈90 nm) by AFM.

**What standard practice requires.** For a paper whose title effect needs broken inversion symmetry, a structure determination or SHG on the crystals used. Ref. [2], cited for this compound, reports C2/c [C-002].

**Assessment.** Gap. Composition and structure are asserted, the growth method is stated two ways, and the one cited source opened gives a centrosymmetric space group.

**Claims affected.** A-01, A-02, A-03, A-04, A-06, F-01, E-01.

**What would close it.** XRD/refinement or SHG polarimetry on the device crystals; EDS values; one stated growth route.

## Topic 2: Wavelength and power calibration, and spectral normalization

**What the paper does.** Every monochromator step is calibrated by fitting the measured line (Fig. A4a, σ < 1.75 nm). The lamp and Ti:sapphire power spectra are measured at the sample position after all optics with a calibrated meter (Figs. A4, A5). A reflective objective avoids chromatic focus shifts. Photocurrent spectra are divided by the separately measured power spectrum. The same linear normalization (A/W) is used for the 2PA spectrum.

**What standard practice requires.** Normalization by the power raised to the order of the process (P² for 2PA), measurement of power and current together, or a constant-power scan. A check that features do not coincide with structure in the normalizing spectrum (P-25). Wang et al. establish the order from the intensity exponent [C-007].

**Assessment.** Sound for the 1PA wavelength and power calibration, which is careful. A gap for the 2PA spectrum. The three strong "2PA peaks" sit within 0.01 eV of the three deep minima of the Ti:sapphire power spectrum, and the implied current shows no peak there (C-04). Across the dips the implied current scales as P^0.6 or less. A linear normalization of a nonlinear signal also makes the PR intensity dependent, so the nA/W values are not material constants. The same caveat applies to comparing PR values between the lamp and the 405 nm laser in the vertical device: ≈4 nA/W at 3.06 eV (Fig. 3a) against ≈1.2 nA/W angle-averaged (Fig. 3b) and ≥13 nA/W implied by Fig. 3d at ≤583 µW (Q-17). These cannot be reconciled without the spot sizes and powers.

**Claims affected.** C-01, C-04, C-05, C-07, C-08, C-09, C-10; D-04 (high-energy tail).

**What would close it.** The raw photocurrent next to each PR spectrum; a constant-power NIR scan; spot sizes and peak intensities.

## Topic 3: Order of the sub-gap photocurrent

**What the paper does.** Assigns the 680–1080 nm photocurrent in the biased lateral device to 2PA from the photon energy alone. No intensity dependence is shown. The text concedes that the 1.15 eV feature might be 1PA (p. 5).

**What standard practice requires.** A log–log intensity dependence with exponent ≈2 for 2PA, used to diagnose defect or impurity channels [C-007].

**Assessment.** Gap, and the decisive one for group C. The material has strong sub-gap states (PL at 1.32 and 2.01 eV). The 1PA reference spectrum (µA/W scale) cannot exclude sub-gap 1PA at the nA/W level of the signal (C-03). The paper's own numbers give local exponents of 0.6 or less (C-02).

**Claims affected.** C-02, C-03, C-09, C-10, C-11, F-02, F-04.

**What would close it.** Photocurrent against average power at several NIR wavelengths on log–log axes.

## Topic 4: Separating bulk photovoltaic current from contact photocurrents

**What the paper does.** One graphite/CuScP2S6/graphite device with asymmetric Schottky I–V. Zero-bias spectra, angle scans and power scans under focused illumination of the overlap region. Contact photocurrents are argued against from the comparable magnitudes on either side of the sign change (D-06).

**What standard practice requires.** Spatially resolved photocurrent maps over the overlap and the contact edges, and structures with reversed or opposite symmetry, as in the works the paper cites for its power-law argument [C-005, C-006]. Also an inverted stack or a thickness series for an out-of-plane effect.

**Assessment.** Gap. The paper's own schematic shows opposing Schottky currents at the two interfaces (Fig. 1c). Their balance changes with absorption depth, which changes sharply at the IB1 onset where the sign flips (D-06). The conclusions acknowledge "back-to-back Schottky contacts" (p. 7) without testing their contribution.

**Claims affected.** D-06, E-01, E-02, E-03, E-05, F-04, F-05.

**What would close it.** A scanning photocurrent map at energies on both sides of 3.41 eV; an inverted-stack device; a lateral zero-bias null.

## Topic 5: Polarization-resolved measurement

**What the paper does.** 405 nm laser diode, calcite polarizer, λ/2 plate, and a second polarizer for the power series. The extinction ratio is measured as 9000:1 after the objective (Fig. A6; D-01). The angle θ is referenced to the device image (Fig. 1c), not to crystal axes. Power at the sample against θ is not reported. A 180° sine is fitted without stated parameters.

**What standard practice requires.** Power at the sample against θ (reflective optics are polarization dependent); identification of the crystal axes; polarization-resolved absorption or reflectance to separate dichroism from the photovoltaic tensor (P-27); fit parameters with uncertainties. Ref. [41] notes that polarization dependence carries material anisotropy [C-006].

**Assessment.** Sound for extinction ratio and repeatability: the sign at 90° is confirmed independently by Fig. 3d. A gap for interpretation: without dichroism and crystal axes, the angular dependence cannot be attributed to the shift vector (D-09, D-10, D-11, D-15).

**Claims affected.** D-05 (sound), D-09, D-10, D-11, D-15.

**What would close it.** Polarization-resolved reflectance or absorption at 405 nm on the device flake, and the crystal axes from SHG or Raman polarimetry.

## Topic 6: Optical spectroscopy and multi-peak fitting

**What the paper does.** Gaussian fits to PL and PR, Lorentzian fits to ΔR/R, with up to ten components (Table I). The PR fit is seeded with PL/ΔR/R energies. No fit uncertainties. ΔR/R is taken on a ≈200 nm flake on a substrate (Si per App. 1) with no interference model. PL is excited at 266 nm from a harmonic unit, with filters at 266 nm and 280 nm; spectral-response correction and suppression of residual 400 nm are not described.

**What standard practice requires.** Uncertainties on fitted energies; robustness to the number of components; a transfer-matrix model for thick flakes on reflecting substrates (the method source demonstrates 1–7 layer flakes [C-012]); response-corrected PL with laser-leakage checks.

**Assessment.** Sound in its main lines: DB1 and IB1/IB2 are visible without fitting. A gap for the weaker features: DB2–DB4 depend on the decomposition. The PL DB4 component sits on a narrow 3.08 eV spike consistent with residual 400 nm (B-05). Calculation: thin-film fringe periods of 1.0–1.6 eV are expected for d = 200 nm, n = 2–3.

**Claims affected.** B-04, B-05, B-10, B-11, B-14.

**What would close it.** Fit uncertainties, a transfer-matrix ΔR/R model, a laser-only (sample-off) PL spectrum.

## Topic 7: Signal level, dark current and replication

**What the paper does.** DC measurements with a Keithley 2636B. The lateral-device dark current at 3 V oscillates by ≈100 pA (Fig. 1b). Implied signals: ≈1–25 pA for the NIR photocurrent (C-02 table), ≈0.2–0.6 pA for the zero-bias lamp spectrum, and up to ≈7.5 pA for the 405 nm power series (D-03). No chopping, lock-in, light-off baselines or repeat scans are described. One device of each type.

**What standard practice requires.** Light-on/light-off differences or modulation with lock-in detection for pA signals on a fluctuating background; repeat scans; more than one device (P-20, P-23).

**Assessment.** Gap. The NIR signal is ≈1% of the dark-current oscillation, and a residual offset would explain the PR peaks at power minima (C-04). The zero-bias signals are small but light-induced (D-03).

**Claims affected.** C-01, C-04, D-03, D-04.

**What would close it.** The detection scheme, dark baselines and repeat measurements; a second device of each type.

## Topic 8: Data and code availability

**What the paper does.** "The data … are not publicly available. The data are available from the authors upon reasonable request." No code; the Fig. 3d fit function is not given.

**What standard practice requires.** Data for the main figures in a repository; analysis described well enough to repeat (C-AVAILABILITY).

**Assessment.** Gap. In particular, the raw photocurrents behind Figs. 2a and 3a would let a reader test the normalization question directly.

**Claims affected.** All PR-based claims; C-04 most directly.

**What would close it.** Deposit the raw current and power spectra and the fitting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described or code | departs | Topics 6, 8; B-14, D-12 |
| P-3 | Uncertainties stated | departs | B-03, B-05, D-12; Topic 6 |
| P-4 | Uncertainty propagated | departs | C-08 |
| P-5 | Calibrations described | complies (wavelength, power, PER); departs (spot size, power vs θ) | Topics 2, 5 |
| P-6 | Null/control measurement | departs | Topic 4; D-06, C-02 |
| P-7 | Protection against expectation | departs (PR fit seeded from PL/ΔR/R) | B-14 |
| P-8 | Alternatives tested by measurement | departs | D-06, C-02, E-01 |
| P-9 | Processing steps described | not enough detail to tell | Topics 2, 6; D-12 |
| P-10 | Raw data beside processed | departs | Topic 2; D-04 |
| P-11 | Robustness to processing choices | departs | C-04, B-05 |
| P-12 | Evidence matched to tier-3 claims | departs | C-09, E-01 |
| P-13 | Independent lines of evidence | complies for B-03, B-06; departs for A-04, E-01 | B-03, A-04, E-01 |
| P-14 | Conclusions matched to results | departs | C-09, C-10, E-03, F-04 |
| P-15 | Values beyond established limits | departs (phonon energy beyond Raman range, uncommented) | C-07 |
| P-16 | Same samples and values everywhere | departs | A-03, B-08 |
| P-17 | Derived numbers recompute | complies | C-06, D-01 |
| P-18 | Figures show what text says | departs (Fig. "1d", 5.0 eV range, Fig. A4 caption) | B-13, D-02; synthesis §4 |
| P-19 | Separate panels show separate data | complies (no duplicated traces seen) | Figs. 1a, 2a, 3 inspected |
| P-20 | Number of devices, replication | departs (one of each) | D-03; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | D-09, D-11 |
| P-22 | Analysis choices disclosed | not enough detail to tell | B-14, B-05 |
| P-23 | Scatter vs measurement noise | departs (pA signals vs ≈100 pA dark fluctuation) | C-01, Topic 7 |
| P-24 | 2PA intensity dependence | departs | C-02; Topic 3 |
| P-25 | Normalization artefacts | departs | C-04; Topic 2 |
| P-26 | Bulk vs contact photocurrent separated | departs | D-06; Topic 4 |
| P-27 | Polarization vs dichroism separated | departs | D-11, D-15; Topic 5 |
| P-28 | Shift-current theory used consistently | departs | D-07, D-10, D-13, E-04 |
| P-29 | ΔR/R interference correction | departs | B-05; Topic 6 |
| P-30 | PL response correction, laser leakage | not enough detail to tell | B-05, B-07; Topic 6 |

## Effect on verdicts

No verdict changed.
