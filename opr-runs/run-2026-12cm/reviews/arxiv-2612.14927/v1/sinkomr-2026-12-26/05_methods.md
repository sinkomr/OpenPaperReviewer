# Phase 5: Methods deep-dive

Calculations marked "this review" used an independent Python implementation of Eq. 2 and Eq. S16 (NumPy, SciPy least squares). Input data were 96 χT points read by pixel colour from the 2000×1520 image of Fig. 3 (reading uncertainty about ±0.02 cm3 K/mol) and 285 points sampled from the fitted curves of Fig. 3c. The Fig. 3c input is the paper's own model curve, not raw data, which favours the paper's solution. Sigma followed Eq. S17 for χT and 0.005M + 0.002 µB for M.

## Topic 1: Preparation and identification

**What the paper does.** Four synthesis conditions; PXRD and SEM; no composition analysis.

**What standard practice requires.** Indexing or refinement against the claimed structure and an independent composition measurement (unverified judgement, P-10, P-11).

**Assessment.** Gap. Peaks at 8.8, 9.0, 10.1 and 11.1° are not reflections of the Fig. 1 cell (Cu Kα assumed); they are self-consistent with a contracted hexagonal MIL-88B cell of about a ≈ 10.1 Å, c ≈ 20.1 Å (this review: (002), (100), (101) give 8.8, 10.1, 11.0°), as the figure's labels suggest. The HCl pattern shows no (100) or (101) peak and has lines at 14.0 and 15.7° that are not assigned. The measured batch is not named.

**Claims affected.** A-02, A-03, A-04, E-08.

**What would close it.** Le Bail fit of the measured batch; ICP; TGA.

## Topic 2: Magnetometry, holder and normalization

**What the paper does.** Separate holder runs; linear holder fit; nominal molar units; fitted n, s and M0.

**What standard practice requires.** Holder subtraction and a measured sample mass and molar mass including guests (unverified judgement, P-12).

**Assessment.** Holder measurement and reporting of raw and corrected data are sound. Gaps: n = 0.73 is unexplained; M0 = 8.6e-6 emu is 55 % of the holder signal and carries about 22 % of χT at 400 K (1.40 of 6.4); the holder's M(H) slope implies −1.1e-5 emu at 500 Oe against −1.57e-5 emu from M(T), a difference within the stated ±1e-5 emu offset but comparable to M0. The M(H)/M(T) scale differs between temperatures: M/B from the Fig. 3c curves at 0.3 T is about 1.18 µB/T at 2 K against 1.14 from the FC point, while at 10 K the isotherm is 10 % below M(T). One factor s cannot remove both.

**Claims affected.** B-01, B-05, C-01, C-03, C-04, C-10, C-11.

**What would close it.** Reweighed, degassed sample in a sealed holder; M(T) and M(H) in one sequence.

## Topic 3: Spin-model fitting

**What the paper does.** Weighted joint fit, seven parameters, starts near one point (SI S2.4).

**What standard practice requires.** A search over the physically allowed coupling ratios and a report of correlations (unverified judgement, P-13, P-14).

**Assessment.** The implementation is correct (Table S2 reproduced; main fit reproduced: J1 −143.9, J2 −72.3 K). The search is not. This review ran starts over J1 = −10 to −300 K and J2/J1 = 0.1 to 6:

| Solution | J1 (K) | J2 (K) | J2/J1 | c | n | χ² χT | χ² M | total | first gap (K) |
|---|---|---|---|---|---|---|---|---|---|
| paper's branch | −143.9 | −72.3 | 0.502 | 0.117 | 0.753 | 529 | 132 | 661 | 1.43 |
| second | −17.7 | −34.7 | 1.96 | 0.118 | 0.723 | 871 | 224 | 1095 | 1.35 |
| paper's branch, M0 = 0 | −103.8 | −52.3 | 0.504 | 0.108 | 0.718 | 1247 | 99 | 1346 | 1.51 |
| second, M0 = 0 | −22.4 | −44.1 | 1.97 | 0.125 | 0.750 | 1066 | 296 | 1362 | about 1.3 |

