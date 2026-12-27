# Phase 5: Methods

## Topic 1: Decay processing and normalisation

**What the paper does.** Fits 13C Lorentzians and a stretched exponential, removes 13C additively, then scales for "first-point normalisation" (SI III B, Fig. S9).

**What standard practice requires.** A normalisation tied to a measured zero-decay reference, or a free amplitude in the fit; the same operation stated for data and model.

**Assessment.** Gap in description. The first point already carries large decay (0.62 by the paper's own envelope at N = 64), and the model-side treatment is not described, although the fitted curves indicate the same operation was applied (D-02). The final-pulse phase-cycled reference removes common-mode noise and is sound.

**Claims affected.** D-02, D-03.

**What would close it.** Refit raw contrast with a free amplitude per curve, or state the normalised model and show the results agree.

## Topic 2: Depth calibration by NV-NMR

**What the paper does.** Global fit of 1H and 19F XY8 signals at N = 64 to 256 with the Pham model averaged over a Gauss-cutoff P(d) (SI III A).

**What standard practice requires.** The single-NV model of Pham et al. [C-003], extended to an ensemble with every depth-dependent weight, and parameter uncertainties.

**Assessment.** Gap. Two known species above the surface and a global multi-N fit are sound design, and the fits follow the dips. The ensemble average omits background-coherence weighting; no parameters or intervals are reported (C-02, C-03).

**Claims affected.** C-02, C-03, D-07, D-09, D-10.

**What would close it.** A weighted, self-consistent refit with intervals and an independent depth check.

## Topic 3: Spectral model (depth law, harmonics, shape)

**What the paper does.** Delta-filter inversion, d^-3 coupling, three spectral families; d^-4 tested in the SI.

**What standard practice requires.** Harmonics considered where the spectrum is not a pure power law [C-005]; a depth law supported by data for surface noise [C-002], [C-001].

**Assessment.** Gap for the depth law (D-12). Testing several shapes and a second depth law is good practice; the results (D-06, D-12) show model dependence that the main conclusions do not carry. Harmonics are neglected, which matters for Lorentzian fits more than for power laws.

**Claims affected.** A-01, D-03, D-06, D-07, D-12.

**What would close it.** Full filter function; fitted or measured depth exponent; model dependence carried into the quoted errors.

## Topic 4: Simulation design and accuracy metrics

**What the paper does.** Monte Carlo with readout noise, guess-distribution grids, accuracy scores (Figs. 2-4, S1-S7).

**What standard practice requires.** Errors on physical quantities, joint variation of the important nuisance parameters, noise levels matched to the experiment.

**Assessment.** Sound: the ambiguity analysis, the repeated noisy realisations and the showing of failure cases. Gap: the amplitude score appears to be on log10 amplitude; width error and noise are not swept together; the experimental noise level is not given (B-02 to B-06).

**Claims affected.** B-02 to B-06.

**What would close it.** A joint sweep with fractional errors in linear amplitude and exponent.

## Topic 5: Uncertainties, controls and replication

**What the paper does.** 2-sigma bands and "(2)" on exponents; one 2 keV and one 4 keV spot.

**What standard practice requires.** Stated origin of errors, propagation of calibration errors, a control with known answer.

**Assessment.** Gap: errors are apparently fit-only; no known-source control; no repeat spots; no uncorrected fit of the experimental data for comparison.

**Claims affected.** D-07 to D-10.

**What would close it.** Error budget; injected-noise control; additional spots.

## Topic 6: Calibration of axes and consistency

**What the paper does.** Quotes 70 mT and 1-10 MHz; labels omega in Hz.

**Assessment.** Gap, small. The data imply about 64 mT; the axis is angular frequency (C-01, D-01). Main-text references to "Fig. 4a, 4b, 4d, 4e, 4f" in the experimental section mean panels of Fig. 5.

**Claims affected.** C-01, D-01.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**Assessment.** Gap: the normalisation question in Topic 1 could be settled from the code and raw decays.

**Claims affected.** D-02.

**What would close it.** Deposit raw decay curves, NMR data and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties with systematics | departs | Topic 5; C-03, D-07 |
| P-3 | Field and frequency axes | departs | C-01, D-01 |
| P-4 | Control or ground truth | departs | Topic 5; D-08 |
| P-5 | Choices independent of outcome | departs | D-12 |
| P-6 | Processing described, applied to model | departs | D-02 |
| P-7 | Robust to choices | departs | D-06, D-12 |
| P-8 | Conclusions match results | departs | B-03, B-06, D-08 |
| P-9 | Text and figures agree | departs | Topic 6 |
| P-10 | Spots, repeats, noise | departs | Topic 5 |
| P-11 | Inversion within validity | not enough detail to tell (pulse length not given) | A-01; Topic 3 |
| P-12 | Depth law for surface noise | departs | D-12 |
| P-13 | NMR depth model | departs | C-02 |
| P-14 | Accuracy metrics | departs (reviewer's inference) | B-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
