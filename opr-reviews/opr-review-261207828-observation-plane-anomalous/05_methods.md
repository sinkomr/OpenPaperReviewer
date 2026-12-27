# Phase 5: Methods deep-dive

## Topic 1: Thermoelectric measurement and normalisation

**What the paper does.** Steady-state heater/sink set-up in a PPMS, sample and heater suspended, two T-type thermocouples on the top surface, gold-wire voltage leads with silver paste (p. 2, Fig. 2a). S_xy = -V_y/Delta T_x. Linearity in grad T_x and heater power checked at ~150 K (Fig. 2c).

**What standard practice requires.** Temperature and voltage measured at defined positions, the coefficient taken from the slope of V against Delta T, and the geometric factor between V_y/Delta T_x and E_y/grad T_x stated. Manganite films give large M-odd transverse voltages from very small cross-plane gradients, so the thermal boundary conditions matter [C-008].

**Assessment.** Sound in design and in the linearity check. Gap: sample size, thermocouple separation, contact separation and the Delta T used for loops are not stated, and thermocouple calibration in field is not mentioned. The heater-on Delta T implied by Fig. S2 (about 37 K at ~150 K mean) is a sizeable fraction of T.

**Claims affected.** B-04, B-06, D-06.

**What would close it.** Dimensions and geometry factor; Delta T for each data set; field calibration of the thermocouples.

## Topic 2: Extraction of the M-odd signal in LCMO and the angular analysis

**What the paper does.** Half the difference of S_xy between remanent states at H = 0 (Eq. S3); angular dependence from raw V_y at 2000 Oe separated into first and second harmonics (Fig. S2); S_IPANE(theta) in Fig. 2d from an unspecified procedure ("also applies").

**What standard practice requires.** Each processing step described; for in-plane responses, the one-fold components from field misalignment and from out-of-plane gradients measured and subtracted, for example with full field-angle maps [C-002].

**Assessment.** Sound for removing M-even terms (B-05). Gap: the field and extraction procedure for Fig. 2d are not given; the cos theta first harmonic (which a grad T_z term would produce) is not separately reported; the 10-15 deg phase offset is attributed without test (B-10).

**Claims affected.** B-08, B-10.

**What would close it.** Report the sin theta and cos theta first-harmonic amplitudes separately and test the cos theta term against a deliberate grad T_z change.

## Topic 3: Magnetometry and the direction of M

**What the paper does.** In-plane SQUID loops that match the thermoelectric loops (Figs. 2b, 3b); out-of-plane loops with H along z (Fig. S3c); for Co only M/Ms insets.

**What standard practice requires.** For a response attributed to an in-plane component of M, the actual direction of M during the measurement should be measured or modelled with known anisotropy, especially where the same low symmetry that allows the response also allows canting.

**Assessment.** Gap. In LCMO, the monoclinic C2h symmetry of the trilayer [C-003] allows the remanent M along y to carry a switching M_z; Fig. S3(c) does not test this (C-01). In Co S2, magnetocrystalline anisotropy tilts M out of the plane by degrees at the fields used (Topic 4). Substrate (paramagnetic NdGaO3) background and detection limits are not described.

**Claims affected.** C-01, C-03, C-04, D-05, D-12.

**What would close it.** Vector magnetometry or polar Kerr loops with H along y for LCMO; torque or vector magnetometry of S2 at 3-9 T with H along x.

## Topic 4: High-field extrapolation in Co S2 and two contributions it does not separate

**What the paper does.** S_xy^odd(H) = aH + bM(H), linear fit above 3 T, intercept = S_IPANE (Eq. S4). Controls: +/-2 deg field tilt, 180 deg flip about x (SM IV).

**What standard practice requires.** The fit model should match the physics in the fitted range (P-39); in three-dimensional crystals, out-of-plane transport must be considered [C-004].

**Assessment.** Gap. The model assumes M is fixed along x above 3 T. Two effects shared by every control shown are not modelled. The estimates below are the reviewer's own; they are order-of-magnitude and use stated assumptions.

