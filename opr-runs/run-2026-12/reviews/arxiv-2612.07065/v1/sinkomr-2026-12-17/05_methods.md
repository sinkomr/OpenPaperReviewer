# Phase 5: Methods deep-dive

Eight topics. Standard-practice sources marked [C-0nn] were identified by record in this run and are listed with their status in citations.json; most were read at abstract level or not at all in Phase 7, and the judgements stated do not rest on them.

## Topic 1: Time-resolved X-ray diffraction at SACLA and PF-AR

**What the paper does.** XFEL (10 keV, 30-fs pump, 1° to the X-ray beam, 30 Hz on/off alternation, 50-µm X-ray and 500-µm pump spots; timing accuracy about 7 fs rms) and synchrotron (15 keV, about 100-ps pulses, EIGER2 double-gating, pump 15° to the beam, 945 Hz, 300 × 450 µm X-ray and 1500 × 800 µm pump spots). Peak position and height by Gaussian fits (0 0 9) at both; superlattice by region-of-interest intensity at a fixed angle at the XFEL and by Gaussian fits at the synchrotron (pp. 25-27; SI Note 3). Pump-on and pump-off signals are recorded in alternation or on consecutive pulses, which removes slow drifts.

**What standard practice requires.** Pump-on/pump-off referencing and normalisation to incident intensity; a measured time zero and instrument response; excitation stated as absorbed fluence with the penetration depth; fit of strain versus time; for fixed-angle intensities, a check that the signal is amplitude and not position or width [C-009].

**Assessment.** Gap in parts, sound in others. Sound: alternating on/off references, the full set of fit channels for (0 0 9) in SI Figs. 4-5, a linear fluence test at single delays, an explicit statement that the superlattice was not profile-fitted at the XFEL. Gap: the XFEL superlattice record is a fixed-angle ROI intensity, so a shift or broadening of the peak would also modulate it (not tested); the two instruments differ in pump geometry, spot, repetition rate and analysis and are put together without an absorbed-fluence calibration (B-07, G-06); no normalisation, ROI size or shot numbers are given.

**Claims affected.** B-07, B-08, C-02, D-07, E-01, G-04, G-06.

**What would close it.** Absorbed fluence for each geometry; an overlapping delay scan (20 ps to 500 ps); the ROI definition and normalisation; a rocking scan of the superlattice at a few delays to show the oscillation is amplitude.

## Topic 2: Sample preparation and characterization

**What the paper does.** Reactive RF sputtering on YSZ(111), Fe/Yb = 1.94 by X-ray fluorescence, lattice parameters from a least-squares fit to several reflections at BL-4C, (0 0 3n) θ-2θ scan, phi scan of (104) (minor 60° twin fraction), superlattice scans and temperature dependence, SHG polarimetry (pp. 24-25; SI Notes 1-2). Minor Fe3O4 and YbFeO3 phases are stated.

**What standard practice requires.** Phase purity, thickness, composition and crystallinity of a film, stated with their uncertainties and the sample temperature during the experiment.

**Assessment.** Largely sound: the structure type, orientation and charge order are shown and the secondary phases and twin fraction are disclosed. Gaps: the thickness is asserted without a method (A-04), and the room-temperature intensity of the superlattice is about 38 per cent of its low-temperature value, so the sample temperature matters (A-05; Topic 3).

**Claims affected.** A-04, A-05, B-05.

**What would close it.** An X-ray reflectivity or cross-sectional thickness; the sample temperature during measurement.

## Topic 3: Excitation, absorbed fluence and heating

**What the paper does.** Pump at 1.55 eV, fluence 3.7 mJ cm-2 (X-ray) and 3.2 mJ cm-2 (SHG); linear fluence tests (SI Note 4). The paper gives no reflectivity, absorption coefficient, penetration depth, absorbed fraction, energy density or temperature rise, and the pump's relation to the film's absorption is by citation (A-06). The paper does not compare the nanosecond decay with the static temperature dependence it measured (SI Fig. 2b).

**What standard practice requires.** The excitation density in absorbed energy per volume, the resulting temperature after thermalisation, and a comparison with the equilibrium temperature dependence of the observables, before a slow process is assigned to a non-thermal mechanism [C-009].

