# Methods deep-dive

## Topic 1: Samples and structure

**What the paper does.** Powder XRD on both, NPD on Yb, crystal XRD, Rietveld refinement (Fig. 1, Tables I-II).

**What standard practice requires.** Refinement statistics, self-consistent derived geometry.

**Assessment.** Sound for phase and space group. Gap: Table I distances and angles are inconsistent with each other.

**Claims affected.** A-05.

**What would close it.** Regenerate the derived geometry from the final refinement.

## Topic 2: Magnetization analysis

**What the paper does.** Brillouin plus Van Vleck fits, Curie-Weiss and two-level fits of powder data.

**What standard practice requires.** Background subtraction before small Weiss temperatures are read; a theta consistent with the low-temperature data.

**Assessment.** Gap: no Van Vleck subtraction in the Yb low-temperature fit; the Gd theta contradicts Fig. 2(d).

**Claims affected.** B-01, B-02, B-03, B-07, B-08.

**What would close it.** Refits with stated windows, corrections and residuals.

## Topic 3: Specific heat, lattice subtraction and entropy

**What the paper does.** Debye-plus-three-Einstein fit above 10 K, Schottky fits, S from integrating C/T upward with S(0) = 0.

**What standard practice requires.** Entropy referenced to R ln(2J+1) at high temperature when C is not measured to T = 0, or an explicit extrapolation; stated fit weights.

**Assessment.** Lattice subtraction is adequate for T of a few kelvin and below. Gap: setting S to zero at the lowest datum is the dominant error; Schottky prefactors unstated; curves above the data range are fits.

**Claims affected.** C-02, C-05, C-06, C-07, C-09, C-10, C-11, C-12, E-03.

**What would close it.** Reference S at high temperature, state prefactors, mark fitted segments.

## Topic 4: Demagnetization setup and thermometry

**What the paper does.** 3 g pellets with Ag, GGG around the sample, RuO2 sensor on the pellet, 50 Oe/s.

**What standard practice requires.** Calibration range and uncertainty of the sensor, with extrapolation flagged [C-003]; matched hold-time protocols [C-004].

**Assessment.** The multi-field runs on both compounds are a sound internal comparison. Gap: calibration not described; single runs; no control for GGG; records stop before a common end temperature.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** Calibration data, repeat runs, an empty or GGG-only run, warm-up to a common temperature.

## Topic 5: Consistency between techniques

**What the paper does.** Combines M, C and ADR.

**What standard practice requires.** Entropy changes from C and from the Maxwell relation on M should agree.

**Assessment.** Gap: they differ by about 4 times (Yb) and 1.5 times (Gd). The CEF saturation moment agrees with M(H), a point in the paper's favor.

**Claims affected.** C-09, E-03.

**What would close it.** A Maxwell-relation cross-check.

## Topic 6: Data availability

**What the paper does.** States data are in a Zenodo deposit [48] with no DOI.

**What standard practice requires.** A resolvable identifier.

**Assessment.** Gap: no identifier; the deposit was not opened (host blocked in this session), so its contents are unknown.

**Claims affected.** none.

**What would close it.** A DOI for the deposit, with raw C(T) and T(t) files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposit identifier | departs | Topic 6 |
| P-2 | Fit analysis repeatable | departs | C-02, C-06 |
| P-3 | Headline uncertainties | departs | D-01 |
| P-4 | Derived uncertainties | departs | B-03, C-09 |
| P-5 | Instrument calibration | departs | Topic 4 |
| P-6 | ADR control run | departs | Topic 4 |
| P-7 | Alternatives tested | departs | B-08, E-03 |
| P-8 | Processing steps described | not enough detail to tell | Topic 3 |
| P-9 | Raw headline data | not enough detail to tell | Topic 6 |
| P-10 | Integration constant choice | departs | C-09 |
| P-11 | Claim strength | departs | C-01, E-07 |
| P-12 | Values beyond limits | departs | C-11 |
| P-13 | Same values everywhere | complies | theta repeated; C-01 wording differs for base temperature |
| P-14 | Numbers recomputable | departs | A-05, C-09, E-01 |
| P-15 | Figures match text | departs | B-01 |
| P-16 | Replication | departs | D-01 |
| P-17 | Thermometer range | not enough detail to tell | D-01 |
| P-18 | Common hold threshold | departs | D-04 |
| P-19 | Entropy reference | departs | C-09 |
| P-20 | CEF versus M | complies | B-05 |

## Effect on verdicts

No verdict changed.
