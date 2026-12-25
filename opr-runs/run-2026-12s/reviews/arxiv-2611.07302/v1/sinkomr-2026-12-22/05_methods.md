# Phase 5: Methods deep-dive

## Topic 1: Directional transport geometry

**What the paper does.** Four-probe resistance with S, V+, V-, D on four of eight radial contacts, rotated in 45° or 90° steps (Figs. 2a, 2d).

**What standard practice requires.** A conversion of resistances to resistivities that accounts for geometry, such as Montgomery analysis [C-002], or bars cut along the axes.

**Assessment.** Gap. In a Montgomery-type geometry the resistance ratio grows roughly exponentially with the square root of the resistivity ratio. Two estimates made for this review:

- Square with corner contacts, series of [C-002]: R1/R2 = S(1/r)/S(r), with S(r) = sum over odd n of 1/(n sinh(pi n r)) and r = sqrt(rho_b/rho_a). Ratios 9.4, 39, 299, 1410 for rho_b/rho_a = 2, 3, 5, 7. R1/R2 = 200 corresponds to about 4.5.
- Disk with contacts at 45° steps in the Fig. 2d arrangement, finite differences on a 201 x 201 grid, a axis along the source-drain line of the 0° configuration: R(90°)/R(0°) of 6.9, 23, 122, 420 for rho_b/rho_a = 2, 3, 5, 7. R1/R2 = 200 corresponds to about 6.

The real flake shape and contact positions are unknown, so these show scale only. The sign of the effect (a strongly anisotropic conductor) is not in doubt.

**Claims affected.** B-02, B-03, B-06, B-07, C-04, F-05, F-07.

**What would close it.** Contact map, crystal axes, and a fitted resistivity tensor against temperature.

## Topic 2: Reciprocity and contact integrity

**What the paper does.** Eight configurations on Device 2 (Fig. 2d-e).

**What standard practice requires.** Current-voltage exchange gives the same resistance at zero field [C-001].

**Assessment.** Gap. 0°/180° and 135°/315° disagree by about 5 and 130 at 2 K. No contact I-V, excitation current or reciprocity check is reported.

**Claims affected.** B-05, B-06.

**What would close it.** Ohmic check of each contact, stated currents, repeated reciprocal pairs.

## Topic 3: Superconductivity signatures

**What the paper does.** R(T), I-V exponents, dV/dI against field, gate maps.

**What standard practice requires.** BKT by alpha = 3 [C-007] with a stated fit range, ideally with R(T) scaling.

**Assessment.** Sound for the existence of a superconducting-like transition and its gate dependence; multiple signatures agree. Gap: no fit ranges, uncertainties or R(T) analysis, and only a-type I-V in the main text.

**Claims affected.** C-02, C-04, D-02.

**What would close it.** Fit windows, uncertainties, b-type I-V.

## Topic 4: CDW identification

**What the paper does.** Polarized temperature-dependent Raman, variable-temperature STM with an internal graphene reference.

**What standard practice requires.** Temperature dependence in two probes and a matching period (unverified judgement).

**Assessment.** Sound: two independent probes, the period checks against the atomic lattice (1.89 ± 0.15 nm and 0.353 nm from Figs. 1j, 1i), and the graphene peak gives a reference. Gaps: T_CDW without uncertainty; bilayer STM control not supplied.

**Claims affected.** A-01, A-05, A-07.

**What would close it.** Figs. S2 and S5.

## Topic 5: Tunneling

**What the paper does.** hBN-barrier junction, dI/dV against temperature and back gate (Fig. 3g-i).

**What standard practice requires.** Check that the junction dominates the circuit; normalize to the normal state (unverified judgement).

**Assessment.** The gap is clear. The broad excess of the 1.6 K curve over the 9 K curve is unexplained and may indicate a temperature-dependent series resistance. Tunneling gives no in-plane direction.

**Claims affected.** C-04, E-01, E-02, E-03.

**What would close it.** Series-resistance measurement, spectra to above T_CDW.

## Topic 6: Availability and description

**What the paper does.** No Methods, supplement or data statement in v1.

**What standard practice requires.** A description sufficient to repeat, and data access.

**Assessment.** Gap. Excitation currents, fabrication, calibration and model parameters are unstated, and device numbers for each statement are not given.

**Claims affected.** A-02, A-07, B-10, B-11, B-12, D-04, F-04, F-08, F-09.

**What would close it.** Release Methods, supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Methods repeatable | departs | Topic 6 |
| P-3 | Uncertainties and calibration | departs | A-05, B-06, E-02; Topic 3 |
| P-4 | Null controls | not enough detail to tell | A-07, B-10 |
| P-5 | Alternatives tested | departs | B-04, C-04, D-06 |
| P-6 | Processing and raw data | complies | Topic 4; raw images and filtered images both shown |
| P-7 | Evidence matches tier 3 claims | departs | C-04, F-07, D-06 |
| P-8 | Abstract matches results | departs | C-04, F-07 |
| P-9 | Internal consistency | departs | B-05, B-06, B-03 |
| P-10 | Devices and selection | not enough detail to tell | B-12, D-03 |
| P-11 | Reciprocity | departs | Topic 2 |
| P-12 | Geometry conversion | departs | Topic 1 |
| P-13 | BKT tests | departs | Topic 3 |
| P-14 | Tunneling sum rule and series resistance | departs | Topic 5 |
| P-15 | CDW with two probes and period | complies | Topic 4 |

## Effect on verdicts

No verdict changed. The methods findings were already applied in Phase 3.
