# Phase 5: Methods deep-dive

## Topic 1: Vector-current angle-resolved scheme and device geometry

**What the paper does.** Two synchronised current sources drive orthogonal contact pairs of an eight-terminal disc, Ix = I0 sinϕ sin ωt and Iy = I0 cosϕ sin ωt; two nanovoltmeters read Vx and Vy, and V∥ = Vx sinϕ + Vy cosϕ (Fig. 2a; Methods B). The same scheme is used for pulsed d.c. TBKT(ϕ) and Ic(ϕ) (Methods C). ϕ is stepped in 10° increments.

**What standard practice requires.** Angle-resolved multi-terminal transport needs the current distribution to be known or calibrated, a check that results do not depend on which contacts are used (T-TRANSPORT 5), and preferably a reference device of an isotropic material; [22] [C-005] used gold films and a ring device for this, and [23] [C-004] fitted longitudinal and transverse channels jointly. Critical currents measured through patterned corners and junctions are reduced by current crowding [C-002].

**Assessment.** Gap. The recipe is clear, but device dimensions, contact widths, which contacts sense voltage, the phase-lock accuracy at mA currents, and the crystal orientation relative to the contacts are not given in the main text; no reference device is shown. Because at ϕ = 0°/90° all current goes through one pair and at 45° each pair carries I0/√2, any contact-limited threshold acquires a fourfold modulation of up to √2 with maxima at 45°, and any difference between pairs adds a twofold term with axes at 0°/90°, which are exactly the symmetries and axes reported.

**Claims affected.** C-01, C-04, D-04, D-08, D-09, E-02.

**What would close it.** The identical device and measurement on an isotropic reference superconductor; a second device with the contacts rotated relative to the crystal axes; a current-distribution calculation for the disc.

## Topic 2: Rectification and second-harmonic detection

**What the paper does.** Vd.c. at 10 kHz read by Keithley 2182A nanovoltmeters; V2ω by an unstated lock-in at 17.777 Hz; comparison at 250 μA (Methods B). Eq. (1) relates the two.

**What standard practice requires.** T-LOW-NOISE-ELECTRONICS 2, 5, 7, 8: background with the sample's response removed, which lock-in output and phase are plotted, a test that harmonics are not from heating, distortion or overload, and whether values are rms or amplitude.

**Assessment.** Gap. The normal-state null (signals absent above Tc) is shown and is a useful control. But the magnitudes of the two readouts differ by a factor of about 70 (≈ 0.07 mV versus ≈ 5 mV), contrary to Eq. (1), and the main text does not reconcile them; the rms/amplitude convention, the lock-in settings and the residual magnetic field are not stated. The rectified signal is a switching signal (steps to a fixed level), so Eq. (1), a weak-nonlinearity expansion, describes it only qualitatively.

**Claims affected.** B-06, B-07, E-04.

**What would close it.** Both readouts at the same frequency, current and temperature; the conventions stated; field-symmetric data around zero after demagnetising the magnet.

## Topic 3: BKT analysis

**What the paper does.** Low-current pulsed I–V curves fitted to V ∝ I^α; TBKT(ϕ) where α = 3; Js from the universal jump (Methods C).

**What standard practice requires.** Show the I–V curves and α(T), the fit range and uncertainties; compare TBKT with the low-current zero-resistance temperature; consider inhomogeneity and finite-size effects, which produce resistive tails and shift the current scale of nonlinearity [C-001].

**Assessment.** Gap. Only the extracted TBKT(ϕ) is shown, without uncertainties. The α = 3 temperature along 0° (≈ 14.4 K, read from Fig. 3b) lies where Fig. 1(c) still shows a resistance of roughly 10–15 % of R(30 K). In a homogeneous film the BKT transition is one transition for the whole film, so a direction-dependent TBKT needs an explanation (inhomogeneity, current distribution) before it is read as a direction-dependent stiffness.

**Claims affected.** D-01, D-02, D-04, D-09.

**What would close it.** The α(T) curves for the extreme directions with uncertainties; R(T) at the lowest current along the same directions; a direct, direction-resolved stiffness measurement.

## Topic 4: Angular analysis and presentation

