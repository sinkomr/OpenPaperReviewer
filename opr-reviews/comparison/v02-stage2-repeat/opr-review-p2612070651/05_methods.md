# Phase 5: Methods deep-dive

Eight topics. Sources are cited by the citation ids of the references opened in this run (C-001 ref. 22, C-002 ref. 25, C-003 ref. 8, C-004 ref. 48, C-005 ref. 42, C-007 ref. 47).

## Topic 1: Time-resolved X-ray diffraction at XFEL and synchrotron

**What the paper does.** XFEL (SACLA BL3, 10 keV, 30-fs pump, 30 Hz on/off alternate shots, residual timing ~7 fs rms; p. 25-26) and synchrotron (PF-AR NW14A, 15 keV, ~100-ps pulses, 945 Hz, EIGER2 double-gating; p. 26). (0 0 9) by θ-2θ or rocking scans with Gaussian fits; the superlattice at the XFEL by a fixed-angle ROI intensity with no profile fit (p. 27). Fluence quoted as 3.7 mJ cm^-2 at both facilities.

**What standard practice requires.** Normalisation to incident intensity, measured pump absorptance, a calibrated time zero, an independent check that signals on the two sources agree where they overlap, and a profile fit or an angular scan to exclude peak shifts or broadening from intensity changes. The time-resolved XFEL community's standard is to give the sampling and the number of averaged scans.

**Assessment.** Sound in the instrumental description and the timing (jitter-corrected to ~7 fs; an on/off interleaved design that cancels slow drifts). Gaps: no stated normalisation, shot rejection or scans averaged; the superlattice at the XFEL is a single fixed-angle ROI, so a change of peak position or width would appear as an intensity change (SR shows a position shift ≲ 2e-3 Å^-1 against a peak width of about 0.1 Å^-1, so this is minor); the XFEL and SR amplitudes of Δq are not on a demonstrated common scale and disagree at 50-200 ps (B-05); pump incidence (1° vs 15°) and polarization differ between facilities, which changes absorbed fluence.

**Claims affected.** B-01, B-02, B-05, C-02, E-02, E-03, E-04.

**What would close it.** Overlapping delay windows (20-200 ps) on both sources with a common absorbed-fluence calibration; scans averaged and the normalisation stated.

## Topic 2: Time-resolved SHG

**What the paper does.** 800-nm pump (100 fs), ~1300-nm probe from an OPA, 650-nm SH detected with a PMT after a filter and grating; pump and probe ∥ a (d11); 3.2 mJ cm^-2 (p. 27). Fluence dependence in SI Fig. 6c (no per-point uncertainties); SHG measured to 50 ps only. Ref. [22] used the same scheme in bulk LuFe2O4 and fitted τ1 ≈ 0.12 ps [C-001].

**What standard practice requires.** Relating the SHG signal to the order of interest by symmetry and by a calculation, controlling pump-induced changes of absorption and reflectivity at the fundamental and SH wavelengths, measuring the probed depth, and giving error bars.

**Assessment.** Gap. The scheme is the one previously published on a related compound [C-001]. For this film: no probe-wavelength reflectivity or absorption pump-probe, no amplitude-level comparison with the superlattice, no uncertainties on SI Fig. 6c, no data after 50 ps; fluence saturation above ~3 mJ cm^-2 shows that the SHG response is not simply tied to the X-ray response. The ΔI/I values are intensities (|χ(2)|²); amplitude changes are smaller (≈ 13% for ΔI/I = -0.26).

**Claims affected.** C-01, C-03, C-04, C-05, C-06, E-05, F-03, F-04, F-05.

**What would close it.** Probe-wavelength linear pump-probe, SHG at the same fluences as the X-ray work with error bars, SHG to 1 ns, and an ac-plane (c-component) SHG series.

## Topic 3: Sample growth and static characterization

**What the paper does.** One ~100-nm film grown by reactive sputtering on YSZ(111) (p. 24; SI Note 1): Fe/Yb = 1.94 (XRF); (0 0 3n) reflections, azimuthal scan with three 120°-spaced peaks locked to YSZ plus weak 60°-offset peaks (minority twin); minor Fe3O4 and YbFeO3 phases; superlattice reflections at half-integer L, temperature dependence 80-390 K (SI Fig. 2b); SHG polarimetry (SI Fig. 3). Lattice parameters from a least-squares fit to several reflections.

**What standard practice requires.** Phase purity, twin fraction and charge-order correlation length quantified, and an optical spectrum of the film.

