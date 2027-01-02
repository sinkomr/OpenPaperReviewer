# Phase 5: Methods

## Topic 1: Samples and linear transport

**What the paper does.** MBE-grown trilayers, scratched Hall bars, indium contacts, back gate through SrTiO3; QAH and axion states shown in Figs. 1b-d and Extended Data Fig. 1.

**What standard practice requires.** Quantized values at zero field for QAH; an insulating plateau for the axion state measured in the linear regime.

**Assessment.** Sound for the QAH state (σxy ≈ 1.001 e²/h, σxx ≈ 0.0004 e²/h). Gap for the axion state: at the 2 μA used, σxx ≈ 0.22 e²/h, while the published supplement [C-010] shows a clear σxy = 0 plateau and a resistance several times larger at 1 nA.

**Claims affected.** A-02, C-01.

**What would close it.** ρxx and 2ω signals against current at 25 mK from the linear regime upward.

## Topic 2: Second-harmonic measurement and excitation current

**What the paper does.** Lock-in second harmonic at I = 2 μA; quadratic and frequency checks at 1.7 K, −5 V (Extended Data Figs. 4, 5); quadratic check for S2 at 25 mK in the published supplement.

**What standard practice requires.** Quadratic scaling, frequency independence and quadrature phase at the operating point [C-001].

**Assessment.** Partly sound: scaling is shown where tested. Gap: not at 25 mK for S1; lock-in phase not reported; Joule power (about 0.4 μW per square at the quoted point) and electron temperature not discussed.

**Claims affected.** B-05, C-01, D-02.

**What would close it.** Phase, current and temperature dependence for S1 at 25 mK.

## Topic 3: Field symmetrization

**What the paper does.** "All magneto-transport results shown in this work are symmetrized or anti-symmetrized" (p. 14).

**What standard practice requires.** State which parity was applied to each quantity and show the unprocessed data for parity claims.

**Assessment.** Gap. In the deposit [C-012] all second-harmonic field sweeps are stored as exact antisymmetric mirror pairs; no raw sweeps are there. Field-even second harmonics cannot be seen, so the oddness under magnetization reversal is partly built in, and the size of the removed part relative to the shown signal is unknown. This is a statement about what is disclosed, not about how the data were taken.

**Claims affected.** B-03, F-04.

**What would close it.** Deposit raw sweeps and show the even part.

## Topic 4: Controls against artefacts

**What the paper does.** Ground swap (ED Fig. 3), frequency (ED 4), temperature (ED 6), argument about random domains.

**What standard practice requires.** Capacitive-coupling and thermoelectric exclusions [C-001, C-006, C-007].

**Assessment.** Gap. No thermoelectric test. The Nernst effect from Joule-heating gradients is field-odd, quadratic in current, vanishes above Tc, and obeys the same C2z lead-voltage relation as the reported signal (E-03). Its size here is not known: V ≈ N·ΔT with unknown Nernst coefficient N at these temperatures, so it is a live alternative, not a demonstrated cause. The ground swap keeps signs and most of the amplitude, which argues against self-gating as the main source, but it is at one gate voltage and 1.7 K, and V_L and V_yx change by about 15 % under it.

**Claims affected.** C-02, C-03, D-01, D-02, E-03, F-02.

**What would close it.** Heater-driven Nernst calibration; non-local or Corbino geometry; ground and voltage-contact swaps at 25 mK across gate.

## Topic 5: Decomposition, γ and repeatability

**What the paper does.** S = (R+L)/2 and A = (R−L)/2; γ from A; values quoted without uncertainties.

**What standard practice requires.** A defined γ with units and R0 [C-009]; uncertainties; agreement between repeated sweeps.

**Assessment.** Gap. γ as printed has the wrong units and R0 is not given. Field-sweep and gate-sweep values of A differ by up to about 4.5 times at −15 V (C = 1). The deposit also holds two columns for Fig. 3a that differ by a factor of 10 between −8 and 0 V; which is plotted was not established.

**Claims affected.** B-07, D-03, D-04, F-05.

**What would close it.** R0 and geometry table, repeat sweeps, corrected formula.

## Topic 6: Theory and simulation

**What the paper does.** C2z analysis of the multi-terminal second-order conductances; KWANT simulation of a two-surface-state model.

**What standard practice requires.** Self-consistent, gauge-invariant second-order terms [C-004]; parameters stated consistently.

**Assessment.** The symmetry derivation is sound and clearly laid out, and the simulation includes the self-consistent term. Gaps: C2z is put into the model; Mb is ±0.6 in the main text but ±0.2 E0 in one figure caption (S21) of the published supplement, whose text also says ±0.6; the ballistic micrometre-scale lattice is not the millimetre device; Methods write M± = (Mt+Mb)/2 for both signs; no decomposition shows the hinge contribution; Fig. 4's caption and legend swap the top and bottom colours.

**Claims affected.** E-04, E-05.

**What would close it.** Parameter table, boundary-removed calculation, size dependence.

## Topic 7: Data, code and replication

**What the paper does.** Zenodo deposit of Origin files; four samples.

**What standard practice requires.** Raw data and analysis or simulation code.

**Assessment.** The deposit is open and was sufficient to check plotted values, which is a strength. Gap: processed data only; simulation code not checked (a code archive is listed in the record but was not downloaded). S1 and S2 reproduce the sign pattern; S3 and S4 lack the left-side channel.

**Claims affected.** B-10.

**What would close it.** Raw data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw and processed data available | departs | Topic 3, 7 |
| P-2 | Code and analysis reproducible | not enough detail to tell | Topic 7 |
| P-3 | Uncertainties, carried into γ | departs | Topic 5 |
| P-4 | Circuit and calibration described | departs | Topic 2 |
| P-5 | Null control shown | not enough detail to tell | Topic 4; claim B-06 (Tc) |
| P-6 | Alternatives tested by measurement | departs | Topic 4 |
| P-7 | Parity processing stated and robust | departs | Topic 3 |
| P-8 | Evidence proportionate to claims | departs | claims D-02, F-02 |
| P-9 | Conclusions no stronger than results | departs | claims D-08, F-05 |
| P-10 | Values beyond established ones | not enough detail to tell | claim F-05 |
| P-11 | Same values everywhere, recomputable | departs | claim B-07; Topic 5 |
| P-12 | Figures show what text says | complies | Figs. 1-3; colour-label slip in Fig. 4 |
| P-13 | Devices per result | complies | claim B-10 |
| P-14 | Scatter fits measurement | complies | claim B-01; raw data unavailable |
| P-15 | Quadratic, frequency at operating point | departs | Topic 2 |
| P-16 | Thermoelectric and heating excluded | departs | Topic 4 |
| P-17 | Capacitive coupling excluded | departs | claim C-03 |
| P-18 | Symmetry allows each component | departs | claims D-03, E-03 |
| P-19 | Simulation matches device | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