**Assessment.** Gap with consequences. My order-of-magnitude estimate (work/R0006/heat_estimate.py; assumptions: Dulong-Petit heat capacity of about 3.4 J cm-3 K-1 from the paper's cell parameters and a density of 6.75 g cm-3 if Z = 3, an absorbed fraction of 0.4 to 1) gives a temperature rise of 45 to 150 K. Reading SI Fig. 2b, a static change of -0.6 to -0.65 in the superlattice intensity needs a rise of 41 to 46 K from 300 K, and the 1-ns c-axis shift (0.05 per cent) then implies an expansion coefficient of about 1.2e-5 per kelvin, an ordinary value (general knowledge). So the 1-ns observables are the size expected for a heated film. At 15 ps the superlattice loss is only about -0.08 to -0.10 (about 7 K equivalent), so the early lattice shift is not thermal. This is a consistency check I carried out; it does not show that the decay is thermal, but the paper does not show that it is not (E-01, E-02, B-08). Photons per Fe are about 0.06 at full absorption, so the excitation is not weak.

**Claims affected.** A-06, B-04, B-08, C-07, E-01, E-02, F-02.

**What would close it.** The absorbed energy density, a temperature estimate with its uncertainty, and a plot of ΔI/I and Δq against the static temperature curves; a fluence series at 0.1 to 1 ns.

## Topic 4: Time-resolved SHG

**What the paper does.** 800-nm pump, 1300-nm probe, SH at about 650 nm, a-axis parallel polarizations (d11), 1 kHz, photomultiplier, ΔI/I at 3.2 mJ cm-2; fluence series at 0.4 ps (pp. 27; SI Fig. 6c).

**What standard practice requires.** The pump-induced change in the linear optical response at the fundamental and SH wavelengths, the probe depth, an unsaturated excitation, error bars and a sampling of the time axis fine enough for the dynamics discussed [C-011].

**Assessment.** Gap. Sound: the geometry is the one the same group used before and the tensor assignment is checked on this film (SI Fig. 3). Gap: no reflectivity control for the film (a control was done on bulk LuFe2O4 in ref. [22], C-002); no error bars; the SHG point spacing after 0.5 ps (0.2 ps) is too coarse for the 0.72-ps oscillation; the fluence of 3.2 mJ cm-2 is at the onset of saturation (G-05); the probe pulse duration is not given (G-02). The statement "directly probes polarization" in the abstract is stronger than the body (C-03).

**Claims affected.** C-01, C-03, C-09, D-09, E-02, E-05, G-02, G-05.

**What would close it.** Linear reflectivity and absorption at 1300 and 650 nm after the pump, an unsaturated finely sampled trace with error bars, and an out-of-plane geometry.

## Topic 5: The coherent-oscillation analysis

**What the paper does.** A model of a single exponential rise plus a damped cosine, convolved with a 30-fs Gaussian, fitted to the XFEL superlattice trace (30-fs steps, to 3 ps), with errors as statistical fit errors; residual by subtracting the fitted background; Fourier transform of the residual; phase and period reported (p. 15; Methods p. 28; Fig. 3).

**What standard practice requires.** All fit parameters and the data window; sensitivity to the form of the background; an independent measurement of the mode; for the mechanism, more than a phase; a stated spectral resolution [C-008, C-012].

**Assessment.** Gap. Sound: the fit is displayed against the raw data and the raw trace itself shows the dip and recovery; SI Fig. 7 shows reproducibility of the dip and partial recovery at three fluences. Gap: τbg, Abg and A are not reported, the sign of A is not given, no alternative backgrounds were tried, the transform window is not stated, the 1.4-THz peak sits in a broad envelope (D-03), and the assignment as an in-plane Fe-sheet shear mode rests on a frequency analogy (D-05) and on a null in (0 0 9) whose sensitivity is not calculated (D-07; my estimate in the D-07 block shows (0 0 9) is second-order in sheet breathing).

**Claims affected.** C-02, D-01 to D-03, D-05, D-07, D-09, D-10, D-13.

**What would close it.** The fit table with alternative backgrounds, the structure-factor calculation, a Raman/THz or lattice-dynamics value for the mode and resonant diffraction to separate η from displacement.

## Topic 6: Consistency between the three experiments and the techniques

**What the paper does.** Combines XFEL, synchrotron and all-optical results into one hierarchy (Fig. 4, p. 9 "single self-consistent time frame").

**What standard practice requires.** A common excitation scale and time zero; overlap in time; agreement of quantities measured two ways.

**Assessment.** Gap, with one quantity checked. Checked and consistent: q(0 0 9) = 2.252 Å-1 and q(1/3 1/3 14.5) = 3.83 Å-1 recomputed from the lattice parameters agree with Fig. 1d,e; f = 1/T; Δc/c and Δc agree with Δq. Not consistent or not reconciled: Δq at 0.2 ns (-1.3e-3) exceeds the XFEL maximum (-1.1e-3) and the 50-ps value (-0.75e-3) at the stated "same fluence" (B-07); the superlattice minimum is -0.10 in Fig. 2b/3a and about -0.08 in SI Fig. 7a at 3.7 mJ cm-2 (Q-14); the SHG is at 3.2 and the XRD at 3.7 mJ cm-2; the delay range between 50 ps and 0.1 ns is covered by neither experiment.

**Claims affected.** B-07, B-08, C-06, E-01, G-04, G-06.

**What would close it.** Absorbed fluence per geometry; an overlapping scan; repeated scans at the same condition.

## Topic 7: Statistics, uncertainty and replication

**What the paper does.** One film. Statistical errors from fits for T, τ, φ and for Δq; shaded bands in Figs. 2a, 2d and SI Figs. 4-5; counting-statistics bars in SI Fig. 6b; no error bars on Figs. 2b, 2c, 2e, 3a, SI Fig. 6c.

**What standard practice requires.** Stated number of repeats and samples; uncertainties on every headline quantity, including systematic components; error bars on traces from which timescales are read.

**Assessment.** Gap. The conclusions that depend on small features (the 0.04 oscillation lobe on a -0.07 step; the SHG plateau and its small wiggles, ±0.02; the ΔI/I changes of 0.01 to 0.03 between 3 and 50 ps) cannot be judged without error bars and repeats. No quantity combines systematic and statistical parts (A-04, B-05, D-02).

**Claims affected.** A-04, B-05, C-04, C-06, D-02, D-03, G-05.

**What would close it.** Error bars on all traces and repeat scans on the same and a second film.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Data "available from the corresponding authors upon reasonable request"; no custom code; Methods describe the fitting models (p. 28). The supplementary information was in the PDF and contained everything the main text cites.

**What standard practice requires.** A repository for the data behind the headline figures; a description precise enough to repeat the fit [C-014 for the repository part].

**Assessment.** Gap. Request-only data; the fit description lacks parameters (Topic 5).

**Claims affected.** none directly.

**What would close it.** Deposit the delay traces of Figs. 2 and 3 and SI Figs. 4-7 and the fit table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or precise analysis description | departs | Topic 5, 8 |
| P-3 | Uncertainty on each quantity | departs | A-04, B-05, D-02; Topic 7 |
| P-4 | Uncertainty carried into derived values | departs | B-05, D-02; Topic 7 |
| P-5 | Calibration (time zero, fluence, thickness) | departs | A-04, G-01, G-06; Topic 1, 3 |
| P-6 | Control where effect absent | departs | C-03, E-05; Topic 4 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested by measurement | departs | C-09, D-05, D-07, D-09, E-01, E-02; Topic 3, 5 |
| P-9 | Processing steps described | departs | C-02, D-01, D-03; Topic 5 |
| P-10 | Unprocessed data shown | complies | Fig. 3a shows the raw trace; D-01 |
| P-11 | Robustness to processing choices | departs | C-02, D-02; Topic 5 |
| P-12 | Evidence matches tier-3 claims | departs | F-01, F-03; E-02 |
| P-13 | More than one independent measurement per headline claim | departs | D-13, E-02, F-01 |
| P-14 | Conclusions traceable at same strength | departs | C-03, F-01, F-03 |
| P-15 | Values beyond established limits | complies | no such value found (Vs 6.7 versus 5.88 nm/ps, same order) |
| P-16 | Same value everywhere | departs | B-07; Topic 6 |
| P-17 | Numbers recomputable | complies | B-03, D-02, D-04; Topic 6 |
| P-18 | Figures show what text says | departs | B-07, A-05; Topic 6 |
| P-19 | Separate measurements are separate data | complies | Figs. 2b and 3a are the same trace and labelled as such; others differ |
| P-20 | Independent samples | departs | one film; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7 |
| P-22 | Analysis choices disclosed | departs | Topic 5, 7 |
| P-23 | Scatter fits the measurement | not enough detail to tell | Topic 7 (no error bars on key traces) |
| P-24 | Absorbed fluence and depth profile | departs | A-06, B-04; Topic 3 |
| P-25 | Heating estimate against static dependences | departs | E-01, E-02, C-07; Topic 3 |
| P-26 | XFEL and SR traces on a common scale | departs | B-07, B-08, G-04; Topic 1, 6 |
| P-27 | Time zero and response, sub-IRF timescales | departs | C-01, C-02, G-01, G-02; Topic 1 |
| P-28 | Linear-optics change excluded for SHG | departs | C-03; Topic 4 |
| P-29 | SHG unsaturated; amplitude versus intensity | departs | C-01, C-09, G-05; Topic 4 |
| P-30 | Independent measurement of the mode | departs | D-05, D-13; Topic 5 |
| P-31 | Displacive versus impulsive assignment from phase | departs | D-10; Topic 5 |
| P-32 | Which observable oscillates (ROI at fixed angle) | departs | D-07; Topic 1, 5 |
| P-33 | Fit robustness and spectral resolution | departs | D-02, D-03; Topic 5 |

## Effect on verdicts

No verdict changed. The topic analyses (notably Topics 3 and 5) were carried out with the Phase 3 blocks and are reflected in them.
