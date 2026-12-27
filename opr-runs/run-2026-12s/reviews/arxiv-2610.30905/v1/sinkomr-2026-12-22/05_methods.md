# Phase 5: Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** Calibrated MOVPE growth of a 20.5-pair DBR with buried and surface dot layers; SEM thicknesses and AFM of the surface layer (p. 3-4, Fig. 1).

**What standard practice requires.** Thickness, index and density checks on the grown wafer.

**Assessment.** Sound for the stack. Gap: density, size and shape are from uncapped surface dots. At 1.3×10⁸ cm⁻² an 80×64 µm² field would hold about 6700 dots, against ">100 spots" through the 1500 nm long-pass, so the surface layer may not represent the optically active one.

**Claims affected.** A-03, A-04.

**What would close it.** Structural data on the buried layer, or a spot-density count.

## Topic 2: Optical simulation

**What the paper does.** 3D FDTD reflectivity and extraction efficiency (p. 4, Fig. 2).

**What standard practice requires.** Stated input stack, collection angle, and agreement with measurement.

**Assessment.** The extraction magnitude is sound: a transfer-matrix dipole calculation made for this review gives 13.5% into the air hemisphere and 2.6% without the DBR. Gaps: the collection angle is not stated (about 5% into NA 0.7); the plotted FDTD stopband (about 110 nm at R > 0.9) is twice the measured one, while the same transfer-matrix model gives 48 nm. The calculation assumes lossless layers, no dispersion, normal incidence for reflectivity and no surface dot layer.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** FDTD inputs, a measured-simulated overlay, and the efficiency into NA 0.7.

## Topic 3: Localization

**What the paper does.** One 800 ms image, 2D Gaussian fit, pixel scale 125 nm (p. 5-6, Fig. 3).

**What standard practice requires.** Precision in terms of photon number and background, checked by repeated frames [C-009].

**Assessment.** The fit and the statement that it is statistical precision only are sound. Gaps: no repeats, photon count or pixel-scale uncertainty; no DBR-free comparison. The 10×10 µm² box in Fig. 3b differs from the 50×50 px (6.25 µm) fitted region.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Repeated localizations and a reference sample.

## Topic 4: Autocorrelation and blinking

**What the paper does.** Raw peak areas, ±1 ns, normalized at 10 periods (p. 7-8, Fig. 4b).

**What standard practice requires.** Normalization far beyond the blinking time [C-003]; counts and errors.

**Assessment.** Raw, uncorrected values are a strength. Gaps: residual bunching at 131 ns (about 1.18 on the paper's own blinking time); bin width and counts absent; quoted errors smaller than the plotted counts allow.

**Claims affected.** E-02 to E-06.

**What would close it.** Longer-delay normalization and counts.

## Topic 5: HOM analysis

**What the paper does.** Parallel and orthogonal histograms; V = 1 − A∥/A⊥ against window; a fit to the parallel data (p. 8, Fig. 4c-d).

**What standard practice requires.** Equal normalization, errors from counts, a model consistent with the integrated visibility, response and setup parameters [C-001, C-003].

**Assessment.** Raw reporting and the window dependence are sound, and side peaks of the two records agree. Gaps: fit and integral disagree (0.22 against 0.41); errors of 1% are too small; splitting ratios, response, acquisition times and bin width are missing; the drawn window (about 3 ns) differs from the stated 2 ns. In Fig. 4d, if "x2" means the centre is magnified twice, the orthogonal central peak is about 0.36 of the ±13 ns peaks, against about 0.67-0.71 expected for a one-period delay (calculation, with or without the bunching of Topic 4). The label needs explaining; it does not enter V = 1 − A∥/A⊥ if both records share it.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Count tables, a joint response-convolved fit, and the peak-area ratios across the whole cluster.

## Topic 6: Sample of emitters and availability

**What the paper does.** All quantum optics from one dot. No data or code statement. SI cited but not available.

**What standard practice requires.** Several emitters for platform statements; data and SI.

**Assessment.** Gap.

**Claims affected.** F-06, C-04, D-04; C-05, B-05, D-02 (SI).

**What would close it.** SI, data deposit, statistics over dots.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topics 2, 5 |
| P-3 | Uncertainties stated | departs | E-05, F-02 |
| P-4 | Uncertainty propagation | departs | F-02, E-05 |
| P-5 | Calibrations described | not enough detail to tell | B-01, Topic 3 |
| P-6 | Controls (no DBR, orthogonal) | departs | C-04; orthogonal record complies |
| P-7 | Protection against expectation | not enough detail to tell | F-06 |
| P-8 | Alternatives measured | departs | D-03 |
| P-9 | Processing described | not enough detail to tell | Topics 4, 5 |
| P-10 | Raw data shown | complies | Fig. 3c, 4b, 4d |
| P-11 | Robustness to choices | departs | F-03; window curve complies |
| P-12 | Strength for tier-3 claim | complies | G-06 |
| P-13 | Independent evidence | departs | C-04, F-06 |
| P-14 | Abstract matches body | departs | E-03 |
| P-15 | Values beyond limits | complies | B-01 (relative value) |
| P-16 | Same values everywhere | departs | E-03, G-04; 2.5 and 3 nm both used |
| P-17 | Recomputable numbers | departs | D-03, E-03 |
| P-18 | Figures match text | departs | B-02, C-01; Fig. 4 caption names a panel (e) |
| P-19 | Separate panels, separate data | complies | Fig. 4b-d |
| P-20 | Number of emitters | departs | F-06 |
| P-21 | Effect sizes with errors | complies | E-01, F-01 |
| P-22 | How examples were chosen | not enough detail to tell | F-06 |
| P-23 | Scatter against errors | departs | E-05, F-02 |
| P-24 | Normalization beyond blinking | departs | E-06 |
| P-25 | Fit against integrated visibility | departs | F-03 |
| P-26 | Equal normalization and errors in HOM | not enough detail to tell | F-01, F-02 |
| P-27 | Precision against photon budget | departs | C-03, C-04 |
| P-28 | Simulation consistency | departs | B-02, B-03 |

Also noted: the Fig. 2c single-dot spectrum has its strongest line near 1558 nm, while p. 4 speaks of the single QD position of 1549 nm; the caption calls 2c "an example", so this may be another dot. Table 1 lists a 44.2 µeV linewidth for this work with no measurement described anywhere in the text.

## Effect on verdicts

No verdict changed.
