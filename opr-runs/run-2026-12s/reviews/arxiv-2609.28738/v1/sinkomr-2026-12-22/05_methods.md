# Phase 5: Methods deep-dive

## Topic 1: Driven phase-sensitive mapping

**What the paper does.** A transducer pair drives one cavity; a lock-in records amplitude and phase with a microphone moved cavity to cavity (pp. 3, 6). For the chains, source and microphone move together.

**What standard practice requires.** Resonance widths, the response at the source site or a statement of why it is absent, and frequency sweeps at representative sites. Ref. 24 shows single-cavity spectra with distance [C-005].

**Assessment.** Sound in principle and the fixed-source scheme gives relative phase directly; gap: no Q or linewidth, no source-cavity datum, no frequency steps, no calibration, no repeats.

**Claims affected.** B-05, D-03, D-08, E-02.

**What would close it.** Spectra with fitted widths; amplitude and phase in the driven cavity.

## Topic 2: Linewidth against gap

**What the paper does.** Quotes gaps of 72 Hz (simulated) and 83 Hz (measured) and calls the band isolated. No linewidth is given.

**What standard practice requires.** A comparison of the gap with the resonance width.

**Assessment.** Gap in reporting. Read from the colour scale on the upper side of the flat band, the Fig. 4d ridge is about 60 Hz wide at half amplitude (rough: colour map and interpolation are not specified), below the 83 Hz gap. The 0.12 kHz peak of Fig. 5e is a 55-cavity average near a corner and probably blends several modes. So the flat band appears resolved, but the gap is only a little larger than the width, and a driven map still contains some other states. The width is far larger than the 3 Hz between the corner peak and the implied band edge.

**Claims affected.** D-01, D-03, E-02.

**What would close it.** Fitted widths per cavity; projection onto the flat band using several source positions.

## Topic 3: Band-structure processing and overlay

**What the paper does.** Per-sublattice Fourier transform of one fixed-source map at each frequency, magnitudes averaged over 14 sublattices (Eqs. 5, 6), white simulation overlaid. 266 resonators are about 19 cells, so the momentum resolution is coarse and the smooth map along Γ-K-M-Γ is interpolated by a method not stated.

**What standard practice requires.** Stated interpolation and padding; simulations plotted as computed or the scaling stated.

**Assessment.** Gap. The overlay is compressed about 6 % relative to Fig. 3e (D-02), and the lowest tick label is inconsistent with the other ticks.

**Claims affected.** D-01, D-02.

**What would close it.** Numerical peak positions, raw simulation values, and the processing parameters.

## Topic 4: Tight-binding model (recomputed in this review)

**What the paper does.** Eq. 2 with ε0 = 1, εI = 0.26, t = 0.35, t′ = 0.007, fitted to COMSOL (p. 6).

**What standard practice requires.** Enough detail to reproduce, including the finite geometry.

**Assessment.** Sound for the bulk. This review built the 14-site cell (hexagon, six apex sites, two corner sites) from Fig. 3b and diagonalized on a 24 × 24 momentum grid: flat band 1.946, next band maximum 1.858, gap 0.088, bottom -0.132, matching the span of Fig. 3d after an offset of about 3.83. On hexagonal flakes of 19 and 61 cells with the five sites of Fig. 5b removed, one gap state appears at 1.883 with about 98 % weight in the corner cell; shifting the on-site energy of sites that lost bonds by ±0.05 keeps it there. A point-driven solution at the flat-band energy with half-widths of 5, 20, 40 and 60 (in thousandths of an energy unit) gives the undriven hexagon sites 0.99-1.0, 0.91-0.93, 0.74-0.81 and 0.59-0.71 of the driven site. The finite-flake edge construction is this review's choice, since the paper does not give one.

**Claims affected.** C-03, A-07, E-02, E-04, D-03.

**What would close it.** Publishing the lattice files, corner energies and the finite geometry.

## Topic 5: Controls

**What the paper does.** Trivial chain, trivial corner, a dispersive frequency (3.9 kHz).

**What standard practice requires.** A comparison where the effect should be absent.

**Assessment.** Sound: each main effect has one. Each is a single realization.

**Claims affected.** B-05, D-04, E-03.

**What would close it.** Repeat corners and a second source position.

## Topic 6: Availability

**What the paper does.** No data or code statement; supplementary information is mentioned but absent; cavity dimensions not given.

**What standard practice requires.** Deposited maps, spectra, simulation and print files.

**Assessment.** Gap.

**Claims affected.** C-06, D-02, D-11.

**What would close it.** A repository with those files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code, supplement, detail | departs | C-06, D-11 |
| P-3 | Uncertainties on headline numbers | departs | D-01, E-02 |
| P-4 | Uncertainty into derived values | departs | E-02 |
| P-5 | Calibration | not enough detail to tell | Topic 1 |
| P-6 | Controls present | complies | Topic 5 |
| P-7 | Guard against selective choices | not enough detail to tell | B-03, E-03 |
| P-8 | Alternatives measured | departs | E-04, D-06 |
| P-9 | Processing described | departs | Topic 3 |
| P-10 | Raw data shown | complies | Figs. 4c and 5 show site values |
| P-11 | Robust to processing | not enough detail to tell | E-03 |
| P-12 | Priority claim evidence | not enough detail to tell | F-01, A-05 |
| P-13 | Independent evidence lines | complies | C-04 (simulation and measurement) |
| P-14 | Conclusions within results | departs | F-02, F-03, A-02 |
| P-15 | Values beyond limits | not applicable | none found |
| P-16 | Consistent values | departs | D-02, E-01 |
| P-17 | Recomputable numbers | departs | D-01; C-05 complies |
| P-18 | Figures match text | departs | B-04, D-08, E-01 |
| P-19 | Separate data in panels | complies | no repeated panels seen |
| P-20 | Sample and repeat counts | departs | Topic 5 |
| P-21 | Effect sizes | departs | B-04, D-08 |
| P-22 | Selections disclosed | departs | B-03, E-03 |
| P-23 | Scatter plausible | complies | Figs. 2, 4: uneven as expected |
| P-24 | Linewidth against gap | departs | Topic 2 |
| P-25 | Source-cavity response | departs | D-03, D-10 |
| P-26 | Driven simulation | departs | D-03, E-04 |
| P-27 | Overlay scaling stated | departs | D-02 |

## Effect on verdicts

No verdict changed in Phase 5.
