# Methods deep-dive

## Topic 1: Second-harmonic analysis

**What the paper does.** In-plane angle scans fitted to Eq. 1; the damping-like coefficient a(B) fitted to Eq. 2 with B_DL, C1, C2 free and B_K fixed (pp. 10-11, Fig. 3).

**What standard practice requires.** Stated lock-in conventions and prefactors [C-001], [C-002]; field dependence to separate Nernst signals [C-002].

**Assessment.** Sound: field-dependent separation of thermal terms, the step [C-002] shows is essential for a Bi-based conductor. Gap: printed prefactors differ by 2 from [C-001], [C-002]; B_K values, fit ranges and correlations between B_DL, C1 and C2 are not given.

**Claims affected.** B-01, B-02, C-01.

**What would close it.** Conventions, one raw data set with its fit, and B_DL with C1 fixed or B_K varied.

## Topic 2: Extraction of torque per current

**What the paper does.** Linear fits of B_DL against J with free intercepts (Fig. 4a-c).

**What standard practice requires.** The effective field is a linear response to current [C-001]; a fit should pass through the origin or the offset should be explained.

**Assessment.** Gap: offsets are as large as a third to a half of the signal at mid-range current, and the cited explanation is for domain-wall depinning. Slopes agree with Fig. 4d.

**Claims affected.** B-03, B-04, C-01, C-02.

**What would close it.** Lower-current points, temperature monitoring, and both fits reported.

## Topic 3: Current shunting and geometry

**What the paper does.** Parallel-resistor model (Fig. 2b-d); J quoted per device cross-section.

**What standard practice requires.** Layer resistivities and the cross-section stated.

**Assessment.** Sound: fractions close to 100 % and a two-resistor check from Fig. 2a reproduces the Bi2Se3 share (28 % and 19 % at 290 K). Gap: Hall-bar width and thickness are not stated; Fig. 4 implies nearly the same current-to-J factor for the two Bi2Se3 stacks although one is 8 nm thicker; the model table is in the missing supplement; one text value contradicts the figure.

**Claims affected.** A-04, B-05, C-06, E-05.

**What would close it.** Table of widths, thicknesses and layer resistivities.

## Topic 4: Controls

**What the paper does.** SiO2/MML, SiO2/Ta(2)/MML, SiO2/Ta(5)/MML/Pt(4) against two Bi2Se3 stacks.

**What standard practice requires.** A twin that differs only in the claimed source.

**Assessment.** Sound: a buffer-matched Bi2Se3-free control exists for the 2 nm stack, and bare MML is measured. Gap: substrate and growth surface change with Bi2Se3; no Ta(10)/MML control; control signs are not shown; controls are not measured below 25 K.

**Claims affected.** C-02, D-01, D-02, E-01, E-03.

**What would close it.** Ta(10)/MML, signed control data, a non-topological underlayer of matched resistance.

## Topic 5: Uncertainty and replication

**What the paper does.** Error bars on Fig. 4; no definition; one device per stack as far as stated.

**What standard practice requires.** Stated uncertainty components and replicates.

**Assessment.** Gap: errors range from 0.4 to 5 mT per 1e12 A/m^2 and the low-temperature claim lies inside them.

**Claims affected.** C-01, C-02, C-04.

**What would close it.** Error definition, repeat devices.

## Topic 6: Availability

**What the paper does.** Data DOI "TBC"; code on request; supplement referred to but not attached.

**What standard practice requires.** A dataset identifier and the supplement.

**Assessment.** Gap.

**Claims affected.** F-03, B-02.

**What would close it.** Deposit the data and attach the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identifiers | departs | claim F-03; Topic 6 |
| P-2 | Analysis reproducible | departs | B-02; Topic 1 |
| P-3 | Uncertainties on headline values | not enough detail to tell | Topic 5 |
| P-4 | Errors carried into ratios | departs | C-02 |
| P-5 | Calibrations and conventions | departs | B-01; Topics 1, 3 |
| P-6 | Control without effect | complies | Topic 4; D-01 |
| P-7 | Alternatives measured | departs | E-01, E-03 |
| P-8 | Robust to fit choices | not enough detail to tell | B-03; Topic 2 |
| P-9 | Evidence for tier-3 claims | departs | E-01 |
| P-10 | Conclusions match results | departs | C-04, E-06 |
| P-11 | Values beyond benchmarks | complies | E-06: values are ordinary |
| P-12 | Internal consistency | departs | A-04, C-08; Fig. 3a current 8 or 9 mA |
| P-13 | Devices and replicates stated | departs | Topic 5 |
| P-14 | Scatter against uncertainties | departs | B-03, C-04 |
| P-15 | Harmonic prefactors | departs | B-01 |
| P-16 | Nernst separation by field | complies | Topic 1 (robustness not shown) |
| P-17 | Proportionality to J | departs | B-03, B-04 |
| P-18 | Buffer torque accounted for | departs | E-02, D-02 |

## Effect on verdicts

No verdict changed.
