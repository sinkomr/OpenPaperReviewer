# Phase 5: Methods

## Topic 1: Grain size from XRD

**What the paper does.** Scherrer equation on the Cu(111) width, LaB6 instrumental correction (p. 3); no patterns shown.

**What standard practice requires.** Scherrer sizes have an upper limit of applicability [C-011], and one reflection cannot separate size from microstrain.

**Assessment.** Gap. One consistent procedure over all films is sound for ranking them. At 221 nm the size broadening is about 0.039 deg (K = 0.9, λ = 0.15406 nm, 2θ = 43.3 deg), probably below the instrumental width (assumed 0.05 to 0.1 deg), so that value is a small difference of two widths. Strain broadening from dissolved solute and twins (Fig. 1b) is not separated. No uncertainty is given on d, the x axis of every headline relation.

**Claims affected.** C-01, E-01, E-04, E-05.

**What would close it.** Williamson-Hall or whole-pattern fitting over several reflections; grain sizes from TEM or EBSD for Cu and a few alloys.

## Topic 2: Lattice parameter and solute location

**What the paper does.** Stress-free lattice parameters against ab-initio lines (Fig. 4a); procedure not given.

**What standard practice requires.** A stated stress correction and uncertainty, and all measured compositions shown.

**Assessment.** Gap. The ab-initio comparison with several arrangements and both averaging rules is a good design. The measurement is not described, and Fig. 4a omits the contents above 3 % that reverse the reading for Ta.

**Claims affected.** A-03, D-05, D-06, D-07.

**What would close it.** Full-range figure; description of the XRD procedure.

## Topic 3: Microscopy and chemistry

**What the paper does.** Bright-field cross-sections of one Cu-Zr and two Cu-Ta films; FFT of one particle; WDS with standards for mean composition.

**What standard practice requires.** Elemental mapping or atom probe to locate solute.

**Assessment.** The Ta particles at 5 % are clearly shown. No Cu-W film is imaged; no map shows Zr at boundaries; O and Ar contents are not reported.

**Claims affected.** B-01, B-04, B-05, C-03, E-09.

**What would close it.** STEM-EDS or atom probe on one film of each system.

## Topic 4: Hardness and resistivity

**What the paper does.** At least 20 indents at 10 mN; four-point probe at three or more places.

**What standard practice requires.** Uncertainties shown; indentation depth small against thickness.

**Assessment.** Sound. A Vickers depth at 10 mN and 3 GPa is about sqrt(0.01 N / (24.5 x 3×10^9 Pa)) = 0.37 µm, about 5 % of 7 µm. The deposited hardness errors (0.06 to 0.4 GPa) are not plotted; resistivity has none; the thickness entering ρ is given only as "around 7 μm".

**Claims affected.** E-01, E-03, E-04.

**What would close it.** Error bars and per-film thickness.

## Topic 5: Fits and replication

**What the paper does.** Quadratic and Hall-Petch fits; factors read from fits at d = 22 nm.

**What standard practice requires.** Each independent sample counted once; no extrapolation presented as measurement.

**Assessment.** Gap. One film per composition. The one pure-Cu film appears to be counted three times in the pooled fit (the quoted coefficients and r² are reproduced that way). The resistivity factor for W is extrapolated, and Fig. 5b's axis cuts off two points.

**Claims affected.** E-02, E-05, E-06.

**What would close it.** Refit with Cu once; quote measured values at measured sizes.

## Topic 6: Atomistic calculations

**What the paper does.** 32-atom DFT cells; 22×22 nm MD growth with three potentials (pp. 3-4).

**What standard practice requires.** Potentials fitted or tested for the binary simulated; time-scale limits stated.

**Assessment.** DFT design is sound and the MD time-scale limit is stated. The Cu-W potential is a general mixing-rule set [C-006, C-007]. Reviewer's check of the deposited coordinates (mid-height of each film, 3.2 Å cutoff, solute-solute neighbour fraction over solute fraction): Zr 0.72, 0.60, 0.52; Ta 3.4, 2.8, 2.2; W 1.8, 2.6, 2.2 at 5, 10, 20 %. This agrees with the paper: no Zr clustering, Ta and W clustering. MD compositions start at 5 % while Cu-Zr films stop at 2.3 %.

**Claims affected.** A-02, B-03, B-05.

**What would close it.** MD at the measured contents; Cu-W potential test against DFT.

## Topic 7: Data availability

**What the paper does.** Zenodo deposit [C-012].

**What standard practice requires.** Data behind main results, with an identifier.

**Assessment.** Sound for plotted values and MD structures, which made the checks above possible. XRD patterns are not included.

**Claims affected.** F-02.

**What would close it.** Deposit raw diffraction patterns.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies | Topic 7 |
| P-2 | Consistency across text and data | departs | A-04, E-08, E-05 |
| P-3 | Recomputable numbers | departs | E-02, E-06, Topic 5 |
| P-4 | All data visible | departs | D-05, E-06 |
| P-5 | Pure-Cu reference | complies | all series |
| P-6 | Alternatives tested | departs | B-04, C-03, D-06 |
| P-7 | Independent methods | departs | B-05, B-04 |
| P-8 | Conclusions matched | departs | B-05, E-05, E-06 |
| P-9 | Processing described | departs | A-03, Topic 2 |
| P-10 | Independent samples | departs | Topic 5 |
| P-11 | Uncertainties used | departs | E-04, Topic 4 |
| P-12 | Calibration | not enough detail to tell | Topics 1, 2 |
| P-13 | Scherrer range | departs | Topic 1 |
| P-14 | Solute mapping | departs | Topic 3 |
| P-15 | Potential fitted to binary | departs | A-02, Topic 6 |
| P-16 | Resistivity contributions | not enough detail to tell | E-07, Topic 4 |

## Effect on verdicts

No verdict changed.
