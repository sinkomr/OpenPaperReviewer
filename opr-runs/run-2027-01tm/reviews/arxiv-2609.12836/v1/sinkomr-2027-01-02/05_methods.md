# Phase 5: Methods deep-dive

## Topic 1: STM sampling and classification

**What the paper does.** Finds faint ribbons optically, navigates the tip to them, and classes the topography as disordered, quasi-ordered or crystalline (Sec. 2, Methods).

**What standard practice requires.** Counts of samples, flakes and regions, with the class of each (unverified judgement).

**Assessment.** Gap. "Tens of samples", "overwhelming majority", "rare" and "roughly 10%" have no numbers. Sound: atomic resolution on a monolayer (Fig. 2b) shows the instrument can resolve order when present.

**Claims affected.** B-01, B-04.

**What would close it.** A classification table.

## Topic 2: Thickness from STM height

**What the paper does.** Histograms of height (SI S3, Fig. S6) at 0.5 V, with a density-of-states and geometric correction.

**What standard practice requires.** Step heights across one terrace edge with uncertainty; tunnelling current depends on local density of states [C-027].

**Assessment.** Sound for the crystalline flake (two clean peaks). Gap for the disordered layer: one peak and a shoulder on terraced gold; the geometric correction compares a minimum vertical gap with a radial contact distance. No z calibration is described.

**Claims affected.** B-06, B-07, B-08.

**What would close it.** Line profiles on single terraces, a z calibration against Au(111) steps, several flakes.

## Topic 3: Controls

**What the paper does.** Same-protocol TMDs on gold (Fig. S8); thicker ZrTe5 flakes (text only).

**What standard practice requires.** A case where the effect should be absent and is shown absent.

**Assessment.** Partly sound: Fig. S8 is a real control of the handling. Gap: no ZrTe5 monolayer on a non-gold support by the same process, no thick-flake images, no spectroscopy of the disordered layer.

**Claims affected.** A-04, A-05, B-02, E-02.

**What would close it.** ZrTe5 monolayer on hBN or graphite from the same glove box; XPS of Zr 3d and Te 3d.

## Topic 4: Reference structures and bond analysis

**What the paper does.** Relaxes a gold-free and a gold-supported 396-atom cell and compares distances (Fig. 3; SI S1).

**What standard practice requires.** One stated, converged reference for figures and numbers (unverified judgement).

**Assessment.** Gap. The reviewer read the deposited structures [C-002] with a short script: positions parsed from POSCAR/CONTCAR files, minimum-image distances over the 3×3×3 neighbouring cells, site class from the number of Zr neighbours within 3.5 Å in the starting structure (one: zigzag; two: dimer if its partner is within 2.9 Å, else apical), periodicity tested by shifting by a = (A2 − A1)/7 and taking the distance to the nearest same-species atom. Results: Zr–Te in the starting structure 2.957 (56), 2.979 (28), 3.002 (28) Å; relaxed freestanding 2.975 ± 0.024 Å; on gold 2.982 ± 0.048 Å. Short (< 3.0 Å) Te–Te contacts 42, 32, 23. RMS departure from periodicity 0.00, 0.11, 0.46 Å. Mean displacement of the freestanding Zr and Te from the starting positions, after removing the mean shift, 0.14 Å; on gold 0.52 Å. The gold-supported layer is clearly far more distorted than either (a sound result). But the gold-free relaxation is itself not periodic, and Fig. 3b top does not correspond to it.

![Pair distances in the three structures](figures/bond_distances.png)

*Reviewer's histograms computed from the structure files of doi:10.5281/zenodo.22709167 (CC BY 4.0); not a figure of the paper.*

**Claims affected.** C-01, C-02, C-03, C-06.

**What would close it.** A symmetry-checked or annealed freestanding reference in the same cell, with its energy relative to the periodic structure, used for both Fig. 3b and the statistics.

## Topic 5: Adsorption model and energetics

**What the paper does.** optB86b-vdW, one registry, forces below 3 meV/Å, static energies.

**What standard practice requires.** Several registries; comparison with published adhesion [C-001].

**Assessment.** Sound: energies are arithmetically consistent and agree with an independent table [C-001]. Gap: one starting registry; no dipole-correction or convergence statement; SOC omitted in relaxation (shown to barely affect Bader charges of the freestanding cell, Table S1).

**Claims affected.** C-10, D-05, E-01.

**What would close it.** Several registries and a convergence table.

## Topic 6: Electronic structure and topology

**What the paper does.** Bader charges and charge-density difference; no bands.

**What standard practice requires.** A band structure or spectroscopy behind a statement about a topological phase [C-004].

**Assessment.** Gap. The Table S1 charges of the neutral cell sum to −0.046 e per cell rather than zero.

**Claims affected.** D-02, E-03.

**What would close it.** Band structure with SOC, and STS.

## Topic 7: Availability

**What the paper does.** Zenodo DOI 19680005; SI as ancillary file.

**What standard practice requires.** An identifier that leads to the data behind the results.

**Assessment.** Mostly sound: raw STM files and structures are public, which made Topic 4 possible. The DOI printed in the paper is the older version without structure files; 10.5281/zenodo.22709167 has them.

**Claims affected.** None.

**What would close it.** Cite the latest version, and add the analysis scripts for SI S1.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs (DOI points to older version) | Topic 7 |
| P-2 | analysis reproducible | complies | Topics 4, 7 |
| P-3 | headline uncertainties | departs | B-01, B-07 |
| P-4 | calibrations | not enough detail to tell | Topic 2 |
| P-5 | non-gold control | departs | Topic 3 |
| P-6 | selection and alternatives | departs | A-04, E-02 |
| P-7 | image processing described | not enough detail to tell | Topic 2 |
| P-8 | evidence matches claims | departs | E-01, E-03 |
| P-9 | abstract matches results | departs | C-01, E-03 |
| P-10 | consistent values | departs | C-03 |
| P-11 | numbers recompute | complies, except Table S1 sum | C-04 to C-07, D-02 |
| P-12 | figures match text | departs | C-03 |
| P-13 | sample size | departs | B-01 |
| P-14 | independent layer number | departs for disordered regions | Topic 2 |
| P-15 | apparent-height physics | complies in part | B-08 |
| P-16 | FFT above noise | not enough detail to tell | B-04 |
| P-17 | tip-induced changes | not enough detail to tell | B-01 |
| P-18 | one stable reference | departs | Topic 4 |
| P-19 | several registries | departs | C-10 |
| P-20 | published adhesion comparison | departs | E-01 |
| P-21 | electronic-structure support | departs | E-03 |

## Effect on verdicts

No verdict changed.