**What the paper does.** Two windows separated by dashed curves (Fig. 2c); envelopes shown as polar colour maps whose radial axes start at 600–700 μA, and TBKT and Ic as polar plots starting at 10 K and 700 μA (Figs. 2d,e, 3b–e). Symmetries are named ("twofold", "fourfold") without fits.

**What standard practice requires.** An objective window-assignment rule, harmonic fits with amplitudes and uncertainties (as in [C-004]), and axes that do not exaggerate the anisotropy, or a statement that the origin is suppressed (C-CONSISTENCY 3, C-PROCESSING 1 and 3).

**Assessment.** Gap. The angular patterns are visible and the qualitative description matches the figures, but the separation into windows is undescribed, no amplitude is given, and the suppressed radial origins make anisotropies of about ±13 % (TBKT) and a max/min ratio of about 1.3 (Ic) look much larger. π-periodicity is guaranteed by the reconstruction (C-03), which limits what "twofold" adds.

**Claims affected.** C-02, C-04, C-06, D-03, D-07, D-09.

**What would close it.** Switching currents extracted by a stated rule for each ϕ, fitted to cos 2ϕ and cos 4ϕ terms, with amplitudes and uncertainties.

## Topic 5: Critical-current measurement and heating

**What the paper does.** Ic(ϕ) as the maximum of dV/dI across the resistive jump under "short pulses with a low duty cycle" (Methods C); called the depairing current.

**What standard practice requires.** Pulse width and duty cycle stated, Ic shown independent of them; critical current density from known dimensions compared with a depairing estimate (CL-SUPERCONDUCTIVITY 5; C-EVIDENCE 4).

