# Phase 5: methods deep-dive

## Topic 1: structure and strain

**What the paper does.** XRD theta-2theta and phi scans; c against thickness; a fitted depth profile (pp. 3-4, 11; Fig. 1).

**What standard practice requires.** Strain claims need the in-plane lattice constant as well; related work reports a and c against thickness [C-006].

**Assessment.** Gap. Orientation and c are well documented. a is not measured, there are no uncertainties, and the depth profile is inferred from thickness averages of different films.

**Claims affected.** A-05, A-06, E-04, E-05, E-02.

**What would close it.** Reciprocal-space maps and depth-resolved strain (cross-section electron diffraction) on the 3, 6 and 10 nm films.

## Topic 2: current-induced switching

**What the paper does.** 50 us pulses, in-plane field, Hall read-out (Figs. 2c-f).

**What standard practice requires.** Current-density definition, device numbers, J_c criterion, and a field-reversal test.

**Assessment.** Sound for the existence and polarity of switching: loops reverse with field sign and vanish at zero field. Gaps: one film per thickness, shunting through the Al cap not discussed, SR undefined, 40 nm swept only to about 1.65e7 A/cm2.

**Claims affected.** B-06, C-14.

**What would close it.** Device statistics, definitions, and a higher-current or harmonic test at 40 nm.

## Topic 3: harmonic Hall analysis

**What the paper does.** Eq. (1) from V1w curvature and V2w slope; Eq. (2) for efficiency.

**What standard practice requires.** Planar Hall correction or a measured reason to drop it [C-009]; separation of thermoelectric terms [C-010].

**Assessment.** Gap. The linear fits for 20 nm are clean and the sign agrees with switching; the magnitudes are apparent values. chi_FL is not reported.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** R_PHE/R_AHE per thickness, Nernst separation, traces for all thicknesses, resistivity.

## Topic 4: controls on the origin of the torque

**What the paper does.** Argues against DMI, sigma_z and composition gradients, with data only in S3-S5.

**What standard practice requires.** Interface controls (buffer and cap variation) [C-001]; substrate interfaces can carry torques [C-011].

**Assessment.** Gap in the supplied material. The reversed-gradient films, if as described, would be a useful control, but cannot be judged.

**Claims affected.** C-06, C-07, C-09, C-10, C-11, C-12, E-03.

**What would close it.** Buffer and cap series at 3 and 10 nm.

## Topic 5: first-principles calculation

**What the paper does.** FPLO and Wannier linear response for Mn1.5Co1.5Ga, a fixed at 5.77 A, four c values (pp. 8-9).

**What standard practice requires.** Stated tensor component, convergence, disorder treatment, measured geometry (unverified judgement).

**Assessment.** Gap: S6 and S7 not supplied; calculation structure differs from the films.

**Claims affected.** D-01 to D-07.

**What would close it.** Full tensor at measured a and c with convergence tests.

## Topic 6: depth model

**What the paper does.** Eqs. (3)-(5), fit of t_s and t_r to five points.

**What standard practice requires.** The stated conclusion should follow from the equations, with fitted parameters and uncertainties.

**Assessment.** Gap: see E-01, E-02. No torque is computed from the profile.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** An explicit spin-current source and boundary-condition calculation giving xi(t).

## Topic 7: consistency and availability

**What the paper does.** No data or code statement; supplementary items S1-S7 cited but not supplied.

**What standard practice requires.** Values that agree across text and figures; accessible data.

**Assessment.** Gap: xi_DL at 20 nm and 3 nm (C-04), SR at 6 nm (B-06), Eq. (5) misprint, wrong references (F-01).

**Claims affected.** C-04, B-06, F-01.

**What would close it.** Corrections, the supplement, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 3 |
| P-3 | Controls without the effect | not enough detail to tell | Topic 4 |
| P-4 | Processing steps described | departs | Topics 2, 6 |
| P-5 | Conclusions match results | departs | E-03, E-06 |
| P-6 | Numbers agree and recompute | departs | C-04, B-06, E-02 |
| P-7 | Device numbers and scatter | departs | Topic 2 |
| P-8 | In-plane lattice constant | departs | Topic 1 |
| P-9 | Planar Hall and thermal terms | departs | Topic 3 |
| P-10 | Interface torques excluded | departs | Topic 4 |
| P-11 | Bulk scaling of torque | departs | C-07 |
| P-12 | DFT settings stated | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
