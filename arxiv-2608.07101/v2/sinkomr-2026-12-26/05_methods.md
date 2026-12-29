# Phase 5: Methods

## Topic 1: Kinetic-inductance stiffness measurement

**What the paper does.** Meanders in a cold RLC circuit, C calibrated in situ at about 2Tc0, drive power and stray field optimised, TLS term removed (SI pp. 15-19).

**What standard practice requires.** Demonstrated power independence, field compensation, calibrated C and a stated parasitic inductance; resonator methods of this kind are used in [C-001].

**Assessment.** Sound in design, with dc and ac data on the same device. Gaps: no uncertainty on Js(0); the quoted TLS loss product is about ten times what Fig. S5 implies (A-07). The capacitance is calibrated at 2Tc0 while the TLS subtraction refers f0 to T → 0; if the TLS also changes C, this is an offset of about 5-6 % in Js (2 × 0.06-0.07/2.35, derived from Fig. S5). This is an inference, not a measured error, and is small against the factor of 1.2-2.2 in C-05.

**Claims affected.** A-07.

**What would close it.** Js(0) uncertainties including L0, C and TLS terms.

## Topic 2: Samples and disorder variable

**What the paper does.** Films from six ALD wafers plus sputtered ones, disorder tuned by growth and ageing; RN = maximum of R(T).

**What standard practice requires.** A per-sample table and a disorder variable whose effect on conclusions is stated.

**Assessment.** Gap. No sample table. No Js(0) between 5.2 and 12 kΩ. Films with RN 12-14 kΩ have R300 between 3.0 and 3.45 kΩ in no monotonic order (Fig. S9), so ordering near the SIT depends on the choice of RN. Methods say one sputtered film, SI says two.

**Claims affected.** C-04, C-05, C-08.

**What would close it.** A table (wafer, geometry, R300, RN, Tc0, TBKT, Js(0)) and films in the gap.

## Topic 3: Extraction of Tc0 and TBKT

**What the paper does.** Tc0 from the centre of the linear part of R(T); TBKT from a three-parameter fit and from the 2T/π crossing.

**What standard practice requires.** Uncertainties and window tests.

**Assessment.** Two independent routes are a strength. Error bars are not drawn (A-08); dc and ac TBKT differ by 10-30 % near the SIT (A-06); the ED Fig. 1a axis is a factor of ten low.

**Claims affected.** A-06, A-08, B-04.

**What would close it.** Tabulated values with fit windows.

## Topic 4: Mean-field baseline

**What the paper does.** Finkel'stein plus Gaussian-fluctuation curve for Tc0 (ED Fig. 4); Eq. 4 for Js(0) with Δ = 1.76 kBTc0; Eq. 5 for TBKT.

**What standard practice requires.** A baseline that can be recomputed from the text, with its sensitivity to the gap and resistance used; [C-003] used a measured gap ratio.

**Assessment.** Gap. Eq. 6 / S.11 with the stated definitions does not give the plotted curve, although S.11 with its own γc and a tD prefactor near 0.47 does (C-02); Gi appears with two values (C-03) [C-005]. Using measured Tc0 directly in Eq. 4 reproduces the data to about 10 % from 3.1 to 5.2 kΩ, which supports the baseline at moderate disorder; the two least disordered films lie 17-26 % below it.

**Claims affected.** C-01, C-02, C-03, C-05.

**What would close it.** The code or exact expression, and the baseline redrawn with measured Eg.

## Topic 5: Scaling analysis

**What the paper does.** Overlays δg^(2/3) lines on five points (Fig. 3f inset).

**What standard practice requires.** A fitted or independent critical point and a stated range.

**Assessment.** Gap: the exponent runs from 0.55 to 1.4 as Rc goes from 16 to 18 kΩ (C-08); range under one decade.

**Claims affected.** C-08, C-10, E-03.

**What would close it.** More films near Rc and a joint fit.

## Topic 6: Numerics and theory-experiment mapping

**What the paper does.** 96×96 attractive-Hubbard BdG, separate conversion factors (42.0 K/t for Js, 113.4 K/t for gaps), W mapped to RN through tc0.

**What standard practice requires.** Stated parameters (U is not given) and a mapping independent of the quantity compared.

**Assessment.** Useful for showing emergent granularity of the gap. The mapping is empirical and unphysical at W = 0 (E-08); different conversion factors mean absolute agreement is not tested.

**Claims affected.** E-01, E-08.

**What would close it.** U, computed conductance, and one energy scale.

## Topic 7: Data and code

**What the paper does.** No availability statement; tunnelling and distribution data are "in preparation".

**What standard practice requires.** Data for the headline figures.

**Assessment.** Gap.

**Claims affected.** D-01, D-02.

**What would close it.** A repository with R(T), S21 and derived tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | Topics 1, 3 |
| P-3 | Uncertainty in mean-field baseline | departs | C-05; Topic 4 |
| P-4 | L, C, TLS calibration | departs (TLS value) | A-07; Topic 1 |
| P-5 | Alternatives tested by measurement | departs | E-01 |
| P-6 | Processing steps described | complies | Topic 3 |
| P-7 | Robustness to definitions | departs | A-06, C-05 |
| P-8 | Evidence for mechanism and order | departs | E-01, E-03 |
| P-9 | Conclusions match results | departs | E-04, E-05 |
| P-10 | Values beyond physical limits | departs (TLS value) | A-07 |
| P-11 | Consistent counts and values | departs | B-04; Topic 2 |
| P-12 | Numbers recomputable | departs | C-02, C-03, C-09 |
| P-13 | Figures, axes, legends | departs | E-09, A-06, C-01 |
| P-14 | Coverage of disorder range | departs | C-04, D-01 |
| P-15 | Fit ranges disclosed | departs | C-08 |
| P-16 | Jump at 2T/π at high disorder | complies up to 13 kΩ; partly at 15.5 kΩ | B-02 |
| P-17 | Baseline from measured gap | departs | C-05 |
| P-18 | Critical point fitted or fixed | departs | C-08 |

## Effect on verdicts

No verdict changed. (Phase 7 later lowered the severity of D-01 and D-02; see 07_verification.md.)
