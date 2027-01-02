# Phase 5: Methods deep-dive

## Topic 1: Phase-sensitive displacement imaging

**What the paper does.** Fits first-harmonic images with gradients of the dc image; sets the lock-in phase on a vortex-free line (pp. 3–4; Supp. Note 3).

**What standard practice requires.** The relation between field and displacement and the phase convention, with signs [C-001].

**Assessment.** Sound, with one gap: the printed signs do not give positive work from the Fig. 1 values.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** State the quadrature convention.

## Topic 2: Force and work calibration, uncertainty

**What the paper does.** F = Φ₀J from a thin-strip formula; W = π cos θ F l_oop (pp. 3–4).

**What standard practice requires.** Uncertainty on F, θ and l_oop carried to W.

**Assessment.** Gap: no uncertainty on any work or force value; θ shown for one vortex only; the strip formula assumes Λ (1.7 µm) much smaller than the width (10 µm).

**Claims affected.** A-04, B-04, C-04.

**What would close it.** Table per well of position, θ, force calibration and uncertainty.

## Topic 3: Controls

**What the paper does.** Phase reference (Supp. Fig. 1), tilted-well null (Supp. Fig. 4), undriven noise (Supp. Figs. 2, 6), DC-tilt variation (Supp. Fig. 8), tip-force measurement (Supp. Fig. 9).

**What standard practice requires.** A case where the effect should be absent.

**Assessment.** Sound.

**Claims affected.** A-04, A-05, A-06, A-08, C-07.

**What would close it.** Nothing needed.

## Topic 4: Stochastic-resonance fits

**What the paper does.** Fits r_k and l₀ per well with Eqs. (1), (2); compares with noise spectra.

**What standard practice requires.** Formulae matching the measured geometry, and fit details.

**Assessment.** Mostly sound. Eq. (1) is misprinted; the formulae omit cos θ; fit procedure and forces per curve are not given.

**Claims affected.** C-03, C-04, C-08.

**What would close it.** Refit with F cos θ and list the forces.

## Topic 5: Simulation and erasure calculation

**What the paper does.** 1D two-Lorentzian potential, Kramers hops with r₀ = 10¹² Hz, instantaneous intrawell relaxation, heat counted at hops (p. 10; Supp. Table 1); single-shot quarter cycle for well #3 (p. 9).

**What standard practice requires.** Inputs that reproduce the measured landscape; cost with success probability, against the finite-time bound [C-010].

**Assessment.** Reproducible from the stated parameters: the review's two-state model returns E_b and the Fig. 6b curve. Gap: the #3 and #4 separations do not match the measured displacements (unless projection on the force explains it); only one well is used for erasure; no success probability; no viscous time scale.

**Claims affected.** C-05, C-06, D-03, D-04, E-04.

**What would close it.** Refitted potentials, erasure for all wells with error rates.

### Review's calculation

Two-state master equation, occupation p of the initially wrong well, dp/dt = −k_ab p + k_ba (1−p), k = r₀ exp(−ΔE_barrier/k_BT), F(t) = F_max sin(2πft) over a quarter period, heat = Σ (V_a − V_b) × (probability moved), T = 4.2 K, minima and barrier found on a 0.01 nm grid from the Supp. Table 1 potential. Results in units of k_BT ln2: well #3 (174 fN) 1.0, 2.6, 5.3, 8.5, 9.5, 11.8, 12.3 at 1 Hz, 0.1, 1, 10, 20, 100, 150 kHz; 150 kHz for #1 (300 fN) 230, #2 (200 fN) 55, #4 (95 fN) 9.6. Well #3 at 250 MHz: wrong-state probability 0.50 at 174 fN, 0.25 at 300 fN, 0.008 at 350 fN (26.7), 1.5e-9 at 400 fN (28.1). Limits: the model omits viscous transit and assumes their Kramers prefactor. Minima: ±32.8, ±19.3, ±3.47, ±6.36 nm for #1–#4; barriers 7.46, 2.45, 1.20, 1.08 ×10⁻²¹ J (Supp. Table 1: 7.5, 2.5, 1.2, 1.1).

## Topic 6: Sampling and statistics

**What the paper does.** Ten double wells on one Nb bridge as far as stated; different wells appear in different figures.

**What standard practice requires.** How wells were chosen, how many examined, cycles averaged.

**Assessment.** Gap: selection rule and number of wells examined are not stated. Ten wells with similar behaviour is a good sample for a single-vortex experiment.

**Claims affected.** B-02, C-07.

**What would close it.** A statement of selection and averaging.

## Topic 7: Availability

**What the paper does.** Data and MATLAB analysis scripts stated as deposited (Zenodo 10.5281/zenodo.21875779; one open archive of about 1 GB, not downloaded). The simulation code is not mentioned separately.

**What standard practice requires.** Data and code behind the main results.

**Assessment.** Sound for data; contents not checked.

**Claims affected.** None.

**What would close it.** Confirm the simulation code is in the archive.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | complies | Topic 7 |
| P-2 | Code available | not enough detail to tell | Topic 7 |
| P-3 | Uncertainty on headline values | departs | Topic 2 |
| P-4 | Uncertainty propagated | departs | Topic 2 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Null control | complies | Topic 3 |
| P-7 | Selection of wells | departs | Topic 6 |
| P-8 | Alternatives tested | complies | A-04, C-07 |
| P-9 | Processing described | not enough detail to tell | Topics 1, 4 |
| P-10 | Raw data available | complies | Topic 7 |
| P-11 | Robustness to choices | complies | A-06; fits C-04 |
| P-12 | Evidence proportionate | departs | D-03, E-04 |
| P-13 | Independent evidence | complies | C-08, D-01 |
| P-14 | Conclusions match results | departs | D-03, E-04 |
| P-15 | Values past a limit | complies | D-02, D-06 |
| P-16 | Values consistent | departs | B-02, E-03, C-05 |
| P-17 | Numbers recomputable | departs | C-03, D-04, E-03 |
| P-18 | Figures match text | departs | B-01, B-03, C-05 |
| P-19 | Separate data separate | complies | Figs. 4, 5 and Supp. 5 inspected; no repeats seen |
| P-20 | Units of replication | departs | Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | Topic 2 |
| P-22 | Analysis choices disclosed | not enough detail to tell | Fig. 5 caption states omitted points; Topic 6 |
| P-23 | Scatter fits noise | complies | noise floor visible, Fig. 4c,g |
| P-24 | Sign convention stated | departs | A-03 |
| P-25 | Two-state response separated | complies | C-07 |
| P-26 | Projection angle in formulae | departs | C-04 |
| P-27 | Inputs match measured landscape | departs | C-05 |
| P-28 | Erasure success and bound | departs | D-03, E-04 |
| P-29 | Retention with energy | departs | E-05 |

## Effect on verdicts

No verdict changed.
