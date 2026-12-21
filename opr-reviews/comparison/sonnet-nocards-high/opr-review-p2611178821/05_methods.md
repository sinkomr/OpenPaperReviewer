# Phase 5: Methods deep-dive

Sources opened in this run are cited by citation id (C-001 to C-008); C-009 and C-010 were not readable beyond their records.

## Topic 1: Transport measurement, calibration and excitation

**What the paper does.** Four-terminal-type measurement of sheet resistance rho_xx and Hall resistance in a dual-gated, hBN-encapsulated ATTG device down to 60 mK, with dc-biased differential resistance (Secs. II.A-C; Figs. 1-3). The main text does not give the contact geometry, the geometry factor that converts resistance to sheet resistance, the ac excitation, the lock-in frequency, the filtering, or how the electron temperature is established.

**What standard practice requires.** Sheet-resistance values compared with a constant to a few percent need a stated geometry factor and its uncertainty; low-temperature saturation and large-bias behaviour need an electron-temperature or filtering check. [C-001] (opened) tests explicitly that its saturation is independent of external measurement conditions and states a very low ac excitation (500 pA) chosen to avoid current-induced effects.

**Assessment.** Gap. Several headline numbers (6.8 kOhm against h/4e^2 = 6.453 kOhm, a 5.4% offset; Rc = 3980 Ohm) are compared with a constant at the few-percent level with no stated uncertainty on the resistance scale, and the plateau at 60 mK and the large-bias plateau have no thermometry or filtering test.

**Claims affected.** B-06, D-07, D-08, D-12, E-02, C-02.

**What would close it.** The geometry and contact configuration with the resulting uncertainty on rho_xx; the ac excitation and filtering; an electron-temperature calibration at the lowest temperatures and at 200 nA.

## Topic 2: Sample characterization, disorder and replication

**What the paper does.** One main device at 1.30 deg, with a second sample at 1.26 deg and other contact pairs mentioned only in Supplemental Material Notes 1-3, which were not available. The platform is described as 'clean' and 'pristine' (Abstract, Conclusions), and as an emergent network of paired puddles (Sec. II.D). No disorder metric is given.

**What standard practice requires.** A claim about a clean platform is supported by a measure of disorder (twist-angle map, mobility, residual resistivity); [C-001] (opened) reports a twist-angle mismatch between its two interfaces as the likely dominant source of disorder in a nominally similar device.

**Assessment.** Gap. Replication is promised in the Supplement (not available) and no disorder measure is in the main text; the platform description contradicts the puddle model the paper itself uses.

**Claims affected.** G-02, F-01, C-09, C-05.

**What would close it.** Disorder metrics for each device and the replication data, with the normal-state resistance of each device stated next to its Rc.

## Topic 3: Superconducting state, Tc and BKT analysis

**What the paper does.** Tc from a 20% criterion on the normal-state resistance with an error bar from 10-30% (Fig. 1c, d); T_BKT = 1.05 K from a V ~ I^3 guide line on one curve (Fig. 1e); a dome in the nu-T diagram; displacement-field dependence of Tc (Fig. 1c).

**What standard practice requires.** The exponent alpha(T) from the log-log V-I curves crossing 3 at T_BKT and a Halperin-Nelson fit of R(T); [C-001] reports both for a comparable device.

**Assessment.** Sound for the existence of a robust 2D superconducting dome and the zero-resistance state (Fig. 1a, c, d), which is shown directly over a range of fillings and fields. Gap for the BKT claim: the exponent jump and a Halperin-Nelson fit are not shown (A-02).

**Claims affected.** A-01, A-02, A-04, A-06.

**What would close it.** alpha(T) with uncertainty and a Halperin-Nelson fit.

## Topic 4: Definition of T* and the pairing interpretation

**What the paper does.** T* is the temperature at which rho_xx departs from 'metallic' behaviour (Fig. 1b, 1d, 3e inset), about 6 K at nu = 2.5, with error bars of about 1 K in Fig. 1d. At nu = 2.5 the departure is a resistance minimum of a few percent. It is read as the onset of pairing (B-04) by analogy with the cuprate pseudogap.

**What standard practice requires.** A pairing scale above Tc is established by a probe sensitive to pairing and a stated criterion for the scale (the references the paper cites for the analogy, [59]-[61], do this by spectroscopy and the Nernst effect; they were not opened).

**Assessment.** Gap. The criterion is not stated in the main text, the feature is small, and a probe of pairing is absent.

**Claims affected.** B-03, B-04, B-05, D-06, G-01.

**What would close it.** A pairing-sensitive measurement at 5-6 K and a defined T* criterion with uncertainty.

