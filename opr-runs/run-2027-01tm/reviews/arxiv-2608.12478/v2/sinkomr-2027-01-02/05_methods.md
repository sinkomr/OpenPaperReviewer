# Methods deep-dive

## Topic 1: STM/STS imaging and artefact controls

**What the paper does.** Line cuts and dI/dV maps on open-surface devices D1–D7; off-band maps (Fig. 4d,h,l); same-tip D6/D3 run (ED Fig. 7); current-setpoint series (ED Fig. 5); gate maps for charging (ED Fig. 10).

**What standard practice requires.** Controls where the effect should be absent, setpoint checks and a tip-height range wide enough to change tip gating (unverified judgement).

**Assessment.** Sound for the existence of the periodic contrast: the same-tip null, off-band maps and raw line-cut shifts are strong. Gap: the height series spans under 1 Å.

**Claims affected.** B-01, C-01, D-01, D-06, D-08

**What would close it.** Constant-height spectra over several ångström of retraction.

## Topic 2: Peak fitting and uncertainties

**What the paper does.** Two fitting schemes (SI 7) give a peak-to-peak renormalization with errors of 0.2–1.3 meV (ED Fig. 9).

**What standard practice requires.** Residuals or χ², and an error budget that includes tip, area and model choice (unverified judgement).

**Assessment.** Gap. Fits miss data by several mV in places (SI Figs. 6, 9); two tips on D3 differ by a factor of about 2.7; one quoted value (27.1 meV) is absent from the figure it cites.

**Claims affected.** C-03, C-04, C-06, C-07, C-08

**What would close it.** Published residuals, repeated line cuts per device with more than one tip, and the spread as the error bar in Fig. 5b.

## Topic 3: Samples, twist angle and θ series

**What the paper does.** Seven STM devices plus transport devices; θ from moiré wavelength and a strain fit (SI 1); hBN thickness 6–49 nm.

**What standard practice requires.** State mismatch and fit constants with uncertainties; a threshold needs points close on both sides (unverified judgement).

**Assessment.** Replication on each side of the contrast is a strength. Gap: no device between 0.52° and 1.22°, and the Methods mismatch (0.0163) does not reproduce the tabulated angle of D1.

**Claims affected.** A-03, B-03, F-02, F-03

**What would close it.** Devices at 0.6–1.1° and the extraction constants.

## Topic 4: Self-consistent modelling

**What the paper does.** Hartree calculation with relaxed structure; ε = 14; V1 = 20 meV (Methods) or 20–30 meV matched to experiment (SI 5); interlayer Coulomb decay neglected.

**What standard practice requires.** Layer-resolved Coulomb kernel exp(−d|l−l′||G|) [C-003] [C-004] [C-005]; parameters fixed independently before comparing amplitudes.

**Assessment.** Gap. The neglected factor is 0.42 at 14.1 nm and 0.23 at 8.4 nm; amplitude agreement uses adjusted parameters; no deformation-potential term [C-002]; the Fock result is not shown.

**Claims affected.** E-01, E-02, E-03, E-07, E-09, E-10, E-11, E-12

**What would close it.** Layer-resolved Hartree–Fock with fixed parameters, a deformation-potential estimate and a θ sweep.

## Topic 5: Consistency between STM and transport

**What the paper does.** Compares STM renormalization against θ with transport QAH plateaus from reference 30 (Fig. 5b).

**What standard practice requires.** Compare matched regimes (D, filling, gating, temperature).

**Assessment.** Gap. STM devices are single-gated, mostly at small |D| and 2–6 K; transport is dual-gated at large D and millikelvin [C-001]. The agreement is a shared θ dependence.

**Claims affected.** F-02, F-03, F-04

**What would close it.** Dual-gated STM or compressibility at ν = 1 and large D, at angles bracketing 1.1°.

## Topic 6: Availability of data and code

**What the paper does.** Data are available on reasonable request; no code is linked; Supplementary Movies 1 and 2 were not available to this review.

**What standard practice requires.** Deposited data and analysis code (unverified judgement).

**Assessment.** Gap. Fits and simulations cannot be rerun.

**Claims affected.** C-07, E-03

**What would close it.** Deposit spectra, fit scripts and simulation parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and movies availability | departs | Topic 6 |
| P-2 | Code and parameters availability | departs | Topic 6 |
| P-3 | Realistic headline uncertainties | departs | C-06; Topic 2 |
| P-4 | Uncertainty propagation to parameters | departs | A-03; Topic 3 |
| P-5 | Absent-effect comparison | complies | B-01; Topic 1 |
| P-6 | Selection protected against expectation | not enough detail to tell | F-02; no selection rule for line cuts |
| P-7 | Ordinary alternatives measured | departs | E-01 (corrugation); Topic 4 |
| P-8 | Processing described and robust | departs | C-07; Topic 2 |
| P-9 | Evidence proportionate for tier 3 | departs | E-01, E-09; Topic 4 |
| P-10 | Independent measurement types | departs | F-04; one technique plus model |
| P-11 | Conclusions match results | departs | B-03, F-05 |
| P-12 | Samples and values consistent | departs | C-03, C-08 |
| P-13 | Numbers recomputable | departs | A-03, C-02, C-03 |
| P-14 | Figures match text | departs | C-08, E-09 |
| P-15 | Panels show separate data | complies | D-01; no duplication seen in panels inspected |
| P-16 | Devices, regions, tips stated | departs | C-06; regions per tip not stated |
| P-17 | Scatter matches uncertainties | departs | C-06, C-07 |
| P-18 | Setpoint effects controlled | complies | D-05; Topic 1 |
| P-19 | Tip-height range adequate | departs | D-08 |
| P-20 | Twist and strain parameters stated | departs | A-03 |
| P-21 | Orbitals separated from energy cuts | departs | D-02 |
| P-22 | Layer dependence in Coulomb model | departs | E-02; Topic 4 |
| P-23 | Parameters fixed independently | departs | E-03; Topic 4 |

## Effect on verdicts

No verdict changed.
