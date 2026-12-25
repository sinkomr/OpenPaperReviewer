# Methods deep-dive

## Topic 1: Diffraction and composition

**What the paper does.** X-ray (I11) and neutron (POWGEN) refinement (Fig. 2, Table I).

**What standard practice requires.** Visual fit and residuals besides R factors [C-013], impurity detection limits, and the composition of the pieces measured.

**Assessment.** Sound for the structure and N occupancy of the powders examined. Gap: no detection limits, no independent N analysis, no link between refined powder and measured pieces.

**Claims affected.** A-03, A-04, A-05, E-04.

**What would close it.** Refine the measured pieces; state limits.

## Topic 2: Magnetometry

**What the paper does.** ZFC/FC at 10 Oe (Fig. 4c).

**What standard practice requires.** Demagnetization correction for the sample shape [C-011].

**Assessment.** Good: clear transition, ZFC and FC both shown. Gap: no shape, mass or demagnetizing factor; no M(H) although the methods say a 2 K field sweep was made.

**Claims affected.** C-05, C-06, E-04.

**What would close it.** Report geometry and M(H).

## Topic 3: Specific heat

**What the paper does.** One C/T curve, fit above Tc (Fig. 4b).

**What standard practice requires.** An in-field normal-state reference, entropy balance, and comparison of the jump with weak coupling [C-021].

**Assessment.** Gap: the data and fit violate entropy balance (C-03); no field data; no fraction; most air-exposed sample. The presence of an anomaly is a sound observation.

**Claims affected.** C-03, C-04, C-14, E-04.

**What would close it.** Data below 1 K and above Hc2 on a protected piece.

## Topic 4: Transport and critical field

**What the paper does.** ρ(T) in fields (Figs. 4a, 5).

**What standard practice requires.** One stated Tc criterion, the fitted function matching the plotted one, and tabulated points.

**Assessment.** Sharp transitions and a systematic field suppression are sound. Gap: zero-field Tc differs between figures; formula and curve differ; two field labels mismatch; no Hc2 uncertainty.

**Claims affected.** C-02, C-09, C-10, D-03.

**What would close it.** Identify samples; refit with the stated function; tabulate.

## Topic 5: Computation

**What the paper does.** PBE bands and finite-displacement phonons (Fig. 3).

**What standard practice requires.** Converged and documented settings for every cell used; LO–TO correction only for an insulator (unverified judgement).

**Assessment.** Primitive-cell convergence tests are reported (sound). Gap: defect-cell calculation undocumented, one configuration; non-analytic correction on a semimetal.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Document the SQS calculation; add configurations.

## Topic 6: Controls, replication and availability

**What the paper does.** An argon-melted La control; "multiple samples" for heat capacity.

**What standard practice requires.** Show the control and state the number of samples.

**Assessment.** The control design is good; its data, the replicates and any data/code statement are missing.

**Claims affected.** C-08, C-13, D-01.

**What would close it.** Plot them; deposit data and input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | B-04; Topic 5 |
| P-3 | uncertainties stated | departs | C-02, C-09; Topic 4 |
| P-4 | uncertainty propagated | departs | C-09 |
| P-5 | calibration described | not enough detail to tell | Topics 2, 4 |
| P-6 | control shown | departs | D-01 |
| P-7 | alternatives measured | departs | D-03, E-04 |
| P-8 | processing described | not enough detail to tell | Topic 3 |
| P-9 | raw data | departs | Topic 6 |
| P-10 | robustness to choices | departs | C-03, C-09 |
| P-11 | tier-3 evidence | departs | E-05 |
| P-12 | independent evidence | complies | C-02, A-03 (structure and transition each seen by more than one method) |
| P-13 | conclusions match results | departs | E-03, E-04 |
| P-14 | values beyond limits | departs | C-03, C-05 |
| P-15 | consistent values | departs | C-02, A-06 |
| P-16 | recomputable numbers | departs | C-09 |
| P-17 | figures match text | departs | B-01, C-10 |
| P-18 | separate data | complies | Figs. 4a and 5a show different data |
| P-19 | sample number | departs | C-13 |
| P-20 | effect sizes | departs | C-04 |
| P-21 | choices disclosed | departs | C-10 |
| P-22 | scatter | complies | Fig. 4b and 5b scatter is compatible with measurement noise |
| P-23 | demagnetization | departs | C-05 |
| P-24 | jump vs weak coupling | departs | C-04 |
| P-25 | entropy balance | departs | C-03 |
| P-26 | residuals and limits | departs | A-04 |
| P-27 | DFT phonon practice | departs | B-03, B-04 |

## Effect on verdicts

No verdict changed.
