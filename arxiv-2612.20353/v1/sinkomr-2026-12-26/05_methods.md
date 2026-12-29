# Phase 5: Methods

## Topic 1: Stroboscopic imaging and displacement extraction

**What the paper does.** 20 Hz camera, strobed LED, 12 phase points over five cycles, Ncorr DIC, noise about 2 nm (p. 6, p. 19, Figs. S1-S3).

**What standard practice requires.** The same approach with drive-synchronous strobing was used for acoustical activity in lattices [C-001].

**Assessment.** Sound in principle; signals of 10-30 nm sit well above the noise, and the raw trajectories are shown. Gap: the S2 worked example does not reproduce its own x value (B-03).

**Claims affected.** B-02, B-03, C-02.

**What would close it.** A statement of offsets and frame transforms, and the analysis script.

## Topic 2: Extraction of the rotation angle

**What the paper does.** α is the angle between input and output polarization directions (p. 8, p. 19).

**What standard practice requires.** A stated fit, its uncertainty, the output ellipticity, the sign convention and the rule for unwrapping beyond 90° (judgement).

**Assessment.** Gap. None of these is given; image y axes often point down, so clockwise versus counterclockwise cannot be checked.

**Claims affected.** C-01, C-03, C-04.

**What would close it.** Fit major axis and ellipticity at each frequency, with the convention stated.

## Topic 3: Controls

**What the paper does.** One PDMS pillar without yarn at 1 Hz-10 kHz and 20 kHz (Fig. S4).

**What standard practice requires.** A control matched in everything but chirality, over the same band [C-001]; and variation of the incident polarization angle, which acoustical activity ignores [C-001].

**Assessment.** Gap. No straight-yarn control; no 12-18 kHz control; the 20 kHz output is turned; input angle not varied.

**Claims affected.** C-06, D-01, E-07.

**What would close it.** Straight-yarn and racemic (half left, half right) pillars, and an input-angle scan.

## Topic 4: Sample preparation and reproducibility

**What the paper does.** Hand-twisted commercial yarn cast in PDMS and razor-cut (p. 18); three samples per condition.

**What standard practice requires.** Measured geometry of each sample: pitch, diameter, centring, section shape.

**Assessment.** Gap. Three replicates and their spread are shown, which is good. But sample-to-sample spread is large, series with the same nominal geometry differ by about 2× (E-03), and no per-sample geometry is given.

**Claims affected.** E-01, E-03, E-07, D-05.

**What would close it.** Micro-CT or two-view microscopy of each pillar with a sample table.

## Topic 5: Simulation

**What the paper does.** COMSOL classical elasticity: Floquet unit cell and finite pillar (pp. 20-21, Table S1).

**What standard practice requires.** Stated geometry, mesh convergence, matched parameters (judgement).

**Assessment.** Gap. Methods describe a single inclusion of section d swept on a helix; Figs. 3c,d draw three strands; Fig. 1a two. Helix radius is not stated. Figs. 4b and 4h disagree at one stated geometry. No mesh study. Fig. 3f/3g colours for LH and RH are the reverse of Figs. 3a/b, and the caption of 3b mentions an inset that is not there. The dispersion analysis itself does show the qualitative mechanism.

**Claims affected.** D-01, D-03, D-04, D-07, E-02, E-05.

**What would close it.** Input files, or a full table of geometry and mesh per figure.

## Topic 6: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data and analysis available or a reason given.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit images, displacement series, analysis code and COMSOL models.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties and α extraction | departs | Topic 2 |
| P-3 | null control | departs | C-06 |
| P-4 | ordinary alternatives tested | departs | D-01, C-07 |
| P-5 | processing described | not enough detail to tell | Topic 1 |
| P-6 | conclusions match results | departs | C-03, A-02, F-04 |
| P-7 | consistency across figures | departs | E-03, E-05 |
| P-8 | recomputable numbers and equations | departs | D-02, B-03 |
| P-9 | n and scatter | complies | n = 3 stated; C-05, E-07 |
| P-10 | input-angle independence | departs | D-01 |
| P-11 | matched achiral control | departs | C-06 |
| P-12 | ellipticity reported | departs | Topic 2 |
| P-13 | simulated geometry stated | departs | Topic 5 |
| P-14 | quantitative agreement | departs | D-01, E-02 |

## Effect on verdicts

No verdict changed.
