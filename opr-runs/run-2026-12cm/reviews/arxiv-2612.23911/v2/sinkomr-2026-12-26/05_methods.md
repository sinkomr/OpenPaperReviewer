# Phase 5: Methods

## Topic 1: Time-resolved x-ray diffraction and the lattice constant

**What the paper does.** d from the centre of mass of the FeRh(002) peak, 17 ps resolution, error bars from two consecutive measurements (pp. 2–3).

**What standard practice requires.** Centre-of-mass analysis of a homogeneously excited film with stated geometry [C-005].

**Assessment.** Sound for d as an average. Gaps: two measurements give a weak error estimate, and Fig. 1 and Fig. 2 disagree by about 2 mÅ at matching conditions.

**Claims affected.** A-01, A-08.

**What would close it.** The raw d(T, t) files and the run conditions of each figure.

## Topic 2: Temperature and energy calibration

**What the paper does.** Base temperature from the AFM lattice constant; Qabs from the low-T expansion (pp. 2–3). Neither the values nor uncertainties are printed.

**What standard practice requires.** Report calibrated values and their uncertainty (JCGM 100:2008, not opened; unverified judgement).

**Assessment.** Gap. The capped film's low-T step changes only from 1.9 to 2.3 mÅ between 3 and 10 mJ/cm².

**Claims affected.** B-03, D-06, F-01.

**What would close it.** A table of Qabs, ∆T and δ per case.

## Topic 3: Thermodynamic model and its constants

**What the paper does.** Eqs. (1)–(5) with literature expansion coefficients and heat capacities and a latent heat read from the data.

**What standard practice requires.** Fitted thermodynamic constants checked against calorimetry [C-002] and Clapeyron consistency with the pressure coefficient [C-006].

**Assessment.** The static part is sound: it reproduces the unexcited data. Gap: Qtr is 2.6–3.7 times the values from Clapeyron and calorimetry, and the threshold reference (heating branch) is not tested.

**Claims affected.** A-05, B-04, C-02, D-06, F-01, F-05.

**What would close it.** Model curves for measured Qtr and for both references, with ∆Ttr fitted.

## Topic 4: Elastic modelling of pressure and acoustic terms

**What the paper does.** Peff and ∆τ from clamping (p. 4); ∆T_ac from a 1D wave simulation averaged over t_c (p. 5).

**What standard practice requires.** Stated averaging rule and sensitivity to assumed times.

**Assessment.** The quasi-static elasticity is sound and recomputes. Gap: the bare-film average over t_c does not give 3 K, and the result depends strongly on t_c.

**Claims affected.** D-01, E-03, E-04.

**What would close it.** The averaging code and a t_c sensitivity table.

## Topic 5: Controls and discrimination

**What the paper does.** Two films, two fluences, laser-off static loops, and a capped film without direct photoexcitation.

**What standard practice requires.** A measurement whose outcome differs between the claimed mechanism and the alternatives.

**Assessment.** The capped film is a good control against direct electronic excitation. Gap: nothing separates a pressure shift from finite-rate superheating, and ∆Ttr is not extracted independently of the model.

**Claims affected.** C-02, F-03, F-04, G-04.

**What would close it.** Delay-resolved apparent ∆Ttr; films with a different substrate expansion or thickness.

## Topic 6: Availability

**What the paper does.** Cites a Zenodo deposit and a public analysis package.

**What standard practice requires.** A working identifier.

**Assessment.** Gap: the DOI is not registered on the review date [C-010].

**Claims affected.** G-07, B-03.

**What would close it.** Publishing the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | working data identifier | departs | G-07 |
| P-2 | analysis code or detail | not enough detail to tell | E-03; Topic 4 |
| P-3 | uncertainties on headline values | departs | F-01 |
| P-4 | propagation into derived values | departs | D-06 |
| P-5 | temperature and fluence calibration | not enough detail to tell | Topic 2 |
| P-6 | control without the effect | departs | C-01; Topic 5 |
| P-7 | blinding or pre-fixed analysis | not applicable | physics model study |
| P-8 | alternatives tested by measurement | departs | C-02 |
| P-9 | processing steps described | complies | B-02 |
| P-10 | unprocessed data available | departs | G-07 |
| P-11 | robustness to model choices | departs | A-05, E-04 |
| P-12 | evidence proportionate | departs | G-04 |
| P-13 | independent lines of evidence | departs | F-03 |
| P-14 | conclusions matched to results | departs | G-04 |
| P-15 | values beyond literature acknowledged | departs | B-04 |
| P-16 | consistency of samples and values | departs | A-07, A-08 |
| P-17 | derived numbers recompute | departs | E-03 |
| P-18 | figures show what text says | departs | E-03, A-08 |
| P-19 | separate data are distinct | complies | Fig. 2 panels show different scatter; A-08 |
| P-20 | sample and repeat numbers | complies | two films, two measurements per point |
| P-21 | effect sizes with uncertainties | departs | F-04 |
| P-22 | analysis choices disclosed | not enough detail to tell | E-04 |
| P-23 | scatter against error bars | not enough detail to tell | Topic 1 |
| P-24 | centre-of-mass analysis valid | complies | A-01 |
| P-25 | lateral clamping justified | complies | A-02, G-01 |
| P-26 | latent heat consistency | departs | B-04 |
| P-27 | measured pressure coefficient | departs | D-03 |
| P-28 | reference temperature justified | departs | A-05 |

## Effect on verdicts

No verdict changed.
