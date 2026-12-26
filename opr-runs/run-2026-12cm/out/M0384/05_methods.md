# Phase 5: Methods deep-dive

## Topic 1: Imaging, tracking and the quantities extracted

**What the paper does.** Bright-field video at 40 fps with a 40×/0.6 objective and Crocker–Grier tracking (Sec. II.E). Extracts r(φ), rsc, d, vsc, P(d).

**What standard practice requires.** Definitions of each derived distance and speed, the steady-state window, numbers of particles and runs, and the meaning of error bars.

**Assessment.** Tracking itself is routine and the trajectories in Figs. 2a, 4a, 6b–d and Movies SM1, SM2, SM4–SM6 show the reported behaviour. Gap: r, d and the speed definition are not given; n and error type are nowhere stated; Figs. 5b and 5d disagree at low f; Fig. 5c is bimodal at 5 Hz.

**Claims affected.** B-01, E-05, E-07.

**What would close it.** A definitions paragraph, n per point, and the raw trajectories (the cited repository).

## Topic 2: Particle height

**What the paper does.** Infers a lift; height appears only in simulation (Figs. S1, S4c).

**What standard practice requires.** A height measurement where a vertical motion carries the argument; ref. 23 used image intensity on this system [C-002].

**Assessment.** Gap.

**Claims affected.** C-01, C-02, C-05.

**What would close it.** Calibrated intensity or holographic z(t) at the obstacle for several f.

## Topic 3: Controls for the mechanism

**What the paper does.** Varies f and lp; adds a continuous wall of the same height.

**What standard practice requires.** Variation of the parameter said to cause the effect (obstacle height), and of the competing force (buoyant weight) [no outside source needed].

**Assessment.** The wall is a useful limiting case and the f scan at fixed geometry is a clean control variable. Height and density are never varied.

**Claims affected.** C-02, C-03, C-04, C-08, D-07.

**What would close it.** Pillars of several heights; rollers of two densities.

## Topic 4: Scaling fits

**What the paper does.** Power-law lines on log axes (Figs. 2d, S3) and a line through threshold midpoints (Fig. 4b).

**What standard practice requires.** Fitted exponents with uncertainty over a range that separates candidate laws.

**Assessment.** Gap: factor-8 range in f, factor-2.3 range in lp; competing forms fit comparably.

**Claims affected.** B-05, C-06, D-03, D-04.

**What would close it.** Wider range, finer threshold steps, free-exponent fits.

## Topic 5: Bead simulations

**What the paper does.** RPY Brownian dynamics, 12-bead particle, 32-bead pillars, no lubrication (Sec. II.F).

**What standard practice requires.** Geometry matching the experiment, a benchmark at the chosen resolution, stated time step and run count [C-006].

**Assessment.** Qualitative value: they show arrest, rise and a frequency contrast. Gaps: pillar 16 µm against 11.5 µm; no benchmark; no force extraction although the model would allow it.

**Claims affected.** A-03, A-04, B-06, B-07, C-07.

**What would close it.** Rerun at experimental height, vary it, and report vertical force against r.

## Topic 6: Magnetic actuation and many-particle runs

**What the paper does.** 10 mT up to 20 Hz, 15 mT above; multiple rollers on lp = 6 µm.

**What standard practice requires.** A synchrony check and an estimate of induced dipole forces (unverified judgement).

**Assessment.** Synchrony is consistent with constant far-field ξ. Dipole forces between rollers are not mentioned. They may affect spacing (estimate in F-02), but the speed-up grows with f at fixed field, so they are unlikely to be its source.

**Claims affected.** A-02, F-01, F-02, F-03.

**What would close it.** Magnetisation data; multiple rollers on a bare substrate.

## Topic 7: Data and code availability

**What the paper does.** Cites a Zenodo DOI; supplies movies and an SI as ancillary files; no code.

**What standard practice requires.** A resolving archive.

**Assessment.** Movies are informative. The DOI did not resolve on 2026-12-26 [C-009].

**Claims affected.** A-05.

**What would close it.** Publish the deposit and the simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data retrievable | departs | A-05; Topic 7 |
| P-2 | code and analysis detail | departs | Topics 5, 7 |
| P-3 | defined uncertainties | departs | Topic 1 |
| P-4 | uncertainty on exponents | departs | B-05, D-03; Topic 4 |
| P-5 | scale and field calibration | not enough detail to tell | Topic 6 |
| P-6 | control without effect | departs | C-02, F-02; Topic 3 |
| P-7 | alternatives measured | departs | C-02, F-02 |
| P-8 | processing described | departs | E-05, E-07 |
| P-9 | robustness to fit form | departs | B-05, D-03 |
| P-10 | evidence in proportion | departs | C-02 |
| P-11 | conclusions match results | departs | C-02, E-02 |
| P-12 | agreement across figures | departs | A-04, B-06, E-05, E-07 |
| P-13 | derived numbers recomputable | departs | E-02, E-07 |
| P-14 | n stated | departs | Topic 1 |
| P-15 | scatter consistent | not enough detail to tell | Topic 1 |
| P-16 | height measured | departs | Topic 2 |
| P-17 | magnetic interactions | departs | F-02 |
| P-18 | synchronous rotation | complies | A-02 |
| P-19 | bead model geometry and benchmark | departs | A-03, A-04 |
| P-20 | scaling validity and length scales | departs | C-06 |

## Effect on verdicts

No verdict changed in Phase 5.
