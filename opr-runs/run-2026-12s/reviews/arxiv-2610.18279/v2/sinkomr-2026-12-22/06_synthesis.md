# Review of "Coherent Phonon Generation from Prethermal Carrier Populations in a Semiconductor"

| | |
|---|---|
| Paper | arXiv:2610.18279, version v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures how strongly near-gap mid-infrared pulses drive the A1 phonon in tellurium and compares this with three models. The measured contrast is solid: between 0.275 and 0.429 eV the phonon amplitude per unit fluence grows by a factor of a few at most, while the absorbed carrier density grows about two hundred times (B-07, C-01), and the two-Raman-tensor force with infinite lifetime does not follow the data (C-09). The proposed explanation is only partly established. A DFT transition-weighted model follows the points with a fitted 0.125 eV broadening that is not checked against the measured absorption, omits spin-orbit coupling and the non-resonant Raman force, and is not shown to be insensitive to these choices. The few-femtosecond lifetime read from that width is rated Unsupported (E-03); transition selectivity remains a candidate explanation, not an identified one (F-01).

**In plain language.** Light pulses make tellurium's atoms vibrate. The vibration does not get much stronger when the light starts being absorbed, which simple theories would not predict, and that observation looks sound. The proposed reason, based on which electrons are excited, fits the numbers but has not been shown to be the right one, and the very short lifetime taken from the fit is not demonstrated.

## 2. What the paper establishes

