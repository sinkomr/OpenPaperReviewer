# Phase 5: Methods

## Topic 1: Pulse resolution measurement

**What the paper does.** Attenuated pulsed lasers, optimal filtering, Gaussian fits, calibration from photon-number peaks (Figs. 3-5).

**What standard practice requires.** The same, plus a baseline width from noise records processed identically, as de Visser et al. report [C-002].

**Assessment.** Peak widths: sound. Gap: the zero-photon widths are shown but not discussed, and in Fig. 4 the zero-photon peak is broader than the one-photon peak. Filter, calibration function, trigger and cuts are not described.

**Claims affected.** B-01, B-04, B-05, C-01, C-03, C-04.

**What would close it.** Description of the pipeline; baseline widths from random triggers for all three devices; repeat runs.

## Topic 2: Small-signal characterization and noise

**What the paper does.** IV curves, heat capacity from decay time, complex impedance, noise from 200 traces (Sec. III A, Supplement A).

**What standard practice requires.** Impedance-derived responsivity and a noise model compared with data, as in Hattori et al. [C-001].

**Assessment.** Sound for TES MC: Fig. 2 agrees with the model; loop gains in Table I follow from G, Tc, n and α at Tb = 50 mK; ∆E_noise = 21 meV is reproduced from Fig. 2. Gaps: no spectra or impedance fits for M and S; no uncertainties; τ_calc does not follow from Eq. A6 and Table I (A-03). Eq. A10 as printed does not give the shunt noise: with the responsivity of the same single-block circuit, a shunt voltage noise gives 4 kB T_sh R_L I0² (L-1)² (1+ω²τ_I²)|s_I|²/L², whereas A10 lacks (L-1)² (about 2.8 × 10³ for L = 54), uses τ for τ_I, and carries a factor (1+2β). This follows from the shunt-noise expression 4kT_sh R_sh/|Z+R_L+iωL|² given in [C-001]. The plotted shunt curve (≈ 0.14 pA/√Hz) has the size expected from the correct expression, so it reads as a misprint.

**Claims affected.** A-02, A-03, C-01.

**What would close it.** Corrected Eq. A10; the inputs used for τ_calc; spectra and fits for all devices.

## Topic 3: Phonon-escape model

**What the paper does.** Eq. 1 with κ and J interpolated between literature bare-Si values and zero (Fig. 7).

**What standard practice requires.** Sourced inputs with units, an independent check of the collected fraction, separation of noise from intrinsic broadening [C-002].

**Assessment.** Gap. The bands are reproducible (J0 = 1.22 meV, ξ = 1+2β, F = 0.5; the last two inferred). J is called unitless but must carry energy units (µeV). "Percent trapping" is an interpolation parameter. κ is not measured, although the pulse energy from electrothermal feedback could give it. No uncertainty or sensitivity to κ0 and J0 is given.

**Claims affected.** C-04, C-05, B-06, D-08.

**What would close it.** Measured κ per device; resolution against photon energy at fixed bias to fit J.

## Topic 4: Design comparison and statistics

**What the paper does.** Compares three devices, one of each design (Table I).

**What standard practice requires.** Several devices per design or repeated cooldowns when differences of a few meV carry the conclusion (review judgement).

**Assessment.** Gap. The substrate-to-membrane difference is large; the cut-out step (6 meV) is within what the noise difference alone gives.

**Claims affected.** A-04, B-02, C-05, C-06, C-08, D-01.

**What would close it.** Replicates.

## Topic 5: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Pulse records, noise spectra and analysis code, or a statement on access.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit of pulse-height data and spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | B-01, A-04; Topic 4 |
| P-3 | Zero-photon null behaviour | departs | C-01; Topic 1 |
| P-4 | Processing described | not enough detail to tell | Topic 1 |
| P-5 | Evidence proportionate to claims | departs | C-04, D-01, D-02 |
| P-6 | Internal agreement | departs | A-03, B-05, C-06; Topic 2 |
| P-7 | Replication | departs | Topic 4 |
| P-8 | Baseline against noise integral | departs | C-01, C-03 |
| P-9 | Time constant from formula | departs | A-03 |
| P-10 | Noise integral reproduces value | complies | C-01; Topic 2 |
| P-11 | Phonon inputs and separation | departs | C-04; Topic 3 |

## Effect on verdicts

No verdict changed.