**Assessment.** Largely sound for a time-resolved paper; the film is polar-SHG-active, charge ordered and epitaxial. Gaps: the Cm assignment from SHG patterns is not discriminated from a three-fold in-plane tensor (A-01); fractions of secondary phases and twin domains are not quantified; the charge-order correlation length (peak width) is not given for the film.

**Claims affected.** A-01, A-02, F-07.

**What would close it.** Analyzer-free SHG polarimetry, quantified twin and impurity fractions, and the charge-order peak width.

## Topic 4: Pump characterization, heating and base temperature

**What the paper does.** 1.55-eV excitation at 3.7 mJ cm^-2 (X-ray) and 3.2 mJ cm^-2 (SHG); a statement that the film is in the "linear-response regime" because X-ray amplitudes are linear in fluence (SI Note 4); all measurements at "room temperature".

**What standard practice requires.** Absorbed energy density from measured reflectivity and absorption depth; a temperature estimate; comparison with the static response to temperature; heat accumulation checked for 945 Hz and 1 kHz repetition; a base-temperature dependence where a thermal alternative is possible (P-23).

**Assessment.** Gap, and the gap affects the main interpretation. From the paper's own numbers (E-04) the deposited energy would heat the film by ~30-80 K, comparable to the ~55 K that reproduces the 1-ns superlattice suppression in the static curve (SI Fig. 2b). Linearity of X-ray amplitudes at 150 fs and 15 ps does not test heating at 1 ns. Heat accumulation at the repetition rates is not discussed (mean power at 945 Hz is about 3.5 W cm^-2, probably small, but unstated).

**Claims affected.** A-03, A-04, E-04, E-05, F-05.

**What would close it.** Pump reflectivity and absorption of the film at 1.55 eV, a heat-flow estimate, 1-ns ΔI/I versus fluence, and the same pump from a 100-140 K base temperature.

## Topic 5: Oscillation analysis and processing

**What the paper does.** Trace fitted with A_bg[1 - exp(-t/τ_bg)] + const. plus a damped cosine, convolved with a 30-fs Gaussian; the residual after subtracting the background is Fourier transformed (Fig. 3a,b). Statistical errors from least squares (p. 27-28). SI Fig. 7 gives traces at three fluences.

**What standard practice requires.** All fit parameters and fit residuals reported; sensitivity of f, τ, φ to the background model and window; a Fourier transform with a stated window; independent phonon data for the assignment [C-007 for the cosine-phase criterion].

**Assessment.** Gap. The oscillation is visible and persists across fluences (D-01); the background parameters (including τ_bg, on which the "~100 fs" rests), the fit window and the robustness of φ and f are not given; the FFT has about 0.3-THz resolution and side features at 60% of the main peak (D-02); the phase is meaningful only relative to a stated t = 0.

**Claims affected.** C-02, D-01, D-02, D-07, D-08.

**What would close it.** The full fit parameter table with covariance, fits with other background forms, and a fit-residual and noise-floor spectrum.

## Topic 6: Statistics, uncertainty and scatter

**What the paper does.** Uncertainties shown as shaded bands (propagated 1σ of the Gaussian fits) in Figs. 2a,d,e and SI Figs. 4-5; error bars in SI Fig. 6a (fit) and 6b (counting); none on SI Fig. 6c or Fig. 2c; SI p. 9 quotes per-point uncertainties of "~2-3%" for the (0 0 9) intensity.

**What standard practice requires.** An uncertainty on each headline quantity and number of scans and samples; scatter consistent with the quoted uncertainties (P-22).

**Assessment.** Gap. In Fig. 2a and SI Fig. 4 the plotted points scatter about ten times less than the stated bands (≈ 0.03e-3 Å^-1 against ±0.2e-3 for Δq; ±0.003 against ±0.025 for intensity); this can arise if the bands include a common-mode component, but no explanation is given and no replicates are described. One film; the number of independent datasets is unstated; the two 3.7 mJ cm^-2 superlattice traces differ in dip depth (-0.095 vs -0.08).

**Claims affected.** B-01, D-05, D-06, C-04.

**What would close it.** The origin of the quoted bands explained, replicate scans, and error bars on every plotted trace.

## Topic 7: Consistency between techniques

**What the paper does.** Compares XFEL, SR and SHG on common figures and a common narrative.

**What standard practice requires.** Quantities that should agree (the same Δq amplitude and ΔI/I at overlapping delays; SHG and X-ray η-sensitive amplitudes) checked and the differences explained.

