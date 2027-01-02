# Phase 5: Methods deep-dive

## Topic 1: Resistivity measurement

**What the paper does.** One curve per compound (Fig. 2); no methods, sample or provenance statement.

**What standard practice requires.** Samples, contacts, current direction and, if reproduced, a citation. The BaFe2Se3 curve resembles the leg-direction curve of [C-003].

**Assessment.** Gap.

**Claims affected.** A-07.

**What would close it.** A measurement paragraph or a source in the caption.

## Topic 2: Choice of functional and U

**What the paper does.** U = 0 and U = 3 eV (J = 0), with U = 3 as default.

**What standard practice requires.** U fixed by a discriminating property or shown not to matter; earlier work used GGA for both compounds [C-001] [C-002].

**Assessment.** Sound: both values are reported openly in Table I. Gap: the default reverses the BaFe2S3 ground state and gives gaps far above experiment.

**Claims affected.** B-08, B-09, B-10, E-01, E-02.

**What would close it.** A U scan with moments, bond lengths and gaps against experiment.

## Topic 3: Relaxation and symmetry determination

**What the paper does.** Relaxations from stated starts; spglib at 0.03; spins written as Fe and Co. Table IV shows the result depends on the start.

**What standard practice requires.** Coordinates, force criteria, tolerance test, and a statement of magnetic or parent symmetry.

**Assessment.** Sound: two starts compared for block states, a useful test. Gap: no coordinates or convergence criteria; spglib is cited to the wrong journal [C-011].

**Claims affected.** B-01, B-11, B-12, F-06.

**What would close it.** Structure files and a tolerance scan.

## Topic 4: Orbital characterization

**What the paper does.** Partial charge density in a 0.5 eV window below the valence-band maximum, no isosurface level.

**What standard practice requires.** Site-resolved occupation matrices or projected DOS to name an orbital.

**Assessment.** Gap.

**Claims affected.** C-07, C-08, C-10.

**What would close it.** Occupation eigenvalues and eigenvectors per Fe.

## Topic 5: Transport calculation

**What the paper does.** Constant-relaxation-time sigma/tau [C-019] with the chemical potential inside band edges, BaFe2Se3 only.

**What standard practice requires.** Use for anisotropy at stated doping; insulating resistivity needs carrier activation and both compounds.

**Assessment.** Sound for band anisotropy. Gap for explaining insulating resistivity.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** BaFe2S3 calculations and sigma(T) at intrinsic chemical potential with realistic gaps.

## Topic 6: Availability and internal consistency

**What the paper does.** No data or code statement. Text, figure labels and tables disagree on some space groups (F-06); Eq. (A2) is wrong (F-02); the supercell notation is off (B-12).

**What standard practice requires.** Structures and inputs deposited; consistent labels.

**Assessment.** Gap.

**Claims affected.** B-12, F-02, F-06, F-07.

**What would close it.** Deposit and proofreading.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Settings sufficient to repeat | departs | Topic 3 |
| P-3 | Uncertainty or convergence estimates | departs | Topic 3 |
| P-4 | Measurement procedure described | departs | Topic 1 |
| P-5 | Comparison without the effect | not enough detail to tell | C-11, E-03 |
| P-6 | Ordinary alternatives tested | departs | D-06 |
| P-7 | Processing steps described | departs | Topic 4 |
| P-8 | Conclusions match results | departs | D-06, E-01 |
| P-9 | Independent lines of evidence | departs | D-06 |
| P-10 | Values against measurements | departs | E-02 |
| P-11 | Same values everywhere | departs | F-06, F-07 |
| P-12 | Numbers recompute | complies | D-02, D-04 (F-02 is the exception) |
| P-13 | Figures show the text | departs | C-07, C-08, D-01 |
| P-14 | Separate panels, separate data | complies | Fig. 8 panels differ |
| P-15 | Number of samples | departs | Topic 1 |
| P-16 | Sensitivity to U and its choice | departs | Topic 2 |
| P-17 | Gaps and moments against experiment | departs | E-02, B-09 |
| P-18 | Spin-symmetry argument | departs | C-04 |
| P-19 | Robustness of relaxed symmetry | departs | B-11 |
| P-20 | Scope of Boltzmann transport | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
