# Phase 5: Methods deep-dive

## Topic 1: Polarisation measurement and time base

**What the paper does.** Two wire grids select E_Y or E_XZ; a second grid at 45° feeds the ZnTe detector (p. 13; SI S1). The text of S1 describes "QWP" angles of 45° and 0°/90° for what p. 13 calls wire-grid polarisers.

**What standard practice requires.** Both components on a common delay axis, with the analyser calibration and the sign of each projection stated; Stokes parameters evaluated from the time traces or frequency by frequency. This is unverified judgement plus the definition of elliptical polarisation.

**Assessment.** gap. Fig. 2 and Fig. 3 differ by 0.16–0.18 ps in the relative delay. No time-zero, calibration or extinction data.

**Claims affected.** D-01 to D-12.

**What would close it.** Raw traces with delay-line positions, and a polariser calibration.

## Topic 2: Reduction to Stokes parameters

**What the paper does.** χ and ψ from two peak-to-peak amplitudes and one FFT phase (pp. 13–14); the frequency of the phase is not stated.

**What standard practice requires.** For a single-cycle pulse, frequency-resolved or time-integrated Stokes parameters, with uncertainties.

**Assessment.** gap. S1, S3, degrees of polarisation and χ are functions of the same three numbers, so their agreement is not independent evidence.

**Claims affected.** D-04, D-06, D-09, D-10.

**What would close it.** Frequency-resolved χ(f), ψ(f) with uncertainty.

## Topic 3: Controls for the gate effect and mechanism

**What the paper does.** E_XZ serves as an internal reference; a quarter-wave-plate fit at unstated geometry (SI S3).

**What standard practice requires.** Wave-plate and fluence dependence of each component under bias, and of the linear-pump signal [C-003, C-005]; helicity dependence of both components [C-004].

**Assessment.** gap. The internal reference is sound and argues against a common change of outcoupling. The mechanism is not isolated.

**Claims affected.** C-01, C-04, C-05, E-03, E-05.

**What would close it.** The listed dependences; a sub-gap pump.

## Topic 4: Carrier model and device characterisation

**What the paper does.** Measured capacitance and an assumed E_F, Fermi velocity and depletion/accumulation depths (SI S2, S7).

**What standard practice requires.** Gated transport on the film; internally consistent degeneracy and units.

**Assessment.** gap. C_ox units off by 10³; node degeneracy differs between S2, λ_TF and S9; Eq. S4 does not follow from S3; leakage and hysteresis not reported. The capacitance measurement itself is a sound step.

**Claims affected.** A-03, B-04, B-06, E-01, E-03, E-04.

**What would close it.** Hall data against gate voltage; corrected SI equations.

## Topic 5: Replication, uncertainty and data availability

**What the paper does.** One film and device; no error bars except on fit coefficients (Fig. S2b); no data or code statement.

**What standard practice requires.** Repeated sweeps, stated noise and uncertainty, data deposit.

**Assessment.** gap.

**Claims affected.** B-01, B-02, E-01, E-05.

**What would close it.** Repeats on at least one further device and deposited raw traces.

## Topic 6: Data shared with the earlier preprint

**What the paper does.** Panels such as Fig. 2a and S4 match panels of [20] [C-003].

**What standard practice requires.** Reused data identified, with sample.

**Assessment.** gap. The S4 match concerns which film the data are from.

**Claims affected.** A-05, C-07.

**What would close it.** A statement of provenance for each panel.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 5 |
| P-2 | uncertainties | departs | Topic 5; B-01 |
| P-3 | control for gate effect | not enough detail to tell | B-02; Topic 3 |
| P-4 | alternatives tested | departs | C-04; Topic 3 |
| P-5 | processing steps described | departs | Topics 1, 2 |
| P-6 | independent evidence | departs | D-09, D-10, E-05 |
| P-7 | internal consistency | departs | D-01, D-03, D-05, A-03 |
| P-8 | reuse and separate data | departs | C-07; Topic 6 |
| P-9 | repeats and sweeps | departs | Topic 5; B-07 |
| P-10 | common-time-base polarimetry | departs | D-01; Topic 1 |
| P-11 | helicity and angle dependence | departs | C-05; Topic 3 |
| P-12 | thermal currents under bias | departs | C-01; Topic 3 |
| P-13 | Floquet against other mechanisms | departs | A-06, C-04 |
| P-14 | Fermi level measured | departs | B-04; Topic 4 |

## Effect on verdicts

No verdict changed in this phase.