- A gap near 0.325 eV, penetration depths far larger than the probe depth, and linear fluence dependence below the gap (A-01, A-04, B-05).
- Oscillating traces with a dominant A1 mode at 3.6 THz, and a late-rising, several-fold smaller signal at 0.470 eV (B-01 to B-04).
- A weak rise of the A1 responsivity across the gap against a jump of about 200 times in carrier density (B-07, C-01).
- Disagreement of the two-tensor force, as parameterized, with the measured spectrum (C-09).
- A DFT displacement of about 0.75 pm that follows from the stated inputs, and a calculated force that changes sign near 0.47 eV within the model (C-03, E-05).
- Methods shown well: raw traces with backgrounds and residuals, pump spectra and beam profiles, mesh convergence and a symmetry check (A-06, E-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The few-femtosecond lifetime is not established (E-03)

The lifetime is hbar divided by a fitted Gaussian RMS width (0.125 eV, giving 5 fs; hbar over the FWHM would give 2 fs), with no uncertainty and no sensitivity test. The broadening is not applied to the absorption, which rises about 170-fold from 0.275 to 0.355 eV (Table S1; partly literature constants). Scattering at high carrier density could in principle broaden an excited sample without broadening the unexcited absorption, but one width is fitted across energies whose carrier density differs widely, and no density dependence is shown. The two works cited for short lifetimes study silicon under strong-field excitation [C-003, C-004]. Resolution: an independent dephasing or linewidth measurement, or a fit shown to hold when spin-orbit and a Raman term are included.

### 3.2 Major

#### I-2: The model fit does not show that the mechanism works (E-02, E-04)

The 0.29 eV FWHM exceeds the measured range and places transitions below the gap where the sample barely absorbs; the SM excludes those points from the fit, though the curve is drawn through them. The model has no spin-orbit coupling, which shapes the Te bands near the gap [C-007, C-010], and no Raman term, which the paper finds dominant below gap (Fig. S6a). The turnover from sign cancellation is a property of the model; the measured drop at 0.470 eV also affects the non-oscillatory signal, which the cancellation does not explain. Resolution: a spin-orbit calculation whose broadening is also compared with the absorption, with sensitivity to sigma shown.

#### I-3: Above-gap responsivities depend on the fit window (B-06)

At 0.358 and 0.429 eV the amplitude per fluence rises from about 0.9 to about 2 (1e-4 per mJ/cm2) across the measured fluences, and the linear range is barely resolved; a simple extrapolation to zero fluence gives about 0.7. The paper states the nonlinearity but gives no uncertainties or fit rule, and the model is fitted to values near 1.0. The contrast with carrier density survives. Resolution: more low-fluence points and slope against fit window.

#### I-4: The test of DECP is incomplete (C-02)

The carrier-density curve is scaled to the 0.275 eV point, where absorption is about two hundred times weaker than above gap and a non-resonant force is a natural driver. Above gap, the failure rests mainly on 0.429 against 0.470 eV, where the whole reflectivity signal falls about five-fold at equal absorption. Total carrier density alone does not describe the data; how much of DECP fails is open. Resolution: a two-channel fit and a sensitivity control across 0.429-0.470 eV.

#### I-5: Transition selectivity is a candidate, not an identified cause (F-01, F-05)

The data show that total carrier density does not by itself set the A1 amplitude. They do not single out transition selectivity: the support is the model of I-2, and no pulse-duration, phase or polarization test separates it from a Raman-plus-thermalized description or from a sensitivity change at 0.470 eV. Likewise, simple models misjudge the amplitude in Te, but prethermal causation and phase errors are not shown. Resolution: amplitude and phase against pulse duration, compared with a model that propagates the population.

#### I-6: Time-dependent evidence does not show a slow prethermal force (D-02)

The late background step is not tied to the A1 force by any fit, an oscillation is visible before it at 0.470 eV, and no independent time zero was measured at these wavelengths. Resolution: cross-correlation time zero at each wavelength.

## 4. Minor and cosmetic points

- A-02: the setups differ in spot and probe sizes as well as pulse duration.
- A-03: the second setup's vertical pump size (164-217 um) is below the stated > 250 um.
- A-05: timing checks do not cover 0.470 and 0.485 eV.
- B-05 (cosmetic): Fig. 2a, described as below the gap, includes 0.355 eV.
- C-04: the carrier-temperature dependence is asserted without data.
- C-05, C-07: cited numbers could not be read in the sources; amplitude definitions in the 50-fold comparison are not stated.
- C-08: the two-Raman rise is about 80 times, not 10.
- E-06, E-07: the apparent phase inversion equals, within reading accuracy, the offset of the two background steps; agreement with the sign-inverted point rests on it.
- E-08: the SM calls the scale the only fitted quantity, but sigma is fitted too (as p. 5 says).
- F-02: the cited short times are for strongly driven silicon, and one source attributes its value mainly to electron-atom scattering.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Zeiger et al. and Dogadov et al. support their use; Waldecker et al. supports the WSe2 example and Qu et al. (preprint) the perovskite example; Stevens et al. supports the framework (equations not seen). Wörle et al. and Schultze et al. support short scattering times only in part, for silicon in other regimes. The numbers taken from Johnson et al. and Hunsche et al. could not be checked beyond the abstracts.

## 7. Methods

Sound: fluence from measured spot sizes, pointing checks, uniform Fourier processing, transmission analysis with multiple reflections. Gaps: no uncertainties, no same-energy cross-check of the two setups, no independent time zero, superlinear fluence data fitted linearly, no control at the settings where the whole signal drops, a force model without spin-orbit or sensitivity tests, data on request only.

## 8. What would settle the open questions

1. **(Resolves the Critical issue)** An independent measure of dephasing time, and a spin-orbit-inclusive force calculation whose broadening is compared with the measured absorption.
2. A1 amplitude and phase against pulse duration and photon energy from 0.36 to 0.49 eV with cross-correlation time zero.
3. Interleaved 0.429 and 0.470 eV measurements with a reference sample.
4. Low-fluence series with error bars at all energies.
5. Release of the raw traces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: A1 amplitude rises only weakly across the gap | established |
| C-02: DECP is not accurate for the data | established in part |
| C-09: two-Raman force disagrees | established |
| E-02: prethermal force reproduces the spectrum | established in part |
| E-03: excited-state lifetime of a few fs | not established |
| F-01: transition selectivity is a key factor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | band gap from transmission | 1 | Supported | none | High |
| A-02 | setups differ only in pulse duration | 1 | Contradicted | Minor | High |
| A-03 | pump spot and homogeneity | 1 | Partially Supported | Minor | High |
| A-04 | penetration depth and surface density | 1 | Supported | none | High |
| A-05 | bounds on timing variation | 2 | Partially Supported | Minor | High |
| A-06 | uniform Fourier processing | 1 | Supported | none | Medium |
| B-01 | prompt rise and damped oscillations | 1 | Supported | none | High |
| B-02 | five-fold smaller signal at 0.470 eV | 2 | Supported | none | High |
| B-03 | delayed background rise | 1 | Supported | none | Medium |
| B-04 | A1, E-prime, E-double-prime peaks | 1 | Supported | none | High |
| B-05 | linear fluence dependence below the gap | 1 | Supported | none | High |
| B-06 | linearity at 0.358 and 0.429 eV | 2 | Partially Supported | Major | Medium |
| B-07 | weak increase across the gap | 2 | Supported | none | High |
| B-08 | weak enhancement then strong decrease | 2 | Supported | none | Medium |
| C-01 | carrier density jumps, responsivity does not | 1 | Supported | none | High |
| C-02 | DECP is not an accurate model | 2 | Partially Supported | Major | Medium |
| C-03 | DFT quasi-equilibrium displacement | 1 | Supported | none | High |
| C-04 | weak carrier-temperature dependence | 1 | Unsupported | Minor | High |
| C-05 | agreement with x-ray shift | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | DECP displacement equals amplitude | 1 | Supported | none | High |
| C-07 | 50 times smaller than at 1.5 eV | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | size of the two-Raman rise | 1 | Contradicted | Minor | High |
| C-09 | two-Raman force disagrees with data | 2 | Supported | none | High |
| D-01 | slow force suppresses the oscillation | 1 | Supported | none | High |
| D-02 | slow background supports thermalization | 2 | Unsupported | Major | Medium |
| E-01 | first-order force expression | 1 | Supported | none | High |
| E-02 | model reproduces spectral dependence | 2 | Partially Supported | Major | Medium |
| E-03 | few-fs excited-state lifetime | 3 | Unsupported | Critical | Medium |
| E-04 | suppression from deformation-potential balance | 2 | Partially Supported | Major | Medium |
| E-05 | calculated sign change near 0.47 eV | 2 | Supported | none | High |
| E-06 | apparent phase inversion at 0.485 eV | 3 | Unsupported | Minor | Medium |
| E-07 | model follows sign-inverted point | 2 | Unsupported | Minor | Medium |
| E-08 | predictions rather than fit constraints | 2 | Contradicted | Minor | High |
| E-09 | mesh convergence at 0.15 eV | 1 | Supported | none | Medium |
| E-10 | agreement with earlier DFT | 1 | Supported | none | Medium |
| F-01 | transition selectivity is a key factor | 3 | Partially Supported | Major | Medium |
| F-02 | short lifetimes reported elsewhere | 2 | Partially Supported | Minor | Medium |
| F-03 | XUV work on band dependence | 1 | Supported | none | High |
| F-04 | momentum dependence in WSe2 | 1 | Supported | none | High |
| F-05 | prethermal effects and wrong estimates | 2 | Partially Supported | Major | Medium |
| F-06 | momentum dependence in perovskites | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Johnson et al. 2009 | abstract | unverified |
| C-002 | Hunsche et al. 1995 | abstract | unverified |
| C-003 | Wörle et al. 2021 | full_text | confirmed |
| C-004 | Schultze et al. 2014 | abstract | confirmed |
| C-005 | Zeiger et al. 1992 | abstract | confirmed |
| C-006 | Stevens et al. 2002 | abstract | confirmed |
| C-007 | Hirayama et al. 2015 | full_text | confirmed |
| C-008 | Dogadov et al. 2026 | full_text | confirmed |
| C-009 | Waldecker et al. 2017 | full_text | confirmed |
| C-010 | Li 2020, Te nanowire photoconductivity (arXiv:2006.08033) | full_text | corrected |
| C-011 | Qu et al. 2025 | full_text | confirmed |

## Appendix C: Limits of this review

Johnson, Hunsche, Stevens, Zeiger and Schultze were read only as abstracts (publisher or repository hosts were not reachable or the text is not open). Ref. [19] and the Palik optical constants were not opened. No raw data were available; values read from plots carry the stated reading uncertainties. No DFT calculation was rerun, so the effect of spin-orbit coupling on the force spectrum is not known.
