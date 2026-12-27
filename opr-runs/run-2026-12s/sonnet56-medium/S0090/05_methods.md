# Phase 5: Methods deep-dive

## Topic 1: Normalizing by laser power in the two-photon spectrum
**What the paper does.** Divides the current under 3 V bias by the Ti:sapphire power (II.E).
**What standard practice requires.** A quadratic response is normalized by power squared after a power law is verified, with dark current subtracted (unverified judgement, P-14, P-15).
**Assessment.** Gap. The source power varies about 70-fold (0.43 to 31 mW, Fig. A5). Digitized products PR x P:

| E_ph (eV) | P (mW) | PR (nA/W) | PR x P (pA) |
|---|---|---|---|
| 1.155 | 0.44 | 2.0 (median of the noisy peak; max 3.3) | 0.9 (max 1.4) |
| 1.20 | 4.3 | 0.31 | 1.3 |
| 1.225 | 0.91 | 0.76 | 0.7 |
| 1.275 | 6.1 | 0.35 | 2.1 |
| 1.313 | 2.7 | 0.57 | 1.6 |
| 1.35 | 14 | 0.31 | 4.4 |
| 1.493 | 30 | 0.55 | 17 |
| 1.70 | 17 | 1.43 | 25 |
| 1.80 | 7.3 | 2.9 | 21 |

Reading uncertainty about 30 percent below 1.33 eV and 15 percent above. Power minima: 1.155, 1.228, 1.322 eV; peaks: 1.155, 1.225, 1.313 eV.
**Claims affected.** C-01 to C-07, E-01.
**What would close it.** Constant-power scans, dark traces, I against P at fixed wavelength.

## Topic 2: Peak fitting and assignment
**What the paper does.** Lorentzian fit to Delta R/R, Gaussian fits to PL and PR, the PR fit parametrized from the other two (III.A); assignments to DFT bands by energy (A.2).
**What standard practice requires.** Independent positions with uncertainties (P-18, unverified judgement).
**Assessment.** Gap. No uncertainties; the PL at 150 K is compared with room-temperature data; a narrow line at 3.10 eV (twice 1.55 eV) sits in the DB4 region of the PL and may be leaked second harmonic of the pump (hypothesis).
**Claims affected.** A-04, A-05, A-07, B-05.
**What would close it.** Unconstrained fits, derivative spectroscopy, a PL trace with the pump blocked before the sample.

## Topic 3: Separating bulk from contact photocurrent
**What the paper does.** One zero-bias graphite/CuScP2S6/graphite device with asymmetric junctions; spectrum, angle and power scans.
**What standard practice requires.** A variation that changes contact currents and bulk currents differently: illumination position or side, contacts, thickness (P-17).
**Assessment.** Gap. Sound: polarization purity measured (9000:1) and the zero-power intercept is zero.
**Claims affected.** D-06 to D-12.
**What would close it.** Flipped devices, symmetric contacts, several thicknesses, position maps.

## Topic 4: Symmetry and magnitude
**What the paper does.** Invokes Cc and two-fold symmetry without a tensor analysis.
**What standard practice requires.** Current components allowed by the point group (P-16) [C-003].
**Assessment.** Derivation: for point group m with the mirror normal to b, a tensor component vanishes if it has an odd number of b indices; so for light along the stacking axis, J_z = s_zaa E_a^2 + s_zbb E_b^2 are both allowed and independent, and may differ in sign. The observed angle dependence is therefore permitted, but is also the generic cos 2t form. No absolute magnitude estimate is possible: absorption coefficient and spot sizes are not given.
**Claims affected.** D-05, D-07, D-11.
**What would close it.** A computed shift-current tensor and absorption for the structure.

## Topic 5: Consistency between scans
**What the paper does.** Reports zero-bias PR from a lamp (Fig. 3a), a laser angle scan (3b) and a laser power scan (3d).
**Assessment.** Gap. At 3.06 eV Fig. 3a gives about 4 nA/W; the angle average of Fig. 3b is about 0.9 nA/W and its maximum 2.5. A power-dependent responsivity could explain it, but no powers or spot sizes are given. Fig. 3d states 165 W/cm2; with the 583 uW maximum of Fig. A6 that would need a spot near 21 um diameter; with its low-power slope (about 0.096 pA per W/cm2) and 2.5 nA/W the area would be 3.8e-5 cm2 (diameter 70 um). The paper gives no spot size.
**Claims affected.** D-10, D-12 (no verdict change).
**What would close it.** Power and spot size for each scan.

## Topic 6: Replication, uncertainty and availability
**What the paper does.** One lateral and one vertical device; no error bars except the slope 85.4 +/- 2.2 meV; data on request.
**Assessment.** Gap. Number of devices unstated; calibration of wavelength and power is documented well.
**Claims affected.** D-01, D-02, A-07.
**What would close it.** A second device and deposited raw current traces.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis described | departs | Topics 1, 2 |
| P-3 | uncertainties | departs | Topic 6; A-07 |
| P-4 | calibration | complies | B-08; B-09 has a unit slip |
| P-5 | dark and control measurements | departs | Topic 1; C-02 |
| P-6 | alternatives tested | departs | Topic 3 |
| P-7 | unprocessed current shown | departs | Topic 1 |
| P-8 | device number | departs | Topic 6 |
| P-9 | evidence for tier-3 claims | departs | C-05, D-12 |
| P-10 | conclusions match results | departs | E-01, D-12 |
| P-11 | values beyond limits | departs | C-06 |
| P-12 | consistency | departs | A-03, A-11, C-08 |
| P-13 | figures match text | departs | B-06 |
| P-14 | quadratic power law | departs | C-01 |
| P-15 | dark and source structure | departs | Topic 1 |
| P-16 | symmetry and linearity | not enough detail to tell | Topic 4 |
| P-17 | contact currents excluded | departs | Topic 3 |
| P-18 | independent peak positions | departs | Topic 2 |

## Effect on verdicts
No verdict changed.
