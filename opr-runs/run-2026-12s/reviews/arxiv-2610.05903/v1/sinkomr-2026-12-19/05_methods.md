# Phase 5: Methods deep-dive

## Topic 1: Lock-in impedance measurement of L(I, T)

**What the paper does.** Zim of the strip is measured with a lock-in amplifier at 0.3 to 1 MHz, excitation 20 to 100 mV through 2 kΩ (10 to 50 µA), L = Zim/(2πf); a 1 Ω shunt prevents switching; Zim ∝ f and amplitude independence are stated as verified (App. A, p. 5); Fig. 3 uses f = 0.3 MHz and Iac = 30 µA.

**What standard practice requires.** Small-signal conditions at a given dc bias, and a statement of the resistive part of the impedance [C-004]; the group's earlier paper reports the real part and uses four-point contacts [C-002].

**Assessment.** Gap. The peak width (FWHM ≈ 99 µA at 3 K, a Phase 7 correction of 74 µA) is of the same order as the peak-to-peak excitation (60 µA, ratio 0.6), the amplitude test is asserted and not shown, Zre(I) is not shown, the dc bias circuit and its current accuracy are not described, the 1 Ω shunt in parallel with the strip changes the measured imaginary part by about (X/R)² ≈ 0.5% at the peak (X = 2πfL ≈ 0.068 Ω for L = 36 nH at 0.3 MHz, R = 1 Ω), which is negligible, and the paper reports test runs with and without it, and the sweep direction and rate are not stated. What is sound: Zim ∝ f is checked, the signals are well above the 20 nV noise (17.6 nV per pH, computed in E-05), and the peak is reproduced in three strips.

**Claims affected.** A-04, B-01, C-03, E-05.

**What would close it.** Zim and Zre versus ac amplitude at the peak bias; the bias circuit; up and down sweeps.

## Topic 2: Geometric inductance and two-coil normalisation

**What the paper does.** Lg is the single fit parameter in matching the normalised impedance-derived Lk(T) to the two-coil curve, normalised at 1 K (Fig. 4, Table I): 2.4 nH, 2.2 nH (±0.1 in the text, ±0.2 in Table I).

**What standard practice requires.** An independent estimate or a stated fit uncertainty (P-26, unverified judgement; [C-002] computes Lg from the strip geometry).

**Assessment.** Gap. The normalisation point (1 K) lies in the noisiest part of Fig. 4 (scatter ±0.15 to 0.2), Lg is nearly equal for strips of length 0.5 and 3 mm so it is not simply the strip, and the two-coil result for an unpatterned film is transferred to a 1.6 µm etched strip. The 50-fold ratio in B-01 is robust to these (total L changes 12-fold; ratio at least about 30 for Lg and baseline ±, and 49 to 57 by the two-technique route), but its quoted uncertainty is not.

**Claims affected.** A-03, B-01, C-08, D-03.

**What would close it.** The fit uncertainty on Lg, and an independent estimate of it.

## Topic 3: Devices and replication

**What the paper does.** Three strips (Table I) of one nominal bilayer; the 50-fold figure, Fig. 3 and the Usadel comparison are for Smed only; Swide shows ≈ 33 to 44 (D-03); Snarr is dominated by bank inductance. Tc is defined by R = R(20 K)/2.

**What standard practice requires.** Replication on independent devices and fabrication runs (P-19); a single-layer control (P-6).

**Assessment.** Gap. The number of runs is not stated, there is no single-layer NbN control and no Al-thickness series. What is sound: the effect appears in strips of three widths with I* ∝ w and T* within ≈ 0.3 K.

**Claims affected.** B-01, C-01, C-03, D-01.

**What would close it.** A single-layer NbN strip from the same run and a second run.

## Topic 4: Usadel model and its parameters

**What the paper does.** 1D Usadel equations, zero interface barrier, dS = 6.3 ξc, dN = 4.8 ξc, DN/DS = 83, NN/NS = 0.6, TcN = 0.12 Tc0, DS = 0.5 cm²/s fitted through Lk(T) (Fig. 4 inset); the unit conversions are consistent (ξc = 6.18 nm recomputed, DN/DS = 50/0.6 = 83).

**What standard practice requires.** The sensitivity of model outputs to the unmeasured inputs [C-001]: T* shifts with dN and with barrier transparency; DN/DS ≳ 20 is needed.

**Assessment.** Gap. NN/NS and TcN are not sourced, the barrier is set to zero, the observed T* is 28% below the model's (4.15 to 4.2 K) and no sensitivity to the barrier is given (a finite barrier lowers T*, [C-001]), and no model I*(T) or peak height is overlaid. The fit of Lk(T) fixes DS only; the inset agreement is for a normalised curve with one parameter.

**Claims affected.** C-01, C-03, C-04, C-05.

**What would close it.** An overlay of model and data with parameter sensitivity.

