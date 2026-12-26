# Methods deep-dive

## Topic 1: temperature-swept pump-probe magneto-optics

**What the paper does.** Records δθ(T) at fixed delays while warming at ≈1 K/min, by balanced polarimetry and lock-in (p. 9).

**What standard practice requires.** Sweeps repeated, thermometry reproducibility stated (judgement of this review).

**Assessment.** The design is sound and gives an observable a fixed-temperature trace cannot. Gap: number of sweeps, temperature reproducibility between sweeps (displacements of 0.1–0.5 K matter), lock-in modulation frequency and time constant are not stated.

**Claims affected.** C-05, C-06.

**What would close it.** Repeat sweeps of one delay across the whole session, with T50 and W of each.

## Topic 2: pre-pulse signal and reconstruction

**What the paper does.** Uses the −2 ps difference both as the width reference and, through its integral, as the unexcited profile Su (Methods).

**What standard practice requires.** Either subtraction of the pre-pulse signal or a demonstration that it does not matter (judgement of this review).

**Assessment.** Minor gap. The −2 ps signal is part of each positive-delay profile; matching displacement covers it in the heating comparison, and by this review's estimate it cannot explain the width at 1 ns (A-05). The integral argument is sound to first order in the temperature offset: ∫[S(T) − S(T+δ)] dT ≈ δ·S(T_low). This gives the shape of Su, but δ is unknown: normalizing the integral does not by itself fix κ in Sd = Su − κδθ, so the absolute demagnetization and suppression values (B-03, A-06, D-04) need a further calibration that the main text does not describe (possibly in Supplementary Note 7). Ratios, such as the recovery to a quarter of the peak and Fig. 3(e), do not depend on κ.

**Claims affected.** A-05, C-05, C-06.

**What would close it.** W(τ) after subtraction, and the amplitude of the −2 ps signal.

## Topic 3: edge analysis and uncertainties

**What the paper does.** Baseline, smoothing, normalization to the maximum, 80/20 crossings; erf fits as check (p. 9).

**What standard practice requires.** Stated parameters, and each uncertainty reported with how it was obtained [C-006].

**Assessment.** Definitions are clear and the mean width reproduces from the plotted points. Gap: smoothing not specified; single-delay uncertainties differ between Fig. 2(b)/4(a) and Fig. 2(e) by about 3.5 (C-03); fluence-series bars are several times smaller than delay-series bars.

**Claims affected.** C-03, C-05, C-06.

**What would close it.** State the kernel and error estimator; give Table S1.

## Topic 4: thermal and slowed-relaxation models

**What the paper does.** Shifts a reconstructed Su (Eq. 4); builds a linear and a nonlinear slowed model from delay-trace rates.

**What standard practice requires.** Inputs and predictions visible; inputs consistent with the data.

**Assessment.** Gap in what is shown. The premise (Eq. 3) is a clean, useful test. The predictions are only in the supplement; the thermal one could not be reproduced from the Fig. 1(d) curve (D-03, a calculation with stated assumptions); the trace recovery time (≈0.7 ns) and the sweep decay (1.4 ns) differ.

**Claims affected.** D-02, D-03, D-04, D-05, D-07, D-08, D-09.

**What would close it.** Publish Su, the model code and predicted profiles; state the trace fluence.

## Topic 5: spatial inhomogeneity of the excitation

**What the paper does.** Pump 200 µm, probe 80 µm; says tested depth and lateral temperature distributions change W by under 0.1 K (p. 10).

**What standard practice requires.** Quantify fluence variation over the probed volume.

**Assessment.** Partly addressed. For a Gaussian pump with 1/e² diameter 200 µm (assumed definition), the intensity at the probe radius of 40 µm is exp(−2·0.4²) = 0.73 of the peak: a spread of order a quarter. Its effect cannot be checked without the supplement; it would predict broadening that shrinks as the shift recovers, which is not what is seen, so it is unlikely to be the main cause.

**Claims affected.** D-05.

**What would close it.** Optical penetration depths and the modelled distributions.

## Topic 6: availability

**What the paper does.** Data and code on request, Zenodo on publication; no supplement in this version.

**What standard practice requires.** Deposit with identifier.

**Assessment.** Gap: the supplement holding the model tests is absent from the public version.

**Claims affected.** D-02 to D-09, E-02.

**What would close it.** Post the supplement, data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Processing described | not enough detail to tell | Topic 3 |
| P-3 | Robust to processing choices | not enough detail to tell | Topic 3; claim C-01 |
| P-4 | One value per quantity | departs | claims C-03, B-02 |
| P-5 | Numbers recomputable | complies | claims C-02, B-04, E-04 |
| P-6 | Sample and sweep numbers | departs | Topic 1 |
| P-7 | Scatter versus uncertainty | not enough detail to tell | claims C-03, C-05 |
| P-8 | Uncertainties and their origin | departs | Topic 3 |
| P-9 | Temperature, fluence calibration | not enough detail to tell | Topic 1 |
| P-10 | Control with effect absent | complies | claim A-04 |
| P-11 | Alternatives tested by measurement | departs | claim E-01 |
| P-12 | Independent lines of evidence | departs | claim E-01 |
| P-13 | Conclusions match results | departs | claims F-01, F-03 |
| P-14 | Pre-pulse signal handled | departs | claim A-05; Topic 2 |
| P-15 | Excitation inhomogeneity | not enough detail to tell | Topic 5 |
| P-16 | Orientation populations and strain | departs | claim E-01 |
| P-17 | Trace kinetics consistent | not enough detail to tell | claim D-07; Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed A-05 (see 07_verification.md).
