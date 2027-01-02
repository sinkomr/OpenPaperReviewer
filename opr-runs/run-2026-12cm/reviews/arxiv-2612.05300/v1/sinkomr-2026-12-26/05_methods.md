# Phase 5: Methods deep-dive

## Topic 1: PL lineshape decomposition

**What the paper does.** Voigt, Gaussian, Lorentzian and a weak extra component (Figs. 1, 2); B' added as a Gaussian to describe the asymmetry of A (p. 4).

**What standard practice requires.** Stated model, fixed and free parameters, residuals and parameter correlations (unverified judgement).

**Assessment.** Sound for peak positions, which are visible in the raw data. Gap for the weak B' component and for lineshape-based identification: details are in the supplement, which was not supplied.

**Claims affected.** B-02, C-05, C-08.

**What would close it.** Residuals and fits with alternative shapes.

## Topic 2: Activation-energy analysis

**What the paper does.** Eq. 1 and Eq. 2 fitted to Fig. 3a,b.

**What standard practice requires.** A fit that follows the data, with parameters and the fitted range stated; Eq. 2 is the form used in [C-002].

**Assessment.** The X fit is sound. A is described above 100 K only; gap for A below 95 K and C (stated upper limit is inconsistent in direction with Eq. 1 and the data). "Binding energy" is used for quenching activation energy.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** Full parameters with covariance; two-channel fits.

## Topic 3: Power series

**What the paper does.** 0.5-3.5 mW cw, one power-law fit per peak (Fig. 4).

**What standard practice requires.** Exponents from a wide power range; excitonic exponents lie between 1 and 2 (saturation of traps can lower them) and can depart from one power law [C-010].

**Assessment.** Gap: less than one decade; C is not a single power law; area used for A and peak height for B and C; heating not addressed in the text, though the unchanged C position in Fig. 4b argues against it; spot size and power density not stated.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Two or more decades of power, with spot size and fit parameters stated.

## Topic 4: Time-resolved PL

**What the paper does.** Fig. 6 at 3.1 eV, 0.2 mW; no fit.

**What standard practice requires.** Deconvolution from a stated instrument response (unverified judgement).

**Assessment.** Gap: the response overlaps the signal to about 600 ps; no lifetime is fitted; temperature not stated; only the smooth region.

**Claims affected.** F-01, F-02, F-03, F-07, F-08.

**What would close it.** Deconvolution, longer window, defective-spot data.

## Topic 5: Sampling, controls and availability

**What the paper does.** One smooth and one edge spot; no replication stated; no data or code statement; Supplemental Material cited without a location.

**What standard practice requires.** Stated number of independent spots and crystals, and accessible data (checklist cards C-STATISTICS, C-AVAILABILITY).

**Assessment.** Gap. The smooth-against-edge comparison is a sensible control design, but it is n = 1 per condition.

**Claims affected.** A-01, A-02, E-04, E-05, F-05.

**What would close it.** Several spots and crystals; deposited spectra; the supplement.

## Topic 6: Calculation

**What the paper does.** Phonon-assisted PL from GW-BSE and electron-phonon coupling (Fig. 5); details in the supplement; phonon analysis deferred to [58].

**What standard practice requires.** Consistency with prior calculations [C-001] and stated convergence.

**Assessment.** The L dark exciton is consistent with [C-001]. Convergence and mode decomposition cannot be checked. No defects are included.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** The supplement and mode-resolved output.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 5 |
| P-2 | Uncertainties and their origin | departs | C-07, C-09; values carry ± without stated origin |
| P-3 | Calibration and response | not enough detail to tell | Topic 4 |
| P-4 | Null comparisons | departs | Topic 5; F-08 |
| P-5 | Alternatives tested | departs | E-03 to E-05 |
| P-6 | Processing described | not enough detail to tell | Topic 1 |
| P-7 | Conclusions matched to results | departs | F-05 to F-08 |
| P-8 | Consistency of values | departs | B-05, C-01, D-03 |
| P-9 | Numbers recomputable | departs | B-05, C-04, C-09 |
| P-10 | Independent samples | departs | Topic 5 |
| P-11 | Fits against scatter | departs | C-02, D-02 |
| P-12 | Arrhenius fits | departs | Topic 2 |
| P-13 | Power exponent range | departs | Topic 3 |
| P-14 | Instrument response | departs | Topic 4 |
| P-15 | Dark state against earlier theory | complies | E-01; but see F-04 |

## Effect on verdicts

No verdict changed.
