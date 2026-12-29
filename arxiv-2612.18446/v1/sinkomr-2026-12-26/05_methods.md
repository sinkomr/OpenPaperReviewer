# Methods deep-dive

## Topic 1: Electron tomography and the twin
**What the paper does.** ±80° HAADF tilt series, SIRT, custom reduction, marching cubes (p. 4).
**What standard practice requires.** Reported segmentation threshold, treatment of the missing wedge and a fidelity check (unverified judgement).
**Assessment.** Sound: named reconstruction tools, stated tilt range and mesh size. Gap: no threshold, gap width, half dimensions or reprojection.
**Claims affected.** A-07, B-04, B-10.
**What would close it.** Reprojections and loops for several thresholds; a table of twin dimensions.

## Topic 2: Micromagnetic model
**What the paper does.** MuMax3, A_ex, M_s, 4 nm cells, no crystalline anisotropy, 1 mT steps (pp. 4–5).
**What standard practice requires.** Cells small against l_ex [C-004]; anisotropy either included or estimated [C-003]; convergence tests.
**Assessment.** Sound: stated parameters and fine field steps; l_ex = 9.1 nm recomputes. Gap: no convergence test, no control run isolating coupling or geometry, anisotropy not estimated.
**Claims affected.** B-02, B-09, B-11, B-12, B-13.
**What would close it.** Mesh and sweep tests; single-half and variable-gap runs; a run with cubic anisotropy.

## Topic 3: Particle identity and dimensional calibration
**What the paper does.** Calls imaged particles "representative" or "individual" without saying whether they are one (pp. 3–8).
**What standard practice requires.** Identification of the particle behind each figure and consistent scales.
**Assessment.** Gap. Figs. 1b, 3a and S1b appear to show the same particle (same side bead, S1b rotated by about 180°). Its length is ≈ 650 nm against the Fig. 1b bar and ≈ 830 nm against the S1b bar; the near-spherical bead is ≈ 65 nm and ≈ 93 nm. A sphere's projected size does not depend on tilt, so at least one bar appears to be off by 25–45 % (if the two are the same particle). The twin is ≈ 515 nm long, so it appears to be a different particle from the imaged one; its side bead is not part of the magnetic core. The Fig. 3 bar labels have no bar line. Number of particles studied and repeats are not given.
**Claims affected.** B-04, C-08, D-02.
**What would close it.** Say which particle each figure shows and check the calibrations.

## Topic 4: Holography processing
**What the paper does.** Fourier sideband reconstruction, stack averaging, reversal by tilting in the lens field, half sum and difference (pp. 5, 13–14).
**What standard practice requires.** Stated reference holograms per panel, the reversal assumption, mask size and phase noise (reviewer's judgement; [C-005] states its reversal assumption, [C-006] its fringe spacing and resolution).
**Assessment.** Sound: software, biprism voltage, fringe spacing, exposure and stack size are given, and Fig. 3 shows a clear remanent dipole state. Gap: processing of Fig. 4b–e, mask radius, field calibration and reversal check are missing; the printed induction signs are reversed.
**Claims affected.** C-01, C-02, C-04, C-05, C-10, C-11.
**What would close it.** Publish holograms and a per-panel processing table.

## Topic 5: Correspondence of simulation and experiment
**What the paper does.** Applies four fields chosen from the twin's loop and compares states by eye (pp. 5, 8).
**What standard practice requires.** The same protocol in both and a quantitative comparison of phase maps.
**Assessment.** Gap. The simulation shows in-field states; the experiment shows remanent states. At −40 mT they disagree in kind (C-07).
**Claims affected.** C-07, C-08, D-01, D-02.
**What would close it.** Simulated phase maps of remanent states for the imaged particle, with the tilt geometry.

## Topic 6: Availability and replication
**What the paper does.** No data or code statement; one particle per technique.
**What standard practice requires.** Tilt series, mesh, input scripts and holograms deposited.
**Assessment.** Gap.
**Claims affected.** A-07, B-03, C-04.
**What would close it.** A repository.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topic 3; C-11 |
| P-3 | Controls for attributions | departs | B-04, B-09 |
| P-4 | Processing described | departs | Topics 1, 4 |
| P-5 | Conclusions match results | departs | D-01, D-02, D-04 |
| P-6 | Text, figures agree | departs | A-04, B-05, B-07, C-02, C-07 |
| P-7 | Number of particles, selection | departs | Topic 3 |
| P-8 | Crystalline anisotropy size | departs | B-02 |
| P-9 | Cell size and convergence | not enough detail to tell | Topic 2 |
| P-10 | Missing wedge, segmentation | not enough detail to tell | Topic 1 |
| P-11 | Exact reversal checked | departs | C-01 |
| P-12 | Resolution against fringes | departs | C-10 |

## Effect on verdicts
No verdict changed.