**Assessment.** Gap. Neither pulse parameters nor device dimensions are given, so the depairing identification cannot be checked. The a.c. rectification itself involves a resistive half-cycle with dissipation of order 4 μW (reviewer's estimate, 5 mV × 0.85 mA), so heating could shift the switching thresholds that bound the windows; no frequency or duty-cycle dependence of the windows is shown.

**Claims affected.** D-06, D-08, C-05, E-05.

**What would close it.** Ic versus pulse width; the windows versus a.c. frequency; device dimensions and the resulting current density.

## Topic 6: Samples, growth and fabrication

**What the paper does.** Full PLD and reduction conditions (Methods A); a low-temperature, bake-free, cap-free patterning route (Sec. II.A).

**What standard practice requires.** T-THIN-FILM-GROWTH 1, 2, 4, 5: growth conditions (given), thickness and composition measured on the film, strain state measured; for a process claim, R(T) before and after patterning (T-REPRODUCIBILITY 5 for ageing).

**Assessment.** Sound for growth conditions, which are given in enough detail to repeat. Gap for characterisation in the main text: no structure, thickness, composition or strain data, no pre-patterning Tc, no ageing data for an uncapped metastable film (all possibly in Fig. S2, not available).

**Claims affected.** A-01, A-03, D-02 (strain as an alternative).

**What would close it.** XRD and reciprocal-space maps of the measured film along both in-plane axes; R(T) before and after patterning; R(T) after storage.

## Topic 7: Replication and uncertainties

**What the paper does.** All main-text data appear to come from one device ("on the same sample", Methods C). No quantity carries an uncertainty.

**What standard practice requires.** C-STATISTICS 1, C-UNCERTAINTY 1, T-REPRODUCIBILITY 1–2: the number of devices made, measured and showing the effect; uncertainties on headline values.

**Assessment.** Gap. A single device cannot separate material anisotropy from device-specific geometry or inhomogeneity, which is the central question for the mechanism claims.

**Claims affected.** D-04, D-08, D-09, E-01, F-02.

**What would close it.** At least one more device, preferably with a rotated contact layout, and uncertainties on TBKT, Ic and window boundaries.

## Topic 8: Availability of data and supplementary material

**What the paper does.** Data "available from the corresponding author upon reasonable request"; Supplemental Material referenced throughout ([40], "URL will be inserted by publisher") but not posted on arXiv.

**What standard practice requires.** C-AVAILABILITY 1 and 2: data in a repository and analysis described enough to repeat.

**Assessment.** Gap. The control measurements (Sec. S5), the method details (Sec. S4), the second-harmonic angular data (Figs. S7–S16) and the Ic details (Fig. S22) are all in material that a reader of the preprint cannot see.

**Claims affected.** A-03, D-06, E-01, E-04, E-05.

**What would close it.** Posting the Supplemental Material and the data underlying Figs. 1–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | C-02; Topic 4 |
| P-3 | Same value everywhere | departs | A-03 (x unspecified vs x = 0.20; "~10 nm" vs "~9 nm" precursor) |
| P-4 | Derived numbers recomputed | complies | B-01; F-03 |
| P-5 | Figures match text | departs | B-03; B-05 legend |
| P-6 | Separate panels, separate data | complies | Figs. 2(d,e) and 3(c,e) are labelled as the same regimes replotted as resistance; Fig. 4(a) is a schematic; no duplication of independent panels seen |
| P-7 | Control where effect absent | complies | B-06 (normal-state null) |
| P-8 | Protection against expectation | not enough detail to tell | C-02 |
| P-9 | Alternatives tested by measurement | departs | E-05; D-04; D-08 |
| P-10 | Tier-3 evidence strength | departs | D-09; F-05 |
| P-11 | Independent lines of evidence | departs | B-07; E-01 (two readouts of the same response) |
| P-12 | Conclusions matched to results | departs | D-09; F-04; F-05 |
| P-13 | Values beyond limits | not enough detail to tell | D-06 (no dimensions) |
| P-14 | Processing steps described | departs | C-01; C-02 |
| P-15 | Unprocessed data shown | departs | C-01 (raw Vx, Vy and transverse channel not shown) |
| P-16 | Robust to processing choices | not enough detail to tell | C-02; Topic 4 |
| P-17 | Sample size stated | departs | Topic 7 |
| P-18 | Effect sizes with uncertainties | departs | C-04; Topic 4 |
| P-19 | Representative-data choice disclosed | complies | F-01 (text says selected cuts) |
| P-20 | Scatter fits measurement | not enough detail to tell | D-01 (no error bars) |
| P-21 | Uncertainties stated | departs | Topic 7 |
| P-22 | Uncertainties propagated | departs | D-02 (Js from TBKT) |
| P-23 | Calibration described | not enough detail to tell | Topic 2 |
| P-24 | Terminal configuration | not enough detail to tell | C-01 |
| P-25 | Dimensions and geometry | departs | D-06; Topic 1 |
| P-26 | Current distribution, contact independence | departs | C-01; E-02 |
| P-27 | Excitation and heating | departs | Topic 5 |
| P-28 | Zero resistance | complies | A-02 |
| P-29 | Tc criterion and agreement of probes | departs | A-02; D-01 (TBKT vs R(T)) |
| P-30 | Critical-current criterion | complies | D-05 (dV/dI maximum stated) |
| P-31 | Transition versus crossover | not enough detail to tell | D-02 |
| P-32 | Inhomogeneity of transition | departs | D-02; Topic 3 |
| P-33 | Background at reference frequency | not enough detail to tell | B-02 |
| P-34 | Lock-in output and phase | departs | Topic 2 |
| P-35 | Harmonics not from heating or distortion | not enough detail to tell | B-02; E-05 |
| P-36 | rms or amplitude | departs | B-07 |
| P-37 | Device yield | departs | Topic 7 |
| P-38 | Independent preparations | departs | Topic 7 |
| P-39 | Ageing and degradation | departs | A-01 |
| P-40 | Functional form of fits | departs | C-04; D-01 |
| P-41 | Fit uncertainties | departs | D-01 |
| P-42 | Thickness determination | not enough detail to tell | A-03 |
| P-43 | Composition measured on film | departs | A-03 |
| P-44 | Strain state measured | not enough detail to tell | A-03; D-02 |
| P-45 | Extrinsic diode mechanisms excluded | not enough detail to tell | B-06; E-01; E-05 |
| P-46 | Angular harmonic fits, both channels | departs | C-04 |
| P-47 | Geometric critical-current anisotropy | departs | D-08; Topic 1 |
| P-48 | α = 3 robustness to inhomogeneity | departs | D-02; Topic 3 |

## Effect on verdicts

No verdict changed.