## Topic 5: Finite-temperature scaling and the crossing point

**What the paper does.** Nine isotherms between 0.3 and 1.1 K are collapsed with zνB = 2.3 (Fig. 2c) using Bc = 0.345 T and Rc = 3980 Ohm; the isotherm crossing is shown on a wider set (0.3-1.9 K, Fig. 2b). A second exponent, 1.5, is reported for the doping-driven transition (Supplement).

**What standard practice requires.** A documented fit with the exponent's uncertainty and a comparison of fixed exponents, as in [C-003] (opened), which quotes zν = 2.3 +/- 0.2 and compares collapse quality at 4/3 and 7/3.

**Assessment.** Sound for the crossing and for the visible two-branch collapse, shown with raw isotherms and the scaled data side by side (Figs. 2b, 2c). Gap in the stated uncertainty, the narrow window (a factor of 1.8 in T^(1/zν)), the units on the scaled axis (T/K^2.3), and the 10% difference between the stated Bc (0.345 T) and the arrow position (about 0.38 T).

**Claims affected.** C-01, C-02, C-06, C-07, C-08.

**What would close it.** The fit procedure, zνB with uncertainty from the window dependence, and fixed-exponent comparisons.

## Topic 6: Bosonic versus fermionic discrimination

**What the paper does.** The bosonic assignment rests on Rc of order RQ, zνB of 2.3, a logarithmic insulator, a near-zero Hall signal, a zero-bias peak and a high-bias plateau. Weak localization is excluded by the persistence of the logarithm at 1 T (D-04).

**What standard practice requires.** Tests that separate the two readings: Rc against the normal-state resistance at several parameters, Hc against Hc2, a magnetoresistance maximum, activation, Altshuler-Aronov slope, and bias scaling with eV/kT ([C-003], [C-002], [C-001], all opened). Rc here is the same as the normal-state resistance at 3-7 K (Figs. 1a, 2a, 3e).

**Assessment.** Gap. The experiments are carefully done for what they show (isotherms, polarity, both field directions), and the paper hedges some statements ('may signal', 'suggestive of'), but the discriminating measurements are not made and the alternatives (Altshuler-Aronov, granular Coulomb effects, Anderson localization, bias suppression of quantum corrections) are not addressed.

**Claims affected.** C-04, C-05, C-08, C-14, D-02, D-04, D-05, D-08, D-10, G-01, G-04.

**What would close it.** Rc at several D, nu with differing normal-state resistance; Hc2(0); Hc against T; dV/dI against eV/kT; a charge-2e probe.

## Topic 7: Nonlinear transport and the large-bias regime

**What the paper does.** dV/dI against dc bias for B at 60 mK and for T at B = 0 and 1 T (Fig. 3a-d); the 200 nA points give a common value of 0.62 RQ from 60 mK to about 5 K (Fig. 3e).

**What standard practice requires.** An estimate of electron heating at the largest bias (at 200 nA and 4 kOhm the dissipated power is I^2 R = 0.16 nW, recomputed) and a test that a bias-induced plateau is not a heating or breakdown effect; [C-001] argues its bias-induced transition is intrinsic because the crossing currents are temperature independent.

**Assessment.** Sound as a clean measurement of dV/dI traces with raw curves shown (Fig. 3a-d). Gap in the interpretation: no electron-temperature estimate, and the plateau equals the normal-state resistance.

**Claims affected.** E-01, E-02, E-03, D-09, D-10.

**What would close it.** Thermometry at large bias and a comparison with the normal-state resistance at the same temperature.

## Topic 8: Phenomenological model and fit

**What the paper does.** A two-channel conductance G_total = G_coh + G_inc with a Larkin-Feigel'man renormalized charging energy, simulated and compared qualitatively with dV/dI (Sec. II.D; Fig. 4b, c).

**What standard practice requires.** The model's parameters stated, independently constrained, and a test that an alternative model fails ([C-004], [C-005] and [C-002], all opened, concern islands on a normal metal film and a granular normal metal).

**Assessment.** Gap. The comparison is qualitative, the axes differ (energy against current) with no mapping, the parameters are in the Supplement, and the theory's regime (SC islands on a normal film; granular normal metal) is not that of the experiment.

**Claims affected.** F-01 to F-06, D-05, D-10.

**What would close it.** The fit parameters with independent estimates, the energy-to-current mapping, and a fermionic alternative fitted to the same data.

## Topic 9: Consistency of numbers and figures

**What the paper does.** Quantities recur in the abstract, text and figures.

**What standard practice requires.** One value per quantity (C-CONSISTENCY).

