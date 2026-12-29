# Methods deep-dive

## Topic 1: what the measured reflection can see

**What the paper does.** Measures a single reflection, (112) of the P63cm cell (p.16), and reads the phase winding as the six-state trimerisation cycle (p.5).

**What standard practice requires.** A reflection whose structure factor differs between the domain states to be told apart. The cited BCDI study saw domain contrast in (212) and none in (111) or (110) [C-002].

**Assessment.** Gap. For h − k = 3n the three antiphase translations give identical structure factors, independent of atomic positions: a translation t = (1/3, 2/3, 0) multiplies F by exp[2πi(h + 2k)/3], which is 1 for (112). Calculation for this review (positions of [C-001]; scattering strengths taken as atomic numbers 66, 49, 8; no anomalous or thermal terms; polarisation reversal as inversion about the mean Dy height z = 0.575):

| Domain states | (112) phase (rad) | (212) phase (rad) | (111) phase (rad) |
|---|---|---|---|
| +P, three translations | 0.937, 0.937, 0.937 | 2.684, −1.505, 0.589 | 0.484 (all three) |
| −P, three translations | 0.946, 0.946, 0.946 | −0.801, 1.294, −2.895 | 0.457 (all three) |

The 0.009 rad step between polarities depends on the assumed inversion centre; that only two values occur, alternating around a vortex and so giving no net winding, does not. The strain near walls and cores is not included; a 2π winding needs 2.80 Å of displacement along Q, far above the Dy buckling of a few tenths of an ångström.

**Claims affected.** B-02, B-03, B-04, B-08, C-01, C-02, D-01.

**What would close it.** BCDI of the same particle at a superlattice reflection, preferably two or more.

## Topic 2: phase retrieval and reproducibility

**What the paper does.** Ten random starts are averaged and the average is refined once (p.17); PRTF, visual Fourier comparison and a global residual are reported.

**What standard practice requires.** Stagnation modes of iterative retrieval are known [C-005]. Showing that each feature recurs in independent solutions is this review's judgement of what a claim about individual singularities needs.

**Assessment.** Partly sound: PRTF (a reproducibility measure over the 10 starts, S5) and reciprocal-space comparison are given. Gap: both are global or shell-averaged; no core position or line is compared between starts; the final image descends from one averaged seed. Averaging complex fields whose phase differs locally also lowers amplitude there, which may produce core-like minima (judgement). The PRTF falls to about 0.5 well inside the quoted resolution.

**Claims affected.** A-05, B-04, B-05, B-06.

**What would close it.** Vortex coordinates from two disjoint sets of starts, and from separate rocking scans.

## Topic 3: alternatives to domain vortices

**What the paper does.** Discusses a colour-map artefact at ±π (S1); does not discuss dislocations.

**What standard practice requires.** A phase vortex with low core amplitude is the BCDI signature of a dislocation [C-004].

**Assessment.** Gap. A full parent-lattice Burgers vector gives Q·b = 2π×integer at (112). The powder was ground in a mortar (p.15). Many circled cores in S.6–S.9 sit at the particle edge, where the phase is least constrained.

**Claims affected.** B-02, B-04, E-03.

**What would close it.** Several reflections (to get Burgers vectors), amplitude at cores, and unground reference particles.

## Topic 4: tracing and string metrics

**What the paper does.** Manual picking, three sweeps, adapted script, removal of short detections, smoothing for Fig. 6 (p.9, p.18).

**What standard practice requires.** A metric tested on known geometry; length density for comparison with areal densities (judgement).

**Assessment.** Gap. Alignity values contradict Fig. 4 (C-03); counts of pieces depend on segmentation (C-02); no operator or threshold variation is shown for the counts. The manual procedure is described openly, including that automation is unfinished.

**Claims affected.** C-01 to C-07, B-07.

**What would close it.** Deposit coordinates and code; test on a synthetic line and loop.

## Topic 5: depth analysis

**What the paper does.** Counts lines with any part inside a shrinking volume (Fig. 6); S.15 and S.16 give related counts.

**What standard practice requires.** Line length per unit volume in depth shells against a uniform null (judgement).

**Assessment.** Gap. Deepest-point counts (Fig. 6) and per-layer counts not divided by layer volume (S.16) cannot show shell concentration or its absence. The S.16 caption's heated/unheated contrast is not visible in its curves.

**Claims affected.** D-01 to D-06.

**What would close it.** Shell-wise length densities with counting uncertainties.

## Topic 6: samples, replication and availability

**What the paper does.** Four particles, one from the heated substrate; no data or code statement; supplement only in the arXiv source bundle.

**Assessment.** Gap for comparisons between treatments (n = 1 heated). The heating was below the transition, so no difference in domain topology is expected from it (judgement). Listing all ten catalogued crystals and the four reconstructed is clear.

**Claims affected.** D-06, E-05, B-07.

**What would close it.** Deposit of diffraction data, reconstructions and coordinates; more particles.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6; B-07 |
| P-2 | Uncertainties on quoted quantities | departs | B-06, C-02, D-05 |
| P-3 | Controls and nulls | departs | Topics 2, 5 |
| P-4 | Processing and picking bias | not enough detail to tell | Topics 2, 4 |
| P-5 | Evidence proportionate to claim | departs | B-02, B-04, E-03 |
| P-6 | Consistency of figures and text | departs | C-03, C-05, D-04, D-06 |
| P-7 | Sample size for comparisons | departs | Topic 6 |
| P-8 | Reflection sensitive to domains | departs | Topic 1 |
| P-9 | Dislocations excluded | departs | Topic 3 |
| P-10 | Reproducibility of vortices | departs | Topic 2 |
| P-11 | Density comparable with literature | departs | C-07 |
| P-12 | Tracing metric validated | departs | C-03 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed A-06 and D-03 (see `07_verification.md`).
