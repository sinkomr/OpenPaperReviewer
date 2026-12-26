# Phase 5: Methods deep-dive

## Topic 1: Transport and critical-current determination

**What the paper does.** Four-probe I–V with a Keithley 6221/2182A; Ic at V ≈ 1 µV (§2, p. 5). Rn from high-bias differential resistance (stated only for A).

**What standard practice requires.** Showing that the measured Ic is the junction's: flake critical currents from other voltage configurations, as Farrar et al. did [C-001]; Rn and area per junction.

**Assessment.** Gap. Every junction, D included, has hysteretic jumps near ±1.1 to 1.4 mA (Fig. 1c), and no flake or lead Ic is reported. A four-probe pad geometry does not by itself exclude flake sections in the current path.

**Claims affected.** B-01, B-06, B-07, E-01, E-02, E-04.

**What would close it.** Flake and lead I–V for each device; Ic, Rn and area table.

## Topic 2: Field interference

**What the paper does.** dV/dI against in-plane field to ±3 T (Figs. 2a–d).

**What standard practice requires.** Ic(B) resolved on the scale Φ0/(W d_eff), where Fraunhofer interference identifies the current as Josephson current [C-007].

**Assessment.** Gap. No minima for A–C up to 3 T although the estimated first zero is between about 10 mT and 0.8 T (claim C-03). The field step is not stated, but the envelope at 3 T argues against undersampling.

**Claims affected.** C-03, E-01.

**What would close it.** Fine-step scans, at least two in-plane directions.

## Topic 3: Diode-efficiency metrology

**What the paper does.** η from Ic+ and |Ic−| (p. 3); plots against field, angle, temperature. Sweep order, rate, current step, number of repeats and meaning of error bars are not stated.

**What standard practice requires.** Stated criterion and sweep protocol, repeats or switching statistics, field reversal and parity analysis [C-006], tilt control.

**Assessment.** Gap for small signals. Sound in one respect: η is plotted against field strength, field angle and temperature, which exposes reproducibility. That exposure shows D at 0.07 T giving +7% (Fig. 5b) and −7.6% (Fig. 6f), while B shows a smooth odd trend and A a smooth sinusoid.

**Claims affected.** C-02, C-09, C-11, C-12, D-05, E-05, F-07.

**What would close it.** Switching histograms; ±B symmetrisation; tilt series.

## Topic 4: Samples, controls and statistics

**What the paper does.** Junctions A–D shown in detail, E and F in the SI, R as the degraded device. One junction per twist angle.

**What standard practice requires.** Replicates per condition, and a manipulated control that differs in one variable.

**Assessment.** Gap. Twist and weak coupling are confounded in D; R has no matched control and no reported twist angle, Rn or images; the bakeout is not described.

**Claims affected.** E-01, E-06, F-01, F-02, F-07.

**What would close it.** Matched series at 0° and 30° with and without bakeout.

## Topic 5: Twist angle and interface characterisation

**What the paper does.** Edge-based alignment; cross-sectional HR-TEM (Fig. 1b).

**What standard practice requires.** Diffraction or lattice images that fix both in-plane orientations; composition profile for cleanliness.

**Assessment.** Cannot be judged for the angle (SI unavailable); the shown images carry only layer fringes. The interfaces shown are continuous, which is a sound observation.

**Claims affected.** A-01, A-02, A-03.

**What would close it.** Indexed diffraction per junction; EELS/EDS.

## Topic 6: Derived quantities and availability

**What the paper does.** β, IcRn, EJ/kBT, AB value (pp. 6–7). "All data required ... are included in the article and/or the Supporting Information"; no repository or code.

**What standard practice requires.** Inputs that reproduce derived values; data deposit [core cards].

**Assessment.** AB and EJ/kBT recompute. β for A gives 23 against 7.1; the text IcRn range and D's IcRn disagree with Fig. 5a. No raw I–V data are deposited.

**Claims affected.** B-02, B-03, B-06, B-08.

**What would close it.** A parameter table and raw sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | SI carrying evidence | not enough detail to tell | claim A-02; Topic 5 |
| P-3 | same values everywhere | departs | B-01, B-06, B-08 |
| P-4 | derived numbers recompute | departs | B-02, B-03 |
| P-5 | figures match text | departs | C-02, C-11, D-02, F-02 |
| P-6 | separate panels, separate data | not enough detail to tell | Figs. 2–6 show visibly different maps; Fig. 6d,e and Fig. 3d may come from D runs not described |
| P-7 | control with effect absent | departs | F-01; Topic 4 |
| P-8 | alternatives tested | departs | C-05, C-09, F-07 |
| P-9 | processing described | departs | Topic 3 |
| P-10 | evidence proportionate | departs | E-04, F-07 |
| P-11 | values beyond limits | departs | B-07 |
| P-12 | number of junctions | departs | Topic 4 |
| P-13 | η noise and repeatability | departs | C-09, D-05; Topic 3 |
| P-14 | uncertainties | departs | A-01; Topic 6 |
| P-15 | Ic belongs to interface | departs | E-01; Topic 1 |
| P-16 | Fraunhofer interference | departs | C-03; Topic 2 |
| P-17 | IcRn within weak-link limits | departs | B-07 |
| P-18 | η parity and offsets | departs | C-02, C-11 |
| P-19 | twist from in-plane information | not enough detail to tell | A-02 |

## Effect on verdicts

No verdict changed.
