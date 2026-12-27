# Methods deep-dive

## Topic 1: Second-harmonic detection

**What the paper does.** Keithley 6221 drive, LI5650 lock-ins, one device per current direction (SI Note 3); frequency sweep (Fig. S1).

**What standard practice requires.** Phase-sensitive 2-omega detection and sign tests under current direction, as in the original demonstrations [C-011, C-012].

**Assessment.** Gap: harmonic phase, lead reversal, amplitude convention and the frequency of Figs. 2-4 are not reported. Sound: quadratic fits and a frequency sweep are shown.

**Claims affected.** B-02, B-07, B-08.

**What would close it.** Report phase, run reversal tests, state frequency and convention.

## Topic 2: Thermal and contact artefacts

**What the paper does.** Frequency sweep; two-terminal "Rc" (SI Notes 4, 6).

**What standard practice requires.** A quantitative bound on thermoelectric voltage. EuTe4 has a Seebeck coefficient of 550/400 uV/K at 300 K on heating/cooling [C-007].

**Assessment.** Gap. A 6.5-9 mK second-harmonic temperature difference would give 3.6 uV (3.6 uV / 550 uV/K = 6.5 mK; / 400 uV/K = 9 mK). The paper's assertion that the transverse channel is largely immune to gradients is not measured. The "Rc" circuit description does not give 150 Ohm with a 1 kOhm series resistor.

**Claims affected.** B-02, B-08, B-11, B-12, C-06.

**What would close it.** On-chip thermometry or a heater control; four-terminal contact tests.

## Topic 3: Geometry, symmetry and leakage

**What the paper does.** Tensor analysis and misalignment formulae (SI Note 1); two cut bars.

**What standard practice requires.** An angle estimate or multi-terminal angular mapping.

**Assessment.** Tensor algebra is sound. Gap: forbidden signals reach or exceed allowed ones at some temperatures and are not modelled.

**Claims affected.** B-04, B-05, B-06.

**What would close it.** Disc-geometry angular dependence.

## Topic 4: Conversion to intrinsic quantities

**What the paper does.** Eqs. S12-S13; responsivity in Table S1.

**What standard practice requires.** Dimensions, the resistivity tensor, uncertainties.

**Assessment.** Gap: no dimensions, no rho_a, rho_a = rho_b assumed; Fig. 4(a) and Table S1 differ by a factor 1.41-1.46.

**Claims affected.** D-01, D-02, E-03.

**What would close it.** Disclosure and one convention.

## Topic 5: Scaling analysis

**What the paper does.** Fits E/E^2 against sigma^2, with temperature as the implicit variable (Fig. S6).

**What standard practice requires.** A law matched to the scattering sources at fixed electronic structure [C-001]; EuTe4 carrier density changes strongly with temperature [C-003].

**Assessment.** The arithmetic reproduces. Gap: premises, leverage (five of seven warming points clustered), curved cooling residuals, and the interpretation of intercept against slope.

**Claims affected.** D-03, D-05, D-08.

**What would close it.** Disorder or thickness series; Hall data on both branches.

## Topic 6: Data presentation and replication

**What the paper does.** One cycle per device; warming and cooling panels.

**What standard practice requires.** Distinct data for distinct sweeps; repeats.

**Assessment.** Gap: Fig. S4(c) repeats Fig. S3(a); V_baa(300 K) differs between Figs. 2(b), 3(b), 3(d); the Fig. 2 caption factor conflicts between panels (b) and (d); Fig. S1(a) V_abb at 100 K (34-37 uV) exceeds Fig. 2(a) (27-28 uV) with the drive current of Fig. S1 unstated; the Fig. S1 caption mentions an inset that is absent. No data statement.

**Claims affected.** B-14, B-04, B-05.

**What would close it.** Deposit raw sweeps; correct panels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | repeatable analysis | departs | D-01; Topic 4 |
| P-3 | uncertainties on headline values | departs | C-03, E-03 |
| P-4 | null control | departs | B-02 |
| P-5 | alternatives tested | departs | B-08, C-06; Topic 2 |
| P-6 | independent lines of evidence | departs | B-02 |
| P-7 | conclusions match results | departs | B-05, E-05 |
| P-8 | benchmarks accounted for | departs | E-04 |
| P-9 | same value everywhere | departs | B-04, C-05; Topic 6 |
| P-10 | derived numbers recompute | departs | C-03 agrees; D-02 does not |
| P-11 | figures match text | departs | C-05, D-09 |
| P-12 | separate data for separate sweeps | departs | B-14 |
| P-13 | number of samples and cycles | departs | C-02, E-05 |
| P-14 | phase and reversal tests | not enough detail to tell | Topic 1 |
| P-15 | thermoelectric voltage excluded | departs | Topic 2 |
| P-16 | contacts separated from sample | departs | B-11, B-12 |
| P-17 | scaling premises | departs | D-03 |
| P-18 | fit leverage | departs | D-03 |

## Effect on verdicts

No verdict changed.