**Assessment.** Gap in three places: Ic about 85 nA in Sec. II.C against dV/dI peaks near 55-57 nA in Figs. 3a, 3d, 4b (A-07); Bc = 0.345 T against arrows at about 0.38 T (C-02); and 'universal' Rc in the abstract against the text's statements that Rc need not be universal (C-05). Recomputed numbers agree: Rc/RQ = 3980/6453.2 = 0.617; 6.8/6.453 = 1.054. Separate panels that carry separate measurements (Fig. 2a against 2b, Figs. 3c, 3d, 3e, Fig. 3a against Fig. 4b) show different data (Fig. 4b overlaps the 60 mK traces of Fig. 3a with additional fields and is offset by 1 kOhm per trace, as its caption states, and is consistent in shape).

**Claims affected.** A-07, C-02, C-05, C-03.

**What would close it.** Corrections of the three inconsistencies and the definition of Ic and Bc.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** 'The data that support the findings of this study are openly available' with no repository; seven Supplemental Material notes referred to a placeholder URL; no code statement.

**What standard practice requires.** A repository identifier for the data behind the main figures and a precise description of the fitting.

**Assessment.** Gap. Several claims (B-02, C-09, C-10, C-13, D-11, F-05) rest only on the Supplement.

**Claims affected.** G-05, B-02, C-09, C-10, C-13, D-11, F-05.

**What would close it.** A repository link and the Supplemental Material.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | G-05; Topic 10 |
| P-2 | Analysis described well enough to redo | not enough detail to tell | A-02, C-06, F-05; Topics 3, 5, 8 |
| P-3 | Uncertainty on headline quantities | departs | B-06, C-02, C-06; Topics 1, 5 |
| P-4 | Uncertainty carried into derived quantities | departs | C-03, D-08; Topic 1 |
| P-5 | Calibration, geometry factor, filling definition | departs | A-04, D-08; Topic 1 |
| P-6 | A comparison where the effect should be absent | departs | C-05, C-13, C-14; Topic 6 |
| P-7 | Protection against expectation | not applicable | Topic 6 (one device; no randomization applies) |
| P-8 | Alternatives tested by measurement | departs | B-01, B-04, C-04, D-02, D-04, D-10, E-02; Topic 6 |
| P-9 | Every processing step described | not enough detail to tell | A-02, B-03, D-03; Topics 3, 4 |
| P-10 | Unprocessed data shown with processed | complies | C-01, C-06; Topic 5 |
| P-11 | Features survive processing choices | not enough detail to tell | A-02, C-06, D-03; Topics 3, 5 |
| P-12 | Tier-3 evidence excludes ordinary explanations | departs | B-04, C-04, C-05, E-02, G-01; Topic 6 |
| P-13 | More than one independent kind of measurement | departs | B-04, C-04, G-01; Topic 6 |
| P-14 | Conclusions matched to results | departs | G-01, G-02, G-03; Topics 6, 9 |
| P-15 | Values beyond established limits discussed | complies | none found: Tc = 1.2 K and 6.8 kOhm are within reported ranges for moiré graphene |
| P-16 | Same quantity, same value | departs | A-07, C-02, C-05; Topic 9 |
| P-17 | Derived numbers recomputable | complies | C-03, B-06, D-07; Topic 9 |
| P-18 | Figures show what text says | complies | A-01, D-01, D-09, E-01 (with the noted exceptions in Topic 9) |
| P-19 | Separate panels are separate data | complies | C-12, E-01; Topic 9 |
| P-20 | Independent samples and unit of replication | departs | B-02, C-09, D-11; Topic 2 |
| P-21 | Effect sizes and uncertainties, not collapse alone | not enough detail to tell | C-06, F-04, F-06; Topics 5, 8 |
| P-22 | Analysis choices disclosed | not enough detail to tell | C-06, C-12; Topics 5, 7 |
| P-23 | Scatter fits the measurement | complies | F-04; the isotherm and dV/dI traces show ordinary noise; the simulated curves in Fig. 4c are labelled as theory |
| P-24 | FTS documented; competing exponents compared | departs | C-06, C-07, C-08; Topic 5 |
| P-25 | Bosonic versus fermionic SIT discrimination | departs | C-03, C-04, C-05; Topic 6 |
| P-26 | Logarithmic insulator tested against fermionic sources | departs | D-03, D-04, D-05; Topic 6 |
| P-27 | Zero-bias anomaly checked independently (eV/kT scaling, electron temperature) | departs | D-10, E-02; Topic 7 |
| P-28 | Cited theory applies in the experimental regime | departs | D-05, D-10, F-01, F-02, F-03; Topic 8 |

## Effect on verdicts

No verdict changed.
