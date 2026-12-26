# Phase 5: Methods

## Topic 1: Samples and composition

**What the paper does.** Grows one undoped and one Fe-nominal batch (p. 13); XRD refinement for the undoped crystal only (Tables S1); states that the nominal composition is not the actual one (p. 4).

**What standard practice requires.** A measured dopant content and site, and a check for second phases (unverified judgement, P-20).

**Assessment.** Gap. The moments are assigned to Fe by growth recipe. The fitted n = 3.2e-3 is a moment density, not a composition. Whether the transport crystal is the magnetization crystal is not stated, so n and g may not describe the transport sample.

**Claims affected.** A-01, B-09, E-01, E-06, E-07.

**What would close it.** EDX/WDS or ICP on the measured crystals; doped-crystal XRD; several Fe contents.

## Topic 2: Magnetometry and fitting

**What the paper does.** Same crystal rotated for both orientations; global Brillouin fit with shared n; S scanned (Table S2-1).

**What standard practice requires.** Residuals shown; uncertainties that include model choice.

**Assessment.** Sound measurement design (same crystal, both axes, several temperatures, S dependence disclosed). Gap in the model: curves sit below the chi(T) data by about 0.2e-3 cm3/mol and 2 K data do not scale.

**Claims affected.** B-04, B-05, B-09.

**What would close it.** Residual plot; fits with a g or crystal-field distribution; ZFC/FC.

## Topic 3: Magnetotransport

**What the paper does.** Field sweeps at seven temperatures for two orientations, angle sweep at 8 K, I//c (pp. 6, 16).

**What standard practice requires.** Contact geometry, current, field symmetrization, and tests for current-distribution artefacts in longitudinal MR [C-003].

**Assessment.** Data are consistent across Fig. 3b-d and S3 (ratios recompute). Gaps: none of contacts, current, dimensions or crystal count is given; the control's field sweeps are missing; the zero-field values at 2 to 4 K (9.82, 5.17, 5.11 ohm cm) sit awkwardly with the smooth rho(T) of Fig. 3a.

**Claims affected.** C-03, C-04, C-05, C-08.

**What would close it.** Contact description, undoped rho(B), rho(T) overlaid with the zero-field sweep points, a second crystal.

## Topic 4: Transport model

**What the paper does.** Eq. (2)/(3) with one fitted f (main text); Eq. (S3.1) with alpha and 14 beta (supplement).

**What standard practice requires.** Compare the model with the primary curves; apply spin-disorder theory to the magnetic part of the resistivity [C-001, C-002]; test whether MR depends on M alone.

**Assessment.** Gap. The main-text model (f = -0.745) is shown only as a ratio; it misses the individual resistivities by about a factor of two at 8 K, 10 T. The supplementary fit (alpha = -0.180) has a coefficient four times smaller, peaks at 4 K, and keeps systematic residuals. Disclosing that fit is useful, and the supplement states its limits. The two models cannot both describe the data, and neither does.

**Claims affected.** D-01, D-02, D-04, D-05, E-01.

**What would close it.** Plot rho(B) for both orientations against M(B) measured on the same crystal at the same temperature.

## Topic 5: Uncertainty and replication

**What the paper does.** Errors on n, g, chi0; none on r_AMR, f, alpha, beta; no count of crystals.

**Assessment.** Gap, mostly minor: the headline AMR is large compared with any plausible reading error, but reproducibility across crystals is not shown.

**Claims affected.** C-05, C-06.

**What would close it.** Two or more crystals and stated uncertainties.

## Topic 6: Availability

Data on request; no code. The model equations are given in enough detail to recompute. A repository deposit of rho(B, T, theta) and M(B, T) would let the comparison in Topic 4 be made directly.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data in repository | departs | Topic 6 |
| P-2 | analysis reproducible | complies | Topic 6 |
| P-3 | same samples and values | departs | claims C-08, A-01 |
| P-4 | derived numbers recompute | complies for data; departs for model text | claims C-05, D-05 |
| P-5 | figures match text | complies mostly | claim B-06 |
| P-6 | separate data separate | complies | Fig. 3b and S3-1e are one 8 K data set, same panel values |
| P-7 | control shown | departs | claim C-04 |
| P-8 | alternatives measured | departs | claim E-01 |
| P-9 | evidence in proportion | departs | claims E-01, E-07 |
| P-10 | independent evidence | departs | claim E-01 |
| P-11 | conclusions match results | departs | claims C-04, E-07 |
| P-12 | processing described | complies | Topics 2, 4 |
| P-13 | sample number stated | departs | Topic 5 |
| P-14 | residuals consistent | departs | claims B-04, D-02 |
| P-15 | uncertainties | departs | Topic 5 |
| P-16 | calibration described | not enough detail to tell | Topic 3 |
| P-17 | MR versus M | departs | claim E-01 |
| P-18 | spin-disorder T dependence | departs | claim D-01 |
| P-19 | contact artefacts | not enough detail to tell | Topic 3 |
| P-20 | dopant content | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
