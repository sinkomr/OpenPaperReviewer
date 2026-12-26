# Phase 5: Methods deep-dive

## Topic 1: Layer populations from side absorption images

**What the paper does.** Time-of-flight magnification (factor ≈ 40), 100-image averages, a five-Gaussian fit with cubic layer positions, common width and offset; layers below 3 standard errors are dropped before forming fractions; bootstrap over shots (SI S.III B).

**What standard practice requires.** Weak components are kept with their uncertainties, and atom number is reported alongside purity when a preparation step is judged [C-001 shows atom loss as a known cost of the cooling used].

**Assessment.** Gap. Recomputed from the vector data of Fig. 2 (markers, 9.54 pt = OD 4; no raw shots, so these are fits to the averaged profile):

| Fit variant (all five layers kept) | Central fraction before | Central fraction after | Total layer signal after/before | Central signal after/before |
|---|---|---|---|---|
| offset fitted, non-negative amplitudes, cubic positions | 0.35 | 0.81 | 0.75 | 1.77 |
| offset fitted, non-negative, linear positions | 0.40 | 0.83 | 0.89 | 1.82 |
| offset fitted, signed amplitudes, cubic | 0.35 | 0.99 | 0.60 | 1.74 |
| paper's own drawn fit (read from the vector curves; 3-standard-error cut applied) | 0.32 | 0.90 | 0.50 | 1.38 |
| offset fitted, signed, linear | 0.42 | 0.84 | 0.92 | 1.85 |
| offset fixed at 0 (cubic or linear) | 0.31-0.32 | 0.75-0.76 | 0.42 | 1.01-1.02 |

With the 3-standard-error cut applied to the first variant, the central fraction after refocusing is 0.91 or 1.00, depending on whether the neighbor layer, which sits at the threshold, passes it. The magnification itself and the collapse to one dominant plane are clear and well shown.

**Claims affected.** B-03, B-04, B-05, B-06.

**What would close it.** Populations with no cut, from the raw images, plus calibrated atom number before and after.

## Topic 2: Clock sideband thermometry

**What the paper does.** Lorentzian carrier plus mirrored asymmetric Voigt sidebands; a Δχ² scan of each red/blue ratio at the physical boundary; errors combined in quadrature (SI S.VI B).

**What standard practice requires.** A line-shape model that describes the data and a sample representative of the one used [C-001].

**Assessment.** Largely sound. The boundary is handled openly with a likelihood scan rather than a vanishing fit error. Gaps: the x spectrum has structure between carrier and blue sideband that the model does not follow; the thermometry sample (500 ms MOT load) is not the imaging sample (60 to 150 ms); the joint lower bound depends on how asymmetric errors are combined (0.70 if the three upper limits are simply multiplied).

**Claims affected.** C-01, A-04.

**What would close it.** Longer averaging of the red sidebands, the pre-refocusing spectrum, and thermometry at the imaging load.

## Topic 3: Reconstruction and pinning analysis

**What the paper does.** Autoencoder of Ref. [57]; δ(Δ) estimator for fidelity, triplet check; bootstrap over shots; region of uniform pinning fitted as an ellipse (SI S.V).

**What standard practice requires.** Separation of hopping and loss from reading errors, and a ground-truth or simulation test for errors that repeat [C-002].

**Assessment.** Mostly sound. The separation-dependence method needs no independent hopping calibration, the triplet check agrees (0.16 against 0.18 %), and the radial profile (Fig. S4(c)) lets a reader see the plateau. Gaps: repeated errors are invisible (stated in SI); the quoted hop rate includes reading errors; the number of networks discarded at initialization is not given.

**Claims affected.** D-05, E-01, E-02.

**What would close it.** Reconstruction of simulated images at the measured noise, PSF and filling; corrected rates.

## Topic 4: Magic-angle cooling and the near-magic/non-magic comparison

**What the paper does.** 30 G field at 15° from z-polarized lattices; compared with xy-polarized lattices and field along z (Sec. IV).

**What standard practice requires.** Vary one setting at a time; show the angle scan [C-003].

**Assessment.** The ring images are a direct and persuasive demonstration of light-shift selection. The comparison changes several settings at once, the angle scan is not shown, and the calculated light-shift map at 15° is not given.

**Claims affected.** E-04, E-05, E-06, E-08.

**What would close it.** Region size and pinning against field angle at fixed polarization.

## Topic 5: Calibrations and arithmetic

**What the paper does.** Lattice vectors from isolated atoms; sheet frequency from breathing oscillation; time-of-flight temperatures; photon number from camera gain and quantum efficiency.

**What standard practice requires.** In-situ calibrations with stated uncertainties.

**Assessment.** Sound. Recomputed values agree: magnification 39.94, NA 0.66, T/4 = 188 µs, σz = 0.61 µm, solid angle of NA 0.70 = 14 %, 399 nm saturation intensity ≈ 60 mW/cm² (6 µW/cm² is 1×10⁻⁴ of it). One small mismatch: with Erec = h×2.0 kHz, depths of 270 and 340 Erec give 2 sqrt(270)×2.02 = 66 kHz and 2 sqrt(340)×2.02 = 74.5 kHz, against the stated 65 and 72 kHz (harmonic estimate; a finite-depth correction of about 2 to 3 % explains it). No finding.

**Claims affected.** B-07, D-02.

**What would close it.** Nothing needed.

## Topic 6: Data, code and sample accounting

**What the paper does.** Data on request; no code statement. Sample counts: 100 repetitions (Fig. 2a,c), 10 (Fig. 2d), 150 samples or 1200 images (Fig. 3b), 100 shots (Fig. S4); 599 training images.

**What standard practice requires.** A repository for the data behind headline numbers, and shot counts per number.

**Assessment.** Gap, minor for the conclusions: the profiles, spectra and images that the findings above turn on cannot be re-analysed from a public source, and the relation of the 150 samples to the 100 shots is not said.

**Claims affected.** B-04, C-01.

**What would close it.** Deposit of profiles, spectra, occupation maps and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline numbers | complies | C-01, D-05, E-01 |
| P-3 | Uncertainty propagation | complies | Topic 2, Topic 3 |
| P-4 | Calibrations described | complies | Topic 5 |
| P-5 | Null or contrast comparison | complies | B-06, E-07 |
| P-6 | One variable changed | departs | E-08, Topic 4 |
| P-7 | Processing steps stated | complies | Topics 1, 3 |
| P-8 | Robust to processing choices | departs | B-04, Topic 1 |
| P-9 | Conclusions matched to results | complies | F-03; B-03 is the exception |
| P-10 | Second line of evidence | not enough detail to tell | C-01, D-05 |
| P-11 | Internal consistency | departs | B-02, E-02, E-03, E-06 |
| P-12 | Sample sizes stated | complies | Topic 6 |
| P-13 | Exclusion rules disclosed | departs | B-04; discarded networks, Topic 3 |
| P-14 | Atom number before and after | departs | B-03 |
| P-15 | Fidelity estimate and repeated errors | departs | D-05, Topic 3 |
| P-16 | Sideband model and ensemble | departs | C-01, Topic 2 |
| P-17 | Magic angle shown or calculated | departs | E-04, E-05, Topic 4 |

## Effect on verdicts

No verdict changed.
