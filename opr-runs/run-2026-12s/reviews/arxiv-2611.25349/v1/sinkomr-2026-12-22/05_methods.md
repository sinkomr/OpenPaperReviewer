# Methods deep-dive

## Topic 1: Synthesis, phase purity and mass balance

**What the paper does.** Sol-gel synthesis; XRD for all compositions; neutron refinement for Tb and Dy (Secs. 2.1, 3.1).

**What standard practice requires.** Phase fractions with uncertainties and a Ln mass balance.

**Assessment.** Sound for identifying which compositions are multiphase. Gap: the impurity Ln fraction (B-05) does not follow from the stated weight fractions with mass conserved; no occupancies or R factors. The conclusion's list of compositions differs from the methods list only in that Ho to Yb are set apart as multiphase.

**Claims affected.** A-01, A-03, B-05, B-06.

**What would close it.** Tabulated refinements with Ln occupancy.

## Topic 2: Structural refinement and comparisons

**What the paper does.** Table 1 compares Tb and Dy neutron structures with a literature La3Ni2O7.

**What standard practice requires.** Same method and temperature for the parent; coordinates published.

**Assessment.** Gap: the reference in-plane bonds are inconsistent with the reference lattice and apical angle (A-08); no coordinates are tabulated; the c uncertainty 20.48640(7) looks misplaced by a digit.

**Claims affected.** A-07, A-08, A-09, A-10, E-05.

**What would close it.** An in-house parent refinement and full coordinates.

## Topic 3: DC magnetometry

**What the paper does.** χ(T) at 1000 Oe, m(H) to 7 T, Curie-Weiss fits with χ0 fixed, molecular-field estimates.

**What standard practice requires.** ZFC and FC, fit residuals, and ac or heat-capacity tests before assigning long-range order [C-008, unverified].

**Assessment.** Moments agree with free-ion values and the before/after comparison is clear. Gaps: no FC for Tb or Dy, no derivative or extraction rule for TN, a low-temperature Curie-Weiss mismatch for Gd, and a model (Eqs. 1-3) that its own m(H) contradicts.

**Claims affected.** B-01, C-01 to C-09.

**What would close it.** ac susceptibility, FC/ZFC, specific heat, high-field magnetization.

## Topic 4: Neutron powder diffraction

**What the paper does.** Echidna 30 K refinements, Wombat temperature scans, 8 T field patterns (Figs. 5, 6, S4).

**What standard practice requires.** Propagation vector, correlation length, ordered moment and a temperature scan through the transition [C-009, unverified].

**Assessment.** The extra intensity is visible in both samples and its field suppression, checked at the same d-spacings on a second instrument, is a good test. Gaps: no k vector, moment or correlation length; onset not located; field-enhanced nuclear intensity appears above TN as well; neutron batches not shown to match the VSM ones.

**Claims affected.** D-02 to D-08.

**What would close it.** Long counting on fine temperature steps and a k-search.

## Topic 5: Transport and density-wave extraction

**What the paper does.** Normalized R(T) and dR/dT with marked midpoints (Fig. 7).

**What standard practice requires.** A stated background and uncertainty; absolute resistivity for cross-sample comparisons.

**Assessment.** The annealing-induced change to metallic-like behaviour is large and unambiguous. TDW midpoints sit on strongly different backgrounds with no uncertainty; only normalized values are given.

**Claims affected.** E-02, E-04, E-05.

**What would close it.** Extraction rule, errors, geometry factors.

## Topic 6: Annealing and oxygen content

**What the paper does.** High-pressure O2 treatment (Sec. 2.1); oxygen content estimated from literature.

**What standard practice requires.** Oxygen content measured before and after [C-004].

**Assessment.** Gap: not measured; the methods do not say which treatment is the annealing; oxygen and structure effects cannot be separated, as the paper says.

**Claims affected.** A-11, F-03, F-05.

**What would close it.** Thermogravimetry and a quench-cooled control.

## Topic 7: Data availability

**What the paper does.** Gives an OSF address on the title page.

**What standard practice requires.** Data behind main results with identifier.

**Assessment.** A repository is named; its contents could not be opened from this session.

**Claims affected.** None.

**What would close it.** A listing of the deposited files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | not enough detail to tell | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3, 5 |
| P-3 | Uncertainties carried | departs | C-01, E-02 |
| P-4 | Numbers recompute | departs | B-05 |
| P-5 | Processing stated, robust | departs | E-02, E-04 |
| P-6 | Transition fixed by data | departs | D-04 |
| P-7 | Controls per effect | complies | D-05, D-07 |
| P-8 | Magnetic diffraction quantities | departs | D-03, D-06 |
| P-9 | Phases and batches identified | departs | D-07, D-08 |
| P-10 | Like-for-like comparisons | departs | A-07, A-08 |
| P-11 | Mechanism tied to coordinates | departs | A-10 |
| P-12 | Oxygen content measured | departs | A-11 |
| P-13 | FC/ZFC, fits, residuals | departs | C-03, B-01 |
| P-14 | Glass and contamination tested | departs | B-04, C-03 |
| P-15 | Ln mass balance | departs | B-05 |
| P-16 | Model tested against data | departs | C-08 |

## Effect on verdicts

No verdict changed.
