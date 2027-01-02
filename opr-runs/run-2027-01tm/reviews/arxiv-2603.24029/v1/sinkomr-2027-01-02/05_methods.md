# Phase 5: Methods deep-dive

## Topic 1: From V_S and V_A to torque ratios

**What the paper does.** Defines xi as a torque divided by tau_y^FL[SHE] (p. 4); gives Eqs. (2),(3), with sqrt(1+Meff/Hr) in V_A.

**What standard practice requires.** The factor enters every V_S/V_A conversion [C-003, C-001].

**Assessment.** Gap. The quoted V_S-derived ratios equal the bare amplitude ratios of Fig. 3: 1.375/21.27 = 0.065, -2.549/32.92 = -0.077, -1.944/21.27 = -0.091. With Hr of about 1.25 kOe at 11 GHz the factor is about 3.0. Meff and Hr are not reported.

**Claims affected.** D-01, D-02, D-05, D-07, E-04, E-08, E-10.

**What would close it.** Recompute with the factor and report Meff(phi), Hr(phi).

## Topic 2: Angular-dependence decomposition

**What the paper does.** Fits -sin2phi (a sin phi + b) in each device (Eqs. (6)-(9)) and splits a and b into SHE, MSHE, SSW by equating SHE and SSW between devices.

**What standard practice requires.** Independent check of the equalities, or an octupole reversal within one device [C-002].

**Assessment.** Gap. Three sources, two functions per device. The four V_S/V_A-derived field-like numbers over-determine the three field-like unknowns, and with Eqs. (6),(8) as written they disagree by 3.4 sigma (D-07); a cos 3phi residual term would remove the disagreement (Topic 3). The calculated spin Hall elements relevant to the two devices differ by 6.4 [C-004]. Sound: data density (63-71 angles over a full turn), and V_A fits with residual below 1 uV on signals of 20-30 uV.

**Claims affected.** B-04, D-07, D-08, D-09, E-01 to E-06, E-09.

**What would close it.** Octupole reversal within a device; equal-orientation control devices.

## Topic 3: Non-torque voltages and residuals

**What the paper does.** Assigns all of V_S and V_A to torques.

**What standard practice requires.** Estimate of spin-pumping and heating-Nernst voltages, which share the angular dependence [C-016].

**Assessment.** Gap. An octupole-following Nernst voltage (in-plane only) has the sin^2 phi cos phi form of the SHE+MSHE term. Fig. 2c shows octupole-dependent steps of several uV. In Fig. 3a, adding a cos phi term to the refit gives -0.90 +/- 0.18 uV, lowers the rms from 0.73 to 0.62 uV, and moves the sin(phi) coefficient from 0.66 +/- 0.18 to -0.24 +/- 0.23 uV; a cos 3phi term fits equally well and gives 1.55. No such term appears in Fig. 3c (0.01 +/- 0.11). The origin is not identified here.

Order of magnitude (assumes mu0 Ms = 1.0 T for Py, t = 20 nm, d = 270 nm, uniform current): theta = xi (e mu0 Ms t d / hbar) = 8.2 xi, so xi = 0.19 would mean theta of about 1.6 (0.53 without the factor of Topic 1), far above the calculated intrinsic spin Hall angle of up to 3% [C-004]. This is a reason to test the reference and the V_S origin, not a finding.

**Claims affected.** E-06, E-05, D-07.

**What would close it.** Transverse ST-FMR [C-016]; power and frequency dependence.

## Topic 4: Alternatives for the constant term and interface characterisation

**What the paper does.** STEM and EDX on an in-plane device; excludes a composition gradient.

**What standard practice requires.** A perpendicular Oersted field gives the same symmetric, field-even signature [C-003]; spacer or interface variation tests interfacial origin [C-001].

**Assessment.** Gap. The EDX and STEM are useful and show a flat profile; they do not bear on current non-uniformity or on the out-of-plane device.

**Claims affected.** E-02, F-03, F-05, D-09.

**What would close it.** Cu spacer, width series, symmetric-contact control.

## Topic 5: Octupole state in each geometry

**What the paper does.** Sweeps at phi = 45 deg (Fig. 2).

**What standard practice requires.** Demonstrated octupole state over the angles and fields used [C-002].

**Assessment.** The missing step in Fig. 2d does not show pinning by itself, but the z terms of Fig. 3c,d are constant over a full turn, so no reversing torque is seen (C-02). The in-plane steps below the resonance field are a good sign that the octupole is set before resonance.

**Claims affected.** C-02, E-01.

**What would close it.** Hysteresis of the out-of-plane lamella with field along a.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** Error bars are fit standard deviations (Fig. 4). No data or code statement; one device per orientation shown.

**What standard practice requires.** Propagation of model and geometry uncertainties; device replication.

**Assessment.** Gap. Thickness is given only generically (about 250 nm), not per device; ratios to the Oersted torque scale inversely with it. The fit report embedded in the PDF shows a constant offset (0.41 uV) that Eqs. (8),(9) do not include. Fitted points and curves are consistent with each other.

**Claims affected.** D-03, D-06, D-08.

**What would close it.** Data deposit, thicknesses, second device pair.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and origin | departs | Topic 6; D-03 |
| P-3 | model assumptions in uncertainties | departs | D-08, E-04 |
| P-4 | calibrations described | departs | Topic 1 |
| P-5 | control without effect | departs | C-02, F-03 |
| P-6 | alternatives tested by measurement | departs | E-02, F-05 |
| P-7 | fitting steps described | departs | Topic 6 (offset) |
| P-8 | raw data shown | complies | Fig. 2, at one angle |
| P-9 | fit-model robustness | departs | Topic 3; D-07 |
| P-10 | conclusions match results | departs | E-03, G-01 |
| P-11 | independent second measurement | departs | E-01 |
| P-12 | values beyond limits | not enough detail to tell | Topic 3; E-10 |
| P-13 | samples and values consistent | departs | D-03 |
| P-14 | numbers recomputable | departs | D-01, D-07 |
| P-15 | figures match text | complies | Figs. 2, 3, 5; panels show distinct data |
| P-16 | number of devices | departs | Topic 6 |
| P-17 | scatter and residuals | departs | Topic 3 |
| P-18 | sqrt(1+Meff/Hr) conversion | departs | Topic 1 |
| P-19 | perpendicular Oersted excluded | departs | E-02 |
| P-20 | spin pumping and heating | departs | Topic 3 |
| P-21 | octupole reversal test | departs | E-01 |
| P-22 | equal SHE/SSW justified | departs | D-09 |

## Effect on verdicts

No verdict changed.
