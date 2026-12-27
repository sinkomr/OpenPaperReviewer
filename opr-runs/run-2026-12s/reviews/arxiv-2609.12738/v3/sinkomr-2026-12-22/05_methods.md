# Phase 5: Methods deep-dive

## Topic 1: Crystals and devices
**What the paper does.** CVT growth, EDS, XRD (App. A); exfoliated flakes on pre-patterned contacts (p. 1-2); device images as insets of Fig. 7.
**What standard practice requires.** Composition and structure checks, device dimensions, contact layout, device count.
**Assessment.** Composition and c-axis orientation are shown. Gap: thickness, dimensions, contact assignment, current and device number are not given, so values in Ω cm cannot be checked.
**Claims affected.** B-03, B-04, C-02.
**What would close it.** A table of devices with dimensions and contact configuration.

## Topic 2: Magnetometry and anisotropy
**What the paper does.** Bulk M(B) to 7 T, two directions (Fig. 1(a),(b)).
**What standard practice requires.** Hard-axis saturation or torque to obtain anisotropy.
**Assessment.** The curves are clear and support the easy plane. Gap: they are read as a reduced anisotropy although the hard-axis magnetization falls [C-001].
**Claims affected.** A-05, C-02, E-06, E-07.
**What would close it.** K from torque or saturation along c.

## Topic 3: Hall measurement and processing
**What the paper does.** Antisymmetrizes Hall curves; extrapolates a high-field linear fit and subtracts (App. B).
**What standard practice requires.** ρxx for conversion and contamination checks [C-004]; anomalous part as ρxy − R0·B; stated antisymmetrization for angle sweeps.
**Assessment.** Raw field sweeps are shown (sound). Gap: the plotted anomalous part is the complement of it; ρxx absent; angle-sweep processing unstated; the 30 K sweep in Fig. 3(d) is not periodic.
**Claims affected.** B-04, B-05, C-07.
**What would close it.** ρxx(B,θ), antisymmetrization recipe, corrected Fig. 7.

## Topic 4: Harmonic analysis
**What the paper does.** FFT of ρxy(θ); A3/A1 against B² (Figs. 4, 5, 8, 9).
**What standard practice requires.** Absolute amplitudes with uncertainties.
**Assessment.** The Fourier reconstructions are sound descriptions. Gap: only ratios and colour maps are given; they disagree with the angular curves (D-02, C-03, D-04). Method of this review: amplitudes digitized from the Fig. 3 image by marker colour and least squares (00_extraction.md); overlapping markers add uncertainty of about ±0.02 Ω cm.
**Claims affected.** C-03, D-01, D-02, D-03, D-04.
**What would close it.** Numerical data and script.

## Topic 5: Consistency between field and angle sweeps
**What the paper does.** Measures ρxy(B) at fixed angle and ρxy(θ) at fixed B on the same devices.
**What standard practice requires.** The two must agree where they overlap.
**Assessment.** Gap: at θ = 90° they differ by up to a factor of about 3 (B-04), and Figs. 1(c) and 7(a,b) differ by about 20% at 4 T.
**Claims affected.** B-04, E-05.
**What would close it.** Overlay of both on one plot, with run history.

## Topic 6: Symmetry analysis and controls
**What the paper does.** Appendix D expansion; MST device and 30 K as contrasts.
**What standard practice requires.** Azimuthal rotation [C-005]; expansion invariant under the parent point group.
**Assessment.** MST and 30 K contrasts are useful. Gap: no φ rotation; linear in-plane term is symmetry forbidden; θ harmonics do not test C3.
**Claims affected.** E-01, E-02, E-06.
**What would close it.** φ rotation and a corrected expansion.

## Topic 7: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Data for the main figures.
**Assessment.** Gap.
**Claims affected.** D-02, D-04.
**What would close it.** Deposit of sweep data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 4 |
| P-3 | Controls present | complies | MST, 30 K; Topic 6 |
| P-4 | Alternatives measured | departs | B-04, E-01 |
| P-5 | Processing stated and robust | departs | B-05, Topic 3 |
| P-6 | Evidence matches claim size | departs | E-06 |
| P-7 | Conclusions match results | departs | D-01, E-07 |
| P-8 | Values agree across paper | departs | D-02, Topic 5 |
| P-9 | Device count and scatter | departs | D-04, Topic 1 |
| P-10 | Point-group allowance checked | departs | E-02, B-04 |
| P-11 | Azimuthal rotation test | departs | E-01 |
| P-12 | Amplitude field scaling | departs | D-01 |
| P-13 | ρxx reported | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