(a) *Anisotropy-driven canting.* The c axis of S2 is in the xz plane, 62 deg from z, so 28 deg from x. Energy per volume: E = K1 sin^2(28 deg - a) + K2 sin^4(28 deg - a) - Ms B cos a + (1/2) mu0 Nz Ms^2 sin^2 a, with K1 = 4.1 x 10^5 and K2 = 1.4 x 10^5 J/m^3 at 300 K [C-007], Ms = 1.42 x 10^6 A/m (from the paper's 4 pi Ms = 17857 G), and Nz from 0 to 1 (crystal shape not stated). Numerical minimisation gives a tilt a of 4.5, 3.6 and 3.0 deg at 3 T and 1.7, 1.5 and 1.4 deg at 9 T for Nz = 0, 0.5 and 1. The tilt is toward c and so out of the plane. With a conventional-ANE scale of 0.22 microvolt/K for M along z in S2 (read from Fig. 4f), the term 0.22 sin a is 0.011-0.017 microvolt/K at 3 T and 0.005-0.006 at 9 T. A straight-line fit over 3-9 T then extrapolates to 0.014-0.021 microvolt/K at H = 0, with slope -0.001 to -0.0017 microvolt/(K T). The signal reported is 0.017. The sign of this term relative to Q_zx is not determined here. The term reverses with M, flips with the crystal, vanishes for H along y (y is perpendicular to c) and does not depend on a +/-2 deg field tilt.

(b) *Internal out-of-plane gradient.* With rho_c = 10.32 and rho_ab = 5.55 microohm cm [C-001], electron-dominated heat conduction (Wiedemann-Franz, an assumption here) gives kappa_c/kappa_ab of about 0.54. For c at 62 deg from z: kappa_xz = (kappa_c - kappa_ab) sin 62 cos 62 = -0.19 kappa_ab and kappa_zz = 0.90 kappa_ab. With adiabatic top and bottom faces, grad T_z/grad T_x = -kappa_xz/kappa_zz, about 0.21. The conventional term E_y = -mu0 Q_xx M_x grad T_z then contributes about 0.21 times the conventional ANE scale (0.22-0.51 microvolt/K in these crystals, Fig. 4c,f), i.e. of order 0.05-0.1 microvolt/K. Phonon conduction, the sample's aspect ratio and heat entry over the end faces would reduce this, and its sign relative to Q_zx is again undetermined. It flips with the crystal (the tilt of c flips) and vanishes for H along y. The thermocouples on the top surface do not see it.

Both estimates are at least as large as the reported 0.017 microvolt/K. Neither shows the paper is wrong. They show that the controls given do not separate Q_zx from these contributions.

**Claims affected.** D-05, D-06, D-08, D-09, D-12, D-13, E-01.

**What would close it.** Measure M_z(H) and a cross-thickness Delta T in S2; or use a thin plate or film of the same orientation where grad T_z is suppressed; or model and subtract both terms using measured anisotropy constants and thermal-conductivity anisotropy.

## Topic 5: Controls and nulls

**What the paper does.** LCMO: zero for M along the C2 axis (Fig. 2d), S_xx check (Fig. S3d), out-of-plane loops (Fig. S3c). Co: S1 (0001) null for in-plane H (Fig. 4c), S2 null for H along y (Fig. 4f, S5b), field-tilt and crystal-flip tests (Fig. S4).

**What standard practice requires.** A comparison in which the effect should be absent, and tests of each ordinary alternative by measurement (core controls card).

**Assessment.** Sound and informative: the symmetry nulls in both platforms are the strongest evidence in the paper, and the tilt test quantitatively bounds field misalignment (about 0.008 microvolt per degree, so about 11 deg would be needed). Gap: the alternatives of Topics 3 and 4 share all the selection rules; S1's null has no stated detection limit.

**Claims affected.** C-04, D-03, D-05, D-11, D-12, D-13.

**What would close it.** As Topics 3 and 4.

## Topic 6: Samples and characterisation

**What the paper does.** PLD growth with full conditions (SM I) and one omega-2theta scan; two bulk Co crystals characterised by one reflection each.

**What standard practice requires.** Thickness of the measured film; more than a symmetric scan for epitaxy or orientation; twin and stacking-fault characterisation for in-plane responses, which twins can cancel [C-004]; number of samples made and measured.

**Assessment.** Gap (moderate). Layer thicknesses, crystal dimensions, orientation accuracy, azimuth, twinning and sample counts are not given. The LCMO symmetry is supported by Dai et al.'s structural work on the same family [C-003].

**Claims affected.** B-01, B-02, D-01, D-02, E-01.

**What would close it.** Thicknesses, a Laue or pole figure for Co, and a statement of how many samples were measured.

## Topic 7: Uncertainty, statistics and availability

**What the paper does.** Error bars in Figs. 2-3, S5, S6 without stated origin; headline values without uncertainty; no data statement.

**What standard practice requires.** Each value with an uncertainty and its origin, fit uncertainties, a data availability statement.

**Assessment.** Gap. Values are reproducible across figures to about 10-30 % (B-04, D-06), but no budget is given and data are not available.

**Claims affected.** B-04, D-06.

**What would close it.** Uncertainty budgets, fit-range sensitivity, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 2 |
| P-3 | Same value everywhere | complies | B-04, D-06 |
| P-4 | Derived numbers recomputable | complies | A-01, D-07, D-08 |
| P-5 | Figures show what text says | complies | B-03, B-13 (offset noted) |
| P-6 | Separate data in separate panels | complies | Figs. 3a/b, S4a/b differ |
| P-7 | Control where effect absent | complies | Topic 5 |
| P-8 | Protection against expectation | not enough detail to tell | not discussed |
| P-9 | Alternatives tested by measurement | departs | C-04, D-05, Topics 3-4 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | E-01 (thermoelectric plus magnetometry, but M direction not measured) |
| P-12 | Conclusions no stronger than results | departs | A-08, E-02, E-03 |
| P-13 | Values beyond limits | complies | E-03 |
| P-14 | Processing steps described | not enough detail to tell | Topic 2 |
| P-15 | Unprocessed data shown | complies | Fig. 4f, Fig. S2 |
| P-16 | Robustness to processing | not enough detail to tell | D-06 |
| P-17 | Number of samples stated | departs | Topic 6 |
| P-18 | Effect sizes with uncertainties | departs | Topic 7 |
| P-19 | Analysis choices disclosed | not enough detail to tell | D-06 |
| P-20 | Scatter fits errors | complies | Figs. 2d, S5c |
| P-21 | Uncertainty stated | departs | B-04, D-06 |
| P-22 | Uncertainty propagated | departs | B-04 |
| P-23 | Calibration described | departs | Topic 1 |
| P-24 | Heat flow and gradient uniformity | not enough detail to tell | B-06, B-07 |
| P-25 | Probe geometry | departs | B-04, Topic 1 |
| P-26 | Transverse temperature difference | departs | B-10, D-05, Topic 4 |
| P-27 | Other contributions excluded | departs | A-07, C-04, D-05 |
| P-28 | Magnetometry sample details | departs | B-03 |
| P-29 | Substrate background | not enough detail to tell | B-03 |
| P-30 | Detection limit | departs | C-01, D-03 |
| P-31 | Demagnetisation and shape | departs | D-05, Topic 4 |
| P-32 | Peaks assigned | complies | B-02, D-01 |
| P-33 | Undetected phases | not enough detail to tell | B-02 |
| P-34 | More than a symmetric scan | departs | B-02, D-01, D-02 |
| P-35 | Growth conditions | complies | B-01 |
| P-36 | Thickness of measured film | departs | B-01 |
| P-37 | Strain measured | not applicable | relied on [C-003] |
| P-38 | Signal from film, not buffer | not enough detail to tell | C-04 |
| P-39 | Model form justified | departs | D-06, Topic 4 |
| P-40 | Residuals shown | departs | B-08 |
| P-41 | Fixed choices and sensitivity | departs | D-06 |
| P-42 | Fit uncertainties | departs | D-06 |
| P-43 | Field at sample | not enough detail to tell | B-13 |
| P-44 | Sweep protocol | not enough detail to tell | B-13 |
| P-45 | Samples made and measured | departs | E-01 |
| P-46 | Independent preparations | not enough detail to tell | E-01 |
| P-47 | One-fold extrinsic components separated | departs | B-10, C-04 |
| P-48 | Out-of-plane transport in 3D crystal | departs | D-05, D-13 |
| P-49 | Actual M direction | departs | C-01, C-04, D-05 |
| P-50 | Twins characterised | departs | D-01, Topic 6 |

## Effect on verdicts

No verdict changed. The Topic 4 estimates were made during Phase 3 and are already reflected in D-05, D-06, D-08, D-09, D-12 and D-13.