## Topic 5: Consistency between techniques and derived quantities

**What the paper does.** Lk,sq(1 K) = 1.1 pH gives Λ = 0.9 µm (recomputed: 1.1e-12/1.2566e-6 = 0.875 µm), consistent with a dirty-limit estimate for NbN in parallel with Al (≈ 1.5 pH). q(I) from ∫Lk dI gives qξc = 0.22 (recomputed in Phase 7 from the vector data) against 0.22 stated. Lk,sq(0) at 3 K = 2 pH (impedance) against 1.1/0.55 = 2.0 pH (Table I and Fig. 4).

**What standard practice requires.** Agreement of quantities obtained by different routes.

**Assessment.** Sound. These agree. One mild tension: Λ(3.1 K) = 2.1 µm for Swide (p. 6) corresponds to Lk,sq = 2.6 pH, while Smed has 2.0 pH at 3 K and Fig. 4 puts both strips on the same curve; the difference is within the reading uncertainty of Fig. 4 (ratio 0.5 vs 0.43).

**Claims affected.** B-01, C-04, C-08.

**What would close it.** Table of Lk,sq(T) for each strip.

## Topic 6: Temperature, current and critical-current measurements

**What the paper does.** Impedance in a pulse-tube cryostat to 1.0 K; transport in a GM cryocooler to 2.6 K; Ic from four-probe I-V curves; temperatures quoted to 0.1 K; thermometer type, calibration and stability are not described.

**What standard practice requires.** Thermometer calibration and stability stated, especially where dLk/dT = −0.5 pH/mK (P-5).

**Assessment.** Gap. T* ≈ 3 K, the headline temperature, rests on a temperature axis whose thermometry is not described, and the Ic(T) insets mix data from two cryostats. The Ic criterion is not given. Inset of Fig. 2a gives Ic → 0 at ≈ 8.8 K against Tc = 9.5 K in Table I, which is not explained.

**Claims affected.** B-02, B-06, E-03, E-05.

**What would close it.** Thermometry description and a common Ic definition.

## Topic 7: Availability

**What the paper does.** No data or code statement. The model is described in App. B with its numerical scheme and parameters.

**Assessment.** Gap. The data behind Figs. 2 to 6 are not available as stated; the model is described well enough to be repeated apart from the unsourced inputs.

**Claims affected.** all.

**What would close it.** A data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | A-03; Topics 2, 4 |
| P-3 | Uncertainties on headline quantities | departs | B-01; A-03; C-04 |
| P-4 | Uncertainty propagation | departs | B-01; A-03 |
| P-5 | Calibration described | departs | Topic 6 |
| P-6 | Control measured | departs | C-01; Topic 3 |
| P-7 | Alternatives tested | departs | C-01; C-03; C-06 |
| P-8 | Processing steps described | complies | A-03; C-08; Topic 2 |
| P-9 | Unprocessed data shown | departs | A-04; Topic 1 |
| P-10 | Robustness to processing | not enough detail to tell | C-08; B-01 |
| P-11 | Evidence for tier 3 | departs | B-01 |
| P-12 | Independent lines of evidence | complies | B-01 (two strips, two techniques for Lk(T)); C-01 (no) |
| P-13 | Conclusions matched to results | departs | E-06; C-03; E-03 |
| P-14 | Values beyond limits | complies | C-03; E-03 (no value beyond a limit; discrepancies stated) |
| P-15 | Consistent samples and values | departs | A-03; D-02 |
| P-16 | Recomputable numbers | complies | B-01; C-08; E-05; Topic 5 |
| P-17 | Figures show what text says | complies | B-03; B-04; E-04 |
| P-18 | Separate panels are separate data | complies | Figs. 2 to 6 appear distinct (different noise) |
| P-19 | Independent devices | departs | Topic 3 |
| P-20 | Effect sizes with uncertainties | departs | B-01 |
| P-21 | Selection disclosed | not enough detail to tell | Fig. 2 shows many temperatures; 3 K choice is the maximum |
| P-22 | Scatter consistent with noise | complies | Fig. 3b (≈ 1 to 2 pH) against 1 pH stated |
| P-23 | Small-signal and Zre | departs | A-04; Topic 1 |
| P-24 | Comparison with earlier values and control | complies | E-01; E-02 (comparators read; control absent) |
| P-25 | Model parameter sensitivity | departs | C-01; Topic 4 |
| P-26 | Lg independent determination | departs | A-03; Topic 2 |
| P-27 | Device-level measurements for applications | departs | E-06; E-07; E-08; E-10 |

## Effect on verdicts

Phase 7 changed three severities or verdicts (log in 07_verification.md): C-03 Major to Minor and no longer headline (the paper states its discrepancies beside the claim, and the sentence is not in the abstract); C-04 and C-05 to Supported (recomputed q positions and the qualitative evolution agree with the model).
