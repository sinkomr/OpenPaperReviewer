# Phase 5: Methods deep-dive

## Topic 1: Optical birefringence measurement and calibration
**What the paper does.** Polarizer-analyzer reflection imaging through a beam splitter; Jones model with a coherent leakage field (Eqs. 14-30); Fig. 6 values "extracted from the still frames".
**What standard practice requires.** A stated inversion, leakage and background terms measured, a known retarder, and agreement with published stress-optic coefficients [C-003], [C-007].
**Assessment.** Gap. No inversion, wavelength for Figs. 5-6, |a|, χ, retarder or blank is given. As labelled, the Fig. 6 values are thousands of times the published coefficient and the stress axis stops about 1,000 times below the stresses in Fig. 5c. The leakage model itself is a sound and useful piece of analysis.
**Claims affected.** E-01, E-02, E-04, E-05, A-05, A-06.
**What would close it.** Publish code; calibrate with waveplates at several retardances; recover C for a reference fluid.

## Topic 2: Rheometry and start-up data
**What the paper does.** ARES-G2 in force rebalance mode; exponential shear with α = 1-5 s⁻¹; instrument limits drawn in Fig. 5.
**What standard practice requires.** Screening of start-up transient and points below the transducer floor; repeats.
**Assessment.** Mixed. The separated motor-transducer choice and drawn force limits are sound. The Fig. 6 stress axis, as labelled, extends far below the 1 mN normal-force limit (about 4 Pa) and ends about 1,000 times below the stresses in Fig. 5c, so which points are trustworthy cannot be told; no repeats are stated.
**Claims affected.** E-05, E-02.
**What would close it.** Mask out-of-range points; Newtonian start-up control; n ≥ 3 runs.

## Topic 3: Particle migration experiment
**What the paper does.** One PP run (500 µm gap) and one CP run (5°) at 500 s⁻¹ with 20 µm PS in 3:1 glycerol-water.
**What standard practice requires.** Density matching or a buoyancy and inertia estimate; matched geometry; concentration profiles; repeats. The paper's own ref. 68 used neutrally buoyant suspensions [C-001].
**Assessment.** Gap. Not density matched, no estimate of secondary flow or buoyancy, unmatched gaps.
**Claims affected.** B-02, B-03, B-04, B-06.
**What would close it.** Density-matched fluid; rate and viscosity series; radial number density.

## Topic 4: Image processing
**What the paper does.** Background comparison and annuli for velocity; I/I0 normalisation with a nonlinear colour bar for Fig. 5.
**Assessment.** Gap. Velocity estimator, smoothing, windows and time axis are not given; Fig. 5b time stamps are out of order.
**Claims affected.** B-06, D-01.
**What would close it.** Release raw frames and scripts.

## Topic 5: Optical design and local height
**What the paper does.** Transparent axicon, Zemax design, height h = rα.
**Assessment.** The design approach, the reasoning that a transparent cone deviates rays far less than a reflective one, and the telecentricity correction are sensible. Performance is simulated only; the measured intensity is not divided by local height.
**Claims affected.** A-03, A-04, C-01, D-02.
**What would close it.** Resolution target; Δn(r) maps.

## Topic 6: Consistency, statistics and availability
**What the paper does.** No uncertainties, no repeat counts, no data or code statement.
**Assessment.** Gap. Gap heights (500 and 425 µm) and cone angles (5° and 1°) differ between experiments, which is legitimate but should be listed per figure; Fig. 6 geometry is not stated. Broken references and a placeholder caption (Fig. 7) remain.
**Claims affected.** B-05, A-05.
**What would close it.** A table of runs per figure with n and uncertainties; deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topic 1, Topic 6 |
| P-3 | Null and control measurements | departs | Topic 1, Topic 2 |
| P-4 | Ordinary alternatives tested | departs | B-02, D-04, E-05 |
| P-5 | Processing steps stated | departs | Topic 4 |
| P-6 | Conclusions matched to results | departs | B-04, E-01 |
| P-7 | Values beyond established limits | departs | E-02 |
| P-8 | Internal consistency | departs | C-01, E-02, Topic 6 |
| P-9 | Repeats and scatter | not enough detail to tell | Topic 6 |
| P-10 | Stress-optic linearity and coefficient | departs | E-02 |
| P-11 | Intensity-to-retardance inversion | departs | Topic 1 |
| P-12 | Start-up and noise screening | departs | Topic 2 |
| P-13 | Migration against inertia, buoyancy | departs | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
