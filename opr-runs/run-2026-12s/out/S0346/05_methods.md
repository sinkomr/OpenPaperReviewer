# Phase 5: Methods deep-dive

## Topic 1: Lineshape and angular ST-FMR

**What the paper does.** S/A lineshape analysis at φ = 45° (Eq. 2) and angular fits in longitudinal and Hall channels (Eqs. 3-6).

**What standard practice requires.** Eq. 2 as in Liu et al. [C-004], valid when the non-Oersted field-like torque is small; angular decomposition as in [C-001].

**Assessment.** Sound in design. The angular fits follow the data well in Fig. 2 and, refitted by this review, reproduce the plotted conventional values (0.060 and −0.073 at 5 and 15 nm, with one inferred prefactor per nm of Pt). Gaps: RF power and frequency, Ms, Meff and device size not stated; two different "conventional" series (B-05).

**Claims affected.** B-05, F-02.

**What would close it.** A parameter table per device.

## Topic 2: Artifact correction (re-analysis of Fig. 2)

**What the paper does.** Solves Eq. 7 for Vnt and replaces S/A by η (p. 6).

**What standard practice requires.** Artifact voltages scale with length in the longitudinal and width in the Hall channel; show both routes agree and state the root rule [C-001].

**Procedure used by this review.** Data points were read from the vector paths of the arXiv source figure 2 (pdftocairo -svg; axes calibrated on gridlines; legend markers removed). Eqs. 3-6 were fitted by linear least squares (73 or 61 points per curve); the Hall fit includes the cos2φ and constant terms. Coefficients are tabulated in 00_extraction. With a = A^AHE, s = S^AHE, the AMR line is −a/(s+V) = (S^AMR+V)/A^AMR and the PHE line −a/(s+V) = (S^PHE+V)/A^PHE, each a quadratic in V. The efficiency is ξ = 0.0335 nm⁻¹ × t_Pt × η; the prefactor is the one that reproduces the conventional values from S/A, since Ms is not given.

**Results.**

| Solved relation | 5 nm: V (µV), ξ | 15 nm: V (µV), ξ |
|---|---|---|
| AMR as printed | complex (0.6 ± 31i), none | complex (−9.1 ± 11i), none |
| AMR, Hall sign reversed: a/(V−s) = (S^AMR+V)/A^AMR, physical root | −13.3, 0.086 | −10.1, 0.091 |
| same, other root | 73, −0.084 | 19.2, −0.39 |
| PHE as printed | complex (−11.4 ± 7.5i), none | −9.2 or −6.2, 0.48 or 0.29 |
| PHE, Hall sign reversed (V changes sign, ξ does not) | complex (11.4 ± 7.5i), none | 9.2 or 6.2, 0.48 or 0.29 |
| PHE, signs as plotted, −V in the PHE numerator only (not the form of [C-001]) | 4.6, 0.108 | 3.6, 0.125 |

Fig. 3a prints 0.085 and 0.090 (AHE-AMR); Fig. 3b prints 0.152 and 0.327 for Vnt/A^AMR, against 0.156 and 0.327 here.

Fitting Eqs. 3 to 6 to the fit curves drawn in Fig. 2, instead of the points, gives the same outcomes (checked in Phase 7). Checks: resampling the Hall fit coefficients from their covariance gives a real PHE root at 5 nm in 0.2 % of draws; shifting φ by up to ±6° gives none. The geometry ratio r = L/W (Vnt longitudinal = r × Vnt Hall) changes the AMR-route ξ from 0.078 to 0.105 (5 nm) and 0.069 to 0.129 (15 nm) for r = 0.5 to 4.

**Assessment.** Gap. The AMR route is reproducible only with a Hall-channel sign opposite to the plotted one and r = 1, neither stated. The PHE route does not give the plotted kind of value from the plotted data. The last table row yields values near the plotted AHE-PHE points, but its V is about a third of the AMR-route V in size, so it would still not be a consistency check. The review cannot tell which expression the plotted PHE points used.

**Claims affected.** C-04, C-05, D-01, D-02, F-02.

**What would close it.** Release of the coefficients, code, sign convention and device dimensions.

## Topic 3: DC linewidth modulation

**What the paper does.** α versus DC current density, both field directions (Eq. 8, Fig. 4).

**What standard practice requires.** As in [C-004]; checks against background resonances and heating [C-003].

**Assessment.** Sound for the sign (equal and opposite slopes at 5 nm). Gap for magnitude: inputs to Eq. 8 and the shunting model not given; only the 5 nm raw slopes shown.

**Claims affected.** E-02, E-03, F-02.

**What would close it.** Raw α(J) for thick samples, resistivities, fit-range test.

## Topic 4: Controls

**What the paper does.** Py/Pt series with conventional analysis; CoFeB thickness series for self-torque (SI3).

**What standard practice requires.** A control that differs only in the suspected artifact.

**Assessment.** Partial. Py differs in magnetoresistance, damping and interface, and received no angular, Hall or DC analysis. SI3 not supplied.

**Claims affected.** B-04, C-02, F-04.

**What would close it.** Full analysis on Py/Pt; power and frequency dependence of Vnt.

## Topic 5: Consistency between methods

**What the paper does.** Compares AHE-AMR, AHE-PHE and DC (Figs. 3a, 4c).

**What standard practice requires.** Agreement within stated uncertainty [C-001].

**Assessment.** Signs agree. Magnitudes do not: at 18 nm 0.070, 0.130 and 0.034.

**Claims affected.** D-02, E-03, F-02.

**What would close it.** An error budget including calibration.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** Error bars on Figs. 1, 3, 4, undefined; one value per thickness.

**What standard practice requires.** Stated meaning of error bars and device count; data access.

**Assessment.** Gap. No data or code statement; SI1-SI4 missing.

**Claims affected.** A-04, C-02, F-04.

**What would close it.** Define error bars, deposit data, post the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, supplement availability | departs | Topic 6 |
| P-2 | uncertainties and propagation | departs | F-02; Topic 6 |
| P-3 | calibration inputs stated | departs | Topics 1, 3 |
| P-4 | artifact-free control | departs | B-04; Topic 4 |
| P-5 | alternatives tested by measurement | not enough detail to tell | C-02; Topic 4 |
| P-6 | processing repeatable | departs | Topic 2 |
| P-7 | independent methods per headline | complies for sign, departs for size | E-04, F-02 |
| P-8 | conclusions matched to results | departs | B-04, F-02, F-05 |
| P-9 | values consistent and recomputable | departs | B-05, C-04, D-02, E-03 |
| P-10 | device count and error bars | not enough detail to tell | Topic 6 |
| P-11 | field-like torque small for S/A | not enough detail to tell | Topic 1 |
| P-12 | geometry factors in Eq. 7 | departs | C-04; Topic 2 |
| P-13 | routes agree and root stated | departs | D-02; Topic 2 |
| P-14 | linewidth bias checks | departs | E-02; Topic 3 |

## Effect on verdicts

No verdict changed.
