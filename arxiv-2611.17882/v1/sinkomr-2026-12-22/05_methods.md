# Methods deep-dive

## Topic 1: Magnetotransport and the crossing point

**What the paper does.** rho_xx(T,B) in one dual-gated device at nu = 2.5, D = -0.6 V/nm (Figs. 1-2); Bc = 0.345 T, Rc = 3980 Ohm (p5).

**What standard practice requires.** An expanded view of the crossing, the fit that gives Bc and Rc, uncertainties, and the drift of the crossing with temperature [C-004].

**Assessment.** Gap. The isotherms are dense and smooth (sound), but the plotted curves up to 0.95 K cross near 0.36 T and higher ones near 0.40 T; at 0.345 T the 0.54-0.95 K curves coincide at 3.87 kOhm, so no crossing is at both 0.345 T and 3980 Ohm. The plotted negative-field data are an exact mirror of the positive-field data; symmetrization is not stated.

**Claims affected.** B-02, B-03.

**What would close it.** Unsymmetrized data, fitted Bc(T), Rc(T) with uncertainties.

## Topic 2: Finite-temperature scaling

**What the paper does.** Collapse over 0.3-1.1 K with znu = 2.3 (Fig. 2c).

**What standard practice requires.** Stated fit method, window and uncertainty, and a second estimate such as dR/dB at Bc against T [C-004].

**Assessment.** Gap. Reviewer's re-collapse of four Fig. 2b isotherms favours 2.9 (2.05-4.5 acceptable); Fig. 2c is not exactly reproduced from Fig. 2b with the stated Bc and Rc; five of its nine temperatures are not shown elsewhere. The classical value 4/3 fits worse, which is a sound qualitative result.

**Claims affected.** B-04, B-05, B-07.

**What would close it.** Publish the isotherms used and the fit.

## Topic 3: Identification of the insulating state

**What the paper does.** ln T, small Hall signal, zero-bias peak, resistance near h/4e^2 (p5-6).

**What standard practice requires.** A probe of pairing without coherence; the interaction correction and normal-state Hall response addressed [C-005], [C-006].

**Assessment.** Gap. The observations are clearly shown (sound) but each has a non-bosonic reading; no control isolates pairs. The WL argument is correct for weak localization only.

**Claims affected.** B-11, C-06, C-07, C-08, C-11, C-13, F-01.

**What would close it.** Spectroscopy or charge-2e noise above Bc; Hall data above T*.

## Topic 4: dc-bias spectroscopy and thermometry

**What the paper does.** dV/dI to 200-250 nA at 60 mK to 6 K (Figs. 3, 4b).

**What standard practice requires.** Excitation amplitude, filtering and electron temperature stated; heating tested [C-004].

**Assessment.** Gap. Peaks, dips and the high-bias line are reproducible across panels (sound: Figs. 3a and 4b agree). No thermometry information is given; low-temperature flattening and bias nonlinearity on the insulating side could be heating.

**Claims affected.** C-02, C-11, D-06, D-07.

**What would close it.** Excitation dependence and noise thermometry.

## Topic 5: Model and simulation

**What the paper does.** Two-channel conductance against energy (Fig. 4c); details in supplement.

**What standard practice requires.** Parameters, mapping to the measured axis and residuals.

**Assessment.** Gap. Qualitative shapes agree; zero-bias values diverge at high field (9.56 against 6.72 kOhm at 1 T).

**Claims affected.** E-01, E-02, E-04.

**What would close it.** Parameter table and overlay.

## Topic 6: Replication, data and supplement

**What the paper does.** Refers to Supplementary Notes 1-7; states data are openly available without a location.

**What standard practice requires.** Supplement attached; repository identifier.

**Assessment.** Gap. No supplement is available and no repository is named; all replication, in-plane scaling and doping-driven results are unverifiable.

**Claims affected.** A-15, B-08, B-09, C-12, D-04, E-03.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement available | departs | Topic 6 |
| P-2 | analysis reproducible | departs | Topics 2, 5 |
| P-3 | uncertainties stated | departs | B-03, B-04; only Tc has bars |
| P-4 | uncertainties carried through | departs | D-04 |
| P-5 | calibrations described | not enough detail to tell | Topic 4 |
| P-6 | control with effect absent | departs | C-06 |
| P-7 | fit windows fixed in advance | not enough detail to tell | Topic 2 |
| P-8 | alternatives tested by measurement | departs | Topic 3 |
| P-9 | symmetrization stated | departs | Topic 1 |
| P-10 | unprocessed data | departs | Topic 6 |
| P-11 | robustness to window | departs | B-04 |
| P-12 | strength for tier-3 | departs | A-10, F-01 |
| P-13 | independent lines | departs | B-11 |
| P-14 | conclusions match results | departs | F-01, F-03 |
| P-15 | values beyond limits | complies | no value exceeds a known limit |
| P-16 | same values everywhere | departs | A-05, D-01, B-03 |
| P-17 | numbers recomputable | departs | D-01; Rc/RQ recomputes to 0.617 |
| P-18 | figures show what text says | departs | B-02; most panels comply |
| P-19 | separate panels, separate data | complies | Figs. 3a and 4b are the same fields and agree; 3a, 3c, 3d differ in noise |
| P-20 | number of devices | departs | B-08 |
| P-21 | effect sizes with uncertainty | departs | B-04 |
| P-22 | selection disclosed | not enough detail to tell | nu and D are stated as optimal; window choice unexplained |
| P-23 | scatter fits noise | complies | isotherms and dV/dI show ordinary noise; simulation curves marked as theory |
| P-24 | crossing and exponent robustness | departs | Topics 1, 2 |
| P-25 | overheating checked | departs | Topic 4 |
| P-26 | interaction correction | departs | C-07 |
| P-27 | probe of pairing | departs | A-10, B-11 |
| P-28 | exponent against classical value | not enough detail to tell | paper does not compare; reviewer's re-collapse favours the larger value |

P-19 note: the panels were compared by eye and by extracted values, not by a full noise correlation.

## Effect on verdicts

No verdict changed in this phase.