**Assessment.** Gap. Three inconsistencies: (i) XFEL Δq at 50 ps is -0.73e-3 Å^-1, SR Δq at ~0.2 ns is -1.3e-3; (ii) SHG falls by 0.25-0.35 (intensity) at fast times, the superlattice by 0.09, at comparable fluence; (iii) "within our ~100-fs instrument response" (p. 9) versus the 30-fs XFEL IRF (Fig. 2 caption). On the positive side, ΔI/I at 50 ps (XFEL, -0.16) joins smoothly onto the SR trace at 0.1-0.2 ns (-0.3), and the linear fluence scaling of the XFEL superlattice response (SI Fig. 6b: -0.024 per mJ cm^-2, so ≈ -0.089 at 3.7) matches Fig. 2b (≈ -0.09 at the first minimum).

**Claims affected.** B-05, C-02, C-03, E-03, E-04, F-05.

**What would close it.** An explicit overlay and amplitude calibration.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Supplementary Information with Notes 1-4 and Figs. 1-7 is included and provides the supporting detail; data "available from the corresponding authors upon reasonable request"; no custom code, standard fitting software (p. 28).

**What standard practice requires.** A repository for the data behind the main figures or a stated reason, and a precise description of the analysis [Wilkinson et al. and Munafò et al. in the core cards; benchmarks not opened in this run].

**Assessment.** Gap for data (on request only); the supplementary material is substantial and unusually informative (every channel of both reflections, fluence series). The fit model is described, its parameter values are not.

**Claims affected.** All quantitative claims (checkability).

**What would close it.** Deposit the time-resolved traces and fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Code or analysis detail | not enough detail to tell | Topics 5, 8 |
| P-3 | Uncertainty on headline quantities | departs | C-02, C-06, D-01; Topic 6 |
| P-4 | Uncertainty carried forward | departs | B-03, B-04; Topic 6 |
| P-5 | Calibration (time zero, fluence) | departs | A-03, C-01; Topics 1, 4 |
| P-6 | Control comparison | departs | A-02, A-04; Topic 4 |
| P-7 | Alternatives tested | departs | C-03, C-04, D-04, D-05, E-04, E-05 |
| P-8 | Every processing step described | departs | C-02, D-01; Topic 5 |
| P-9 | Unprocessed data shown | not enough detail to tell | D-01; Topic 5 |
| P-10 | Robustness to processing choices | departs | C-02, D-01, D-02; Topic 5 |
| P-11 | Evidence in proportion for tier-3 | departs | C-04, D-08, E-04, E-05, F-03 to F-06 |
| P-12 | Independent lines of evidence | departs | A-04, F-05, F-06 |
| P-13 | Conclusions matched to results | departs | F-03, F-04, F-05, F-06 |
| P-14 | Values beyond established limits | complies | B-03 |
| P-15 | Same quantity, same value | departs | B-05, E-03; Topic 7 |
| P-16 | Derived numbers recomputed | complies | B-03, B-04, D-03 |
| P-17 | Figures show what the text says | departs | B-05, D-02, E-03 |
| P-18 | Separate measurements, separate data | complies | B-05 (Fig. 2b vs SI Fig. 7a differ in noise and dip depth) |
| P-19 | Sample and scan numbers | departs | C-06; Topic 6 |
| P-20 | Effect sizes with uncertainties | departs | C-02; Topic 6 |
| P-21 | Analysis choices disclosed | departs | Topic 5 |
| P-22 | Scatter matches stated uncertainty | departs | B-01, D-05; Topic 6 |
| P-23 | Heating and static T dependence | departs | A-04, E-04; Topic 4 |
| P-24 | Structure-factor sensitivity, charge vs displacement | departs | C-02, D-04, D-05, D-06 |
| P-25 | Excitation depth, sound velocity for film | departs | B-02, B-04 |
| P-26 | Phonon assignment and fit robustness | departs | D-01, D-02, D-04, D-08 |
| P-27 | Cosine-phase criterion applied properly | not enough detail to tell | D-07, D-08 |
| P-28 | SHG sensitivity, depth, symmetry | departs | A-01, C-03, C-04 |
| P-29 | SHG insensitive to inter-layer decorrelation? | departs | C-04, E-05; ref. [25] C-002 |

## Effect on verdicts

No verdict changed. (The topic findings were applied while the Phase 3 blocks were written; the cross-technique inconsistencies in Topic 7 are the basis of B-05 and E-03.)
