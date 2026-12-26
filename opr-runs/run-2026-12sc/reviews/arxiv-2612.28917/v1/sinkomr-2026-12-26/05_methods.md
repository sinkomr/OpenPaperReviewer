# Methods deep-dive

## Topic 1: Critical current and diode efficiency

**What the paper does.** Switching current from dV/dI for both bias signs, field rotated by split coils, η and its slope (p7–9).

**What standard practice requires.** Sweep rate, repeated switching statistics, a stated field offset and a check of Ic+(B) = Ic−(−B) (checklist judgement, P-24).

**Assessment.** Sound for the existence and angle dependence of the effect; the −20° near-null is a useful internal control. Gaps: no errors on Ic, no fit procedure for ηB, Bmax, Bc, and an unstated offset of about 0.02–0.04 T.

**Claims affected.** B-02, B-03, B-05.

**What would close it.** Fit descriptions, both sweep directions, offset correction.

## Topic 2: Second-harmonic magnetoresistance

**What the paper does.** Odd-in-B part of R2ω at 6.5 K, 2.5 µA, corrected for W resistance (p11).

**What standard practice requires.** Linearity in current as well as field [C-015]; separation of thermoelectric signals [C-009].

**Assessment.** Gap. One current, no phase, no frequency check, no circuit formula, a large zero-field R2ω left unexplained. Bismuth's large Nernst response [C-008] makes the thermal channel a live alternative.

**Claims affected.** C-01, C-02, C-03, D-01, F-03.

**What would close it.** Current series (R2ω ∝ I), harmonic phase, a thermal-gradient control, and the circuit model.

## Topic 3: Geometry: which piece of wire is measured

**What the paper does.** Asymmetric two-segment SQUID; Ic from the short segment, BMR mainly from the long one (p7, p11).

**What standard practice requires.** Comparison of two responses on the same element, or a stated correction and sign convention.

**Assessment.** Gap: different segments, opposite current direction along the wire (Fig. 2a). The paper notes that the two regimes favour different lengths (p6).

**Claims affected.** D-01, F-01.

**What would close it.** Contact each segment separately.

## Topic 4: Alternatives to a Zeeman and spin mechanism

**What the paper does.** Estimates self-field and inductance, dismisses flux interference, models Zeeman phases only (p9–10); the appendix allows orbital phases (B1).

**What standard practice requires.** Flux-phase diodes need no spin physics when current-phase relations are skewed and channels unequal [C-013, C-014].

**Assessment.** Gap. Orbital phases are about 30 times larger than Zeeman phases for channels 0.2 µm apart, and the decay-field anisotropy follows the wire geometry rather than the spin axis.

**Claims affected.** B-06, B-09, E-05, F-01.

**What would close it.** Rotation in the plane normal to the wire and a model including channel positions.

## Topic 5: Interference model

**What the paper does.** Random sawtooth channels, helicity imbalance, self-consistent phase (Eq. 25, App. B).

**What standard practice requires.** Stated distributions, parameters in physical units, and comparison with data on the same axes.

**Assessment.** The symmetry analysis (B1) is sound. Gaps: parameters vary between figures (N from 60 to 300), no axis in tesla, the quoted 0.6 T does not follow, α is assumed, no code.

**Claims affected.** E-01, E-05, F-02.

**What would close it.** One parameter set, code, data overlaid in tesla.

## Topic 6: Crystallography

**What the paper does.** TEM/STEM and EDX on sections of S1 and S2 after transport (p14–16).

**What standard practice requires.** Orientation from lattice images tied to the device frame.

**Assessment.** Sound; the caveats (sections outside contacts, twin, oxide) are visible and partly stated.

**Claims affected.** A-01, F-04.

**What would close it.** Nothing further needed.

## Topic 7: Replication, consistency and availability

**What the paper does.** One device in both states, two more in the superconducting state.

**What standard practice requires.** Device count per claim, consistent values, data availability.

**Assessment.** Gap: S4 absent; γ, ηB(S2), Bc and the out-of-plane ratio differ between text and figures; Fig. 13 caption calls an S2 image S1; p15 gives Bi2O3 with "2 oxygen atoms per 3 bismuth atoms"; no data statement.

**Claims affected.** A-03, B-03, B-10, C-02, D-03.

**What would close it.** A consistency pass and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | reproducible analysis | departs | Topic 5; E-02 |
| P-3 | uncertainties stated | departs | B-03, D-01 |
| P-4 | uncertainty propagation | departs | C-02, E-07 |
| P-5 | calibration and offsets | not enough detail to tell | Topic 1 |
| P-6 | null comparison | complies (diode −20°); departs (BMR heating) | B-01, C-01 |
| P-7 | blind analysis | not enough detail to tell | Topic 1 |
| P-8 | alternatives measured | departs | Topic 4 |
| P-9 | processing described | departs | Topic 1 |
| P-10 | raw data | complies (Fig. 17a) | C-03 |
| P-11 | processing robustness | not enough detail to tell | B-05, D-04 |
| P-12 | tier-3 evidence | departs | F-01, F-02 |
| P-13 | independent evidence | departs | F-01 |
| P-14 | conclusions match results | departs | F-03, F-05 |
| P-15 | values against limits | complies (channel current consistent with N of order 10²) | F-02 |
| P-16 | device and repeat numbers | departs | D-05 |
| P-17 | effect sizes with uncertainty | departs | D-01 |
| P-18 | choices disclosed | not enough detail to tell | D-05 |
| P-19 | scatter fits noise | complies | B-05 |
| P-20 | same samples and values | departs | A-03, Topic 7 |
| P-21 | recomputable numbers | departs | E-01, B-08 |
| P-22 | figures match text | departs | B-07, B-09, C-03 |
| P-23 | separate data distinct | complies (no duplication seen; Fig. 16b and 17b replot earlier curves, labelled) | Topic 7 |
| P-24 | time-reversal check and offset | departs | B-02 |
| P-25 | orbital phases excluded | departs | B-09 |
| P-26 | current scaling of 2ω | departs | C-01 |
| P-27 | thermoelectric exclusion | departs | C-01 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in `07_verification.md`.
