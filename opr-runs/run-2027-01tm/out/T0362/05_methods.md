# Methods deep-dive

## Topic 1: Samples

**What the paper does.** Four MBE films differing at once in thickness (4 to 31 QL), x (0.47 to 0.67) and Te content (2.3 to 2.7). The pp transport row is taken from Ref. 26, whose film is 6 nm [C-003].

**What standard practice requires.** One variable changed at a time, or the confounding stated; imported data identified by sample.

**Assessment.** Gap. Trends cannot be assigned to one variable, and the pp transport and structure data may come from different films.

**Claims affected.** A-02, B-07, C-01.

**What would close it.** State which film each dataset comes from; a fixed-thickness series.

## Topic 2: Scanning tunneling spectroscopy

**What the paper does.** Room-temperature spectra at two tip heights, smoothed, normalized, linear band-edge fits (SI II). STM and STEM agree on quintuple-layer growth.

**What standard practice requires.** A stated criterion for edges and Dirac point with uncertainty, allowing for 3.5 kT broadening.

**Assessment.** Gap. Gap uncertainty ±0.10 eV; fit windows not given; calling the two tip heights surface and bulk is not validated.

**Claims affected.** B-01 to B-06.

**What would close it.** Low-temperature STS with unsmoothed curves.

## Topic 3: Magnetotransport and WAL

**What the paper does.** Four-probe lock-in on films with hand-soldered indium contacts; symmetrization; COMSOL geometry factors; tensor inversion; HLN fits. The handling of contact geometry is a sound step and the HLN curves reproduce on recomputation.

**What standard practice requires.** Signed Hall data per film; multi-carrier analysis where R_H is nonlinear; listed geometry factors; field-angle or gate dependence for channel assignment [C-005] [C-006].

**Assessment.** Gap. One film's Hall trace; a single-density reading of a nonlinear Hall curve; no factors listed; perpendicular field only in this paper (Ref. 26 has a parallel-field comparison for a similar 6 nm film).

**Claims affected.** C-01 to C-06, F-02, F-03.

**What would close it.** The items above.

## Topic 4: Twin-boundary transport analysis

**What the paper does.** Eqs. (9), (10) with a = 100 nm, h = 10 nm; rejects sigma_twin giving rising mu between 13 and 14 T.

**What standard practice requires.** A fit to both tensor components with residuals and stated assumptions.

**Assessment.** Gap. A constant-mobility single carrier does not describe the data (the paper treats mu as field dependent without modelling why); the rejection criterion survives only for same-sign carriers; sigma_twin scales with a/h.

| h (nm), a = 100 nm | sigma_twin ceiling (S) | mu_twin ceiling (cm^2/Vs) |
|---|---|---|
| 5 | 1.5e-3 | 283 |
| 10 | 7.3e-4 | 142 |
| 21 | 3.5e-4 | 67 |
| 34 | 2.1e-4 | 42 |

This table is the review's arithmetic: sigma = 7.3e-5 S x a/h, mu = sigma/(3.22e13 cm^-2 x e).

**Claims affected.** F-02 to F-05.

**What would close it.** Multi-carrier fit and measured geometry.

## Topic 5: STEM and defect statistics

**What the paper does.** HAADF-STEM and EDS that resolve quintuple layers, an interface Sb layer and both twin types (sound). Density quoted without a method.

**Assessment.** Gap for statistics.

**Claims affected.** D-02, D-05, F-03.

**What would close it.** Plan-view mapping of boundary length per area.

## Topic 6: Calculations

**What the paper does.** DFT DOS and band structures of three cells with spin-orbit coupling (SI III); a toy BHZ lattice (SI IV). Parameters are largely listed.

**Assessment.** Gap: relaxation, convergence and the DOS-to-density step are not described; lambda is not tied to the material.

**Claims affected.** E-01 to E-05.

**What would close it.** Relaxed-cell statement, integration formula, a derived coupling.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 3; no raw data files |
| P-2 | analysis repeatable | departs | Topics 2, 3 |
| P-3 | uncertainties given | departs | Table II, bound |
| P-4 | assumptions propagated | departs | Topic 4 |
| P-5 | calibrations described | departs | Topics 2, 3 |
| P-6 | effect-absent comparison | departs | F-05 |
| P-7 | alternatives measured | departs | C-03, C-04 |
| P-8 | processing robust | not enough detail to tell | Topics 2, 4 |
| P-9 | conclusions matched | departs | F-05, F-06 |
| P-10 | independent evidence | departs | F-05 |
| P-11 | tier-3 exclusions | departs | E-04, F-05 |
| P-12 | values beyond limits | departs | C-02 (surface density) |
| P-13 | consistency | departs | B-04, B-05, Fig. 2 caption |
| P-14 | numbers recomputable | departs | E-02; others reproduce |
| P-15 | sample numbers stated | departs | D-05 |
| P-16 | selections disclosed | not enough detail to tell | D-04, F-03 |
| P-17 | multi-carrier validity | departs | F-02 |
| P-18 | WAL channels and bulk | departs | C-04 |
| P-19 | STS resolution | departs | B-01, B-04 |
| P-20 | DFT adequacy | not enough detail to tell | E-01, E-02 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