With M0 free the paper's branch is preferred by Δχ² ≈ 430; the second solution then uses M0 = −1.0e-5 emu. With M0 = 0 the two are equal within 16, and with M0 restricted to M0 ≥ 0 the second goes to that bound. The choice therefore rests on the offset and on a data set whose isotherms favour the paper's branch; neither fits χT within errors (about 6 to 11 per point). The second branch is near the crossing of the (F,S) = (1,0) and (0,1) levels at J2/J1 = 2; the paper's list of ground states stops at 1. A χT-only fit of the paper's model reaches χ² = 49 with J1 = −183 K, n = 0.54 and θ at its bound of −10 K, showing how weakly χT alone fixes the parameters.

**Claims affected.** C-01, C-02, C-06, C-07, E-02, E-03.

**What would close it.** The same search on the raw data; spectroscopy of the excited levels.

## Topic 4: Antisymmetric exchange and anisotropy

**What the paper does.** Profile in D1 with D2 = 0; free fits with non-negative D1, D2; D(Ni) free.

**What standard practice requires.** Both relative signs and the correlation between terms (unverified judgement, P-14).

**Assessment.** Gap. This review, at J1 = −142.72, J2 = −71.74 K:

| D1 (K) | D2 (K) | levels above ground (K) | change in χT, 1.8–400 K |
|---|---|---|---|
| 1 | 0 | 3.50, 3.50, 5.54 | −20 % at 2 K |
| 1 | −1 | 1.52, 1.52, 1.53 | < 0.1 % |
| 5 | −5 | 1.56, 1.56, 1.72 | ≤ 2.1 % |
| 10 | −10 | 1.68, 1.68, 2.30 | ≤ 8.6 % |

With the other seven parameters refitted to the digitized data and D2 = −D1, χ² is 661, 660, 659, 653 and 636 for |D1| = 1, 2, 5, 10 and 20 K (661 at D = 0), so the changes at fixed parameters in the table are absorbed by the refit.

D(Ni) of ±5 K changes χT(2 K) by under 0.2 % but shifts the triplet components by about 0.3 K.

**Claims affected.** D-01, D-02, C-07, E-04.

**What would close it.** Signed D2 in the fits; EPR or neutron spectroscopy.

## Topic 5: Statistics and uncertainty

**What the paper does.** Formal errors from the Jacobian scaled by reduced χ² = 1.28; a "systematic range"; abstract values ±15, ±8 K.

**What standard practice requires.** Uncertainties that include model and normalization choices, with residuals consistent with the noise (P-2, P-9).

**Assessment.** Gap. One sample, one run. The pooled χ² mixes 584 closely fitted field readings with 96 poorly fitted temperature points. The systematic range is a strength, but the abstract's ±15 K is narrower than it (−113 K) and Δ and Bc are quoted without it.

**Claims affected.** C-01, C-03, C-07, E-04.

**What would close it.** Separate residual plots; ranges carried into the abstract.

## Topic 6: Availability

**What the paper does.** Data and scripts on request.

**What standard practice requires.** A deposited data set (core card C-AVAILABILITY).

**Assessment.** Gap: no deposit, no coordinates of the AI structure. The model is described well enough to reimplement, which this review did.

**Claims affected.** none directly.

**What would close it.** Deposit raw .dat files, scripts and the CIF.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties cover assumptions | departs | Topic 5; C-07, E-04 |
| P-3 | mass, normalization, holder calibration | departs | Topic 2; C-04 |
| P-4 | alternatives tested by measurement | departs | B-06, E-07 |
| P-5 | processing stated and harmless | complies in description; choices change results | Topic 2; C-08, C-10 |
| P-6 | independent lines of evidence | departs | C-07, E-03, E-08 |
| P-7 | internal consistency and recomputation | departs | B-05, C-10, A-05 |
| P-8 | sample identity per result | departs | Topic 1; A-02 |
| P-9 | residuals against uncertainties | departs | C-03 |
| P-10 | phase indexed against claimed structure | departs | Topic 1; A-02, A-03 |
| P-11 | composition measured | departs | Topic 1 |
| P-12 | mass and absolute moment consistent | departs | Topic 2; C-04 |
| P-13 | parameter search wide enough | departs | Topic 3; C-01 |
| P-14 | correlations reported | departs | Topics 3, 4 |

## Effect on verdicts

No verdict changed.
