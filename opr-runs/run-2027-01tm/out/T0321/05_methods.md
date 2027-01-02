# Phase 5: Methods deep-dive

## Topic 1: Samples and controls
**What the paper does.** One 150 nm BSTS flake and one BSTS/InO device, with a bare InO film (Figs. 1–5). The number of devices is not stated.
**What standard practice requires.** A comparison where the effect should be absent.
**Assessment.** Gap. Bare-BSTS R(T) starts at about 2.7 K, above the 2 K onset; there is no bare-BSTS dI/dV and no non-topological control. It is not said whether bare and bilayer data are one flake. The bare InO curve extends below the stated 1.5 K base temperature, so it comes from another run or system, which should be stated. Fig. 3 does provide a real bare/bilayer comparison of the gate response.
**Claims affected.** B-03, C-05, C-06, D-02.
**What would close it.** R(T) and dI/dV of the same flake before deposition, down to 1.5 K; a second device.

## Topic 2: Differential conductance measurement
**What the paper does.** Source meter plus SR830 lock-in (p. 2).
**What standard practice requires.** Terminal configuration, excitation amplitude and current-bias scheme; thermal limit on feature width [C-009]; exclusion of critical-current artefacts [C-010].
**Assessment.** Gap. Configuration, amplitude and circuit are not given. dI/dV is 2.3–2.8 mS (360–440 Ω) while Rs is about 1 kΩ, and no geometry is given to connect them. Peaks are far narrower than 3.5 kBT. The traces themselves are dense, and the noise of different gate settings is independent, and the peaks reproduce between them.
**Claims affected.** D-02, E-05.
**What would close it.** Four-terminal dV/dI against DC current, magnetic field and lock-in amplitude.

## Topic 3: Gate dependence and consistency between techniques
**What the paper does.** Fig. 3 gives Rs(Vg); Fig. 4 gives dI/dV at seven gates.
**What standard practice requires.** The two agree at zero bias.
**Assessment.** Mostly sound. Zero-bias conductance relative to −75 V (1.03, 1.01, 1, 1.02, 1.04 for −135 to 0 V) follows 1/Rs from Fig. 3 (1.03, 1.01, 1, 1.01, 1.05). At 35 and 70 V it is 1.20 and 1.23 against 1.09 and 1.11, a difference the paper does not discuss (sweep history is one possibility).
**Claims affected.** none.
**What would close it.** Stated sweep protocol.

## Topic 4: Length analysis
**What the paper does.** Converts a spacing into LN and LS (p. 4).
**What standard practice requires.** Defined peak positions, an index plot and uncertainties (P-2).
**Assessment.** Gap: the spacing is undefined and does not match Fig. 4, the formulas are identical, and no uncertainty is given.
**Claims affected.** E-01, E-03, E-04.
**What would close it.** Peak table, fit to Eq. (1) or a linear index fit, propagated vF range.

## Topic 5: Temperature series
**What the paper does.** Five temperatures at Vg = −170 V (Fig. 5).
**What standard practice requires.** Enough points to locate a disappearance temperature.
**Assessment.** Gap: nothing between 7.5 and 15 K; Vg = −170 V is outside the set of Fig. 4. The figure itself is clear and shows the disappearance of the peaks.
**Claims affected.** F-01 to F-04.
**What would close it.** Finer temperature steps, 3–15 K.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**Assessment.** Gap. The vector figures do allow the curves to be recovered.
**Claims affected.** none.
**What would close it.** A data deposit.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties on lengths | departs | Topic 4; E-03 |
| P-3 | Controls | departs | Topic 1 |
| P-4 | Alternatives tested | departs | B-03, E-05 |
| P-5 | Processing described | not enough detail to tell | Topic 2 |
| P-6 | Independent measurements | departs | B-03, F-03 |
| P-7 | Conclusions match results | departs | F-02, C-05 |
| P-8 | Values beyond limits | departs | E-05 |
| P-9 | Consistency and recomputation | departs | E-01, E-03, B-06 |
| P-10 | Figures show what text says | departs | F-02, D-01 |
| P-11 | Traces are separate data | complies | D-03 |
| P-12 | Number of devices | departs | Topic 1 |
| P-13 | Thermal width | departs | E-05 |
| P-14 | Critical-current exclusion | departs | E-05 |
| P-15 | Bias scale against InO gap | departs | D-02 |

## Effect on verdicts
No verdict changed.
