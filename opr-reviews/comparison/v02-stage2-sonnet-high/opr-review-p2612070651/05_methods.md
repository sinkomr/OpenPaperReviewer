# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** One epitaxial YbFe2O4 film (about 100 nm) on YSZ(111), grown by reactive RF sputtering at 1150 °C; composition Fe/Yb = 1.94 by XRF; lattice parameters from static synchrotron data; secondary phases (Fe3O4, YbFeO3) and a minority 60°-rotated twin fraction reported in Supp. Note 1; four-lobed rotational-anisotropy SHG fitted with Cm forms (Supp. Note 2, Supp. Fig. 3); temperature dependence of the superlattice in Supp. Fig. 2 (pp. 24-25, 43-46).

**What standard practice requires.** A statement of how thickness, phase purity and domain state were measured, since the transit-time and probe-depth arguments depend on thickness and on the sample being uniform [C-001, for the static state].

**Assessment.** Sound for the static structure: the superlattice, the Cm pattern and the lattice constants are shown and agree with the bulk description in [C-001]. Gap: the method used to measure film thickness is not stated, the fit quality of the SHG pattern is moderate (R² = 0.82 and 0.77 for the two analyzer settings, Supp. Note 2), and the minority twin and secondary-phase fractions are described, but not carried into the interpretation of the time-resolved data.

**Claims affected.** A-01, A-02, A-04, B-03, B-04.

**What would close it.** Thickness by x-ray reflectivity or cross-section imaging, with an uncertainty; the twin fraction in the probed volume; a repeat on a second film.

## Topic 2: Time-resolved x-ray diffraction, calibration and timing

**What the paper does.** XFEL at SACLA, 10 keV, with a 30 Hz alternate-shot pump and an arrival-time monitor that reduces jitter from about 50 fs to about 7 fs rms; synchrotron XRD at PF-AR, 15 keV, with 100-ps pulses and 945 Hz pump; the response is limited by the 30-fs pump at the XFEL; the (0 0 9) shift by θ-2θ scans, the superlattice by region-of-interest intensity at a fixed angle (pp. 25-27).

**What standard practice requires.** A defined time zero common to every experiment being compared, a stated method for finding it, and for the charge-order reflection an energy at or below the absorption edge if valence contrast is to be separated from displacement [C-006, C-013].

**Assessment.** Sound: the arrival-time monitoring is described and the instrument response quoted for the XFEL; the quantities on the two accelerator beamlines agree in sign and order of magnitude for the (0 0 9) shift. Gaps: no definition of time zero for the XFEL, synchrotron and SHG experiments (P-22); the energies used (10 and 15 keV) are far from the Fe K edge at 7.11 keV, so the superlattice intensity is dominated by distortion according to [C-006] and [C-013] and a statement about "charge order alone" needs another argument (P-23); the XFEL and synchrotron records of Δq do not agree at 50 ps to 1 ns (B-07).

**Claims affected.** A-06, B-01, B-02, B-06, B-07, C-01, C-04, F-01, F-07.

**What would close it.** Time-resolved diffraction at and below the Fe K edge; a single reference for time zero in all three experiments; a delay overlap between the XFEL and synchrotron data with the same fluence and geometry.

## Topic 3: Data processing and the oscillation fit

**What the paper does.** Gaussian fits of Δq and intensity; the superlattice trace is a raw ROI intensity; the oscillation is fitted as a background plus a damped sinusoid convolved with a 30-fs Gaussian, with statistical fit errors (p. 27; Fig. 3a-b). The fit gives f = 1.397 THz (period 0.716 ps), a decay time, and a phase of 26.6 ± 4.6°.

**What standard practice requires.** The background form and its parameters (τbg, amplitude, t0), a test of the fitted phase against changes of background and fitting window, and the sampling needed to resolve the period [C-004, C-009].

**Assessment.** Gap: the background parameters and t0 are not given; the phase equals a time offset of about 53 ± 9 fs, which is comparable to the response and to the fast collapse time, so it depends on the model; no robustness test is shown; the (0 0 9) intensity and width channels are sampled at about 1-2 ps spacing (Supp. Fig. 4), which cannot resolve a 0.716 ps period, so the "no oscillation in (0 0 9)" statement is weaker than it reads (D-06, D-07). Sound: the raw trace is shown next to the fit and the FFT shows a single frequency peak.

**Claims affected.** D-01, D-02, D-06, D-07, D-08, D-10.

**What would close it.** The background parameters and t0, a table of phase against fitting choices, and finer sampling of the (0 0 9) channels.

## Topic 4: Fluence, absorption and heating

**What the paper does.** Incident fluences of 3.7 mJ cm^-2 (XRD) and 3.2 mJ cm^-2 (SHG); a linearity check at 150 fs and 15 ps (Supp. Fig. 6); no absorbed fluence, excitation density per Fe site or temperature rise (pp. 25-27, Supp. Note 4).

**What standard practice requires.** An energy-balance estimate of the temperature rise and a comparison of the transient order-parameter change with its static temperature dependence, wherever a slow response is attributed to a non-thermal process (standard practice in the reviewer's judgement; [C-010] was read at abstract level only and does not state it).

**Assessment.** Gap, and the main gap in the paper. My estimate from the film's own static curve (Supp. Fig. 2b) is that ΔI/I = -0.65 at 1 ns corresponds to about +50 K, and an energy-balance bound (Dulong-Petit capacity of 3.4 J cm^-3 K^-1, absorbed fraction not stated) is tens of kelvin or more, so a thermal route for the nanosecond decay and for the lattice expansion is quantitatively plausible and is not excluded by a measurement. Linearity is shown only for the fast amplitudes (ΔI/I about -0.09 at 3.7 mJ cm^-2); the nanosecond response is about 7 times the linear extrapolation, and no synchrotron fluence series exists. Sound: the fast amplitudes are shown to be linear at two delays.

**Claims affected.** B-05, C-05, C-06, E-01, E-03, E-04, E-05, F-02.

**What would close it.** The absorbed fluence with reflectivity and penetration depth, a fluence series at 1 ns, and a plot of transient against static intensity versus temperature.

## Topic 5: SHG as a probe of the polarization

**What the paper does.** Time-resolved SHG in reflection with a 1300 nm probe and 650 nm detection, pump and probe polarized along a (d11 configuration), 100-fs pump, 1 kHz; the signal is interpreted as the in-plane polarization and as a measure of η (pp. 14, 21, 27).

**What standard practice requires.** Separating the pump-induced change of the linear optical response at fundamental and harmonic wavelengths from the change in χ(2), and a tested mapping from intensity to the order parameter; for the material itself, the bulk result in [C-001] relates SHG to the c-axis coherence of the charge order and [C-011] treats SHG as a probe of structure in films.

**Assessment.** Gap: no pump-induced reflectivity or absorption at 650 or 1300 nm; the amplitude of SHG (-0.26 to -0.35, saturating) differs from XRD (about -0.09, linear) by about 3.8 times in initial slope, which the paper attributes to the same η without a calibration; the paper's assumption that in-plane d11 SHG is insensitive to interlayer randomization is in tension with [C-001], where SHG falls when stacking randomizes. Sound: the polarization configuration is well defined by Cm symmetry and the SHG response has a clear fast component followed by a plateau, in line with the bulk LuFe2O4 report [C-002].

**Claims affected.** C-03, C-04, C-06, C-07, E-07, E-08, D-09.

**What would close it.** Pump-induced reflectivity at both wavelengths, SHG at a second probe wavelength, and a c-axis SHG measurement on this film.

## Topic 6: Consistency between techniques

**What the paper does.** Three experiments (XFEL XRD, synchrotron XRD, SHG) at different sites, spot sizes and pump geometries, with the same nominal pump energy, are combined into one timeline from 30 fs to 100 ns (Figs. 2, 3; Supp. Figs. 4-7).

**What standard practice requires.** The same excitation conditions, or a stated mapping between them, when amplitudes and times from different measurements are compared [C-006].

**Assessment.** Gap. (i) The XFEL record of Δq falls from -1.1e-3 Å^-1 at 15 ps to about -0.75e-3 at 50 ps, whereas the synchrotron record reaches -1.3e-3 by about 0.2 ns and is -1.15e-3 at 1 ns, so the lattice response has no maximum at 15 ps on the synchrotron record; the separation of the lattice and charge-order maxima is then 2.5 to 5, not "more than an order of magnitude" (B-07). (ii) The SHG and XRD amplitudes differ by about 3.8 times. (iii) The 6.7 nm/ps transit velocity differs by 13% from the 5.88 nm/ps taken from bulk LuFe2O4 (B-04) and is described as agreeing well. Sound: the arithmetic of the derived quantities (Δc/c = 4.9e-4 from Δq = -1.1e-3 Å^-1, the period-to-frequency conversion, and the Supp. Fig. 6 linear scaling) reproduces.

**Claims affected.** B-04, B-07, C-04, E-04, F-02, F-07.

**What would close it.** A synchrotron and XFEL measurement at the same fluence and geometry over an overlapping delay window, with uncertainties on each point.

## Topic 7: Statistics and replication

**What the paper does.** One film; fit uncertainties are statistical; shaded bands are given only for Δq; the number of scans and the averaging per point are not stated; two XFEL scans at the nominal 3.7 mJ cm^-2 (Fig. 2b and Supp. Fig. 7a) differ by about 20-25% in the depth of the first dip (pp. 27-28; Supp. Figs. 4, 5, 7).

**What standard practice requires.** The number of independent samples, scans and shots, what counts as one, the error bars of every headline trace, and a statement of which scan is shown and why.

**Assessment.** Gap: no error bars on the superlattice (Fig. 2b, 2e) and SHG (Fig. 2c) traces, no replicate across films, and the 20-25% scan-to-scan spread is a measure of reproducibility that the text does not discuss, and it limits any comparison of amplitudes at the 20% level (the SHG to XRD ratio of about 3.8 is well above it). Sound: where uncertainties are given they are defined, and the 2.5% per-point error of the (0 0 9) intensity is stated in Supp. Note 3.

**Claims affected.** C-01, C-04, D-01, D-06, E-01, E-02.

**What would close it.** Error bars on all headline traces, the number of scans per point, and a second film.

## Topic 8: Data availability and supplementary material

**What the paper does.** Data on reasonable request to the corresponding authors; no custom code; analysis with standard curve-fitting functions in commercial software; the supplement (Notes 1-4, Supp. Figs. 1-7) is in the same PDF, and everything the text points to is present (p. 28).

**What standard practice requires.** Data behind the headline figures with an identifier, or the processed traces, and enough analysis detail to repeat the fits.

**Assessment.** Gap: no deposited data, and the fits cannot be repeated without τbg, A and t0. Sound: the supplement is complete as referenced.

**Claims affected.** D-01, D-08 (indirectly all claims that rest on the fits).

**What would close it.** Deposit the traces of Figs. 2-3 and Supp. Figs. 4-7 with the fit script and parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | D-01; Topic 3 |
| P-3 | Uncertainties on headline numbers | departs | B-02, E-02; Topics 3, 7 |
| P-4 | Uncertainty carried into derived values | departs | B-04, D-01; Topics 3, 6 |
| P-5 | Calibrations described | departs | A-06, F-07; Topics 2, 4 |
| P-6 | Control where effect should be absent | departs | D-06, D-07, C-05; Topics 3, 4 |
| P-7 | Ordinary alternatives tested | departs | E-04, C-03, D-04; Topics 4, 5 |
| P-8 | Processing steps described | departs | D-01; Topic 3 |
| P-9 | Raw next to processed data | complies | C-01, D-01; Topic 3 |
| P-10 | Robustness to fit choices | not enough detail to tell | D-01, D-10; Topic 3 |
| P-11 | Tier-3 evidence strong enough | departs | D-04, D-07, E-05, E-06, E-07, E-08 |
| P-12 | More than one independent measurement | departs | C-01 (met), E-05, E-07, E-08; Topic 6 |
| P-13 | Conclusions match results | departs | F-01, F-03, E-08 |
| P-14 | Values beyond limits discussed | complies | B-04, D-04 |
| P-15 | Same value everywhere | departs | B-07, C-04; Topic 6 |
| P-16 | Derived numbers recomputable | complies | B-05, D-01; Topic 6 |
| P-17 | Figures show what the text says | departs | B-07, C-04; Topic 7 |
| P-18 | Separate panels show different data | complies | C-05; Topic 7 |
| P-19 | Number of samples and scans stated | departs | Topic 7 |
| P-20 | Selection choices disclosed | departs | C-05; Topic 7 |
| P-21 | Scatter against noise | not enough detail to tell | B-01, E-01; Topic 7 |
| P-22 | Common time zero | departs | C-01, F-07; Topic 2 |
| P-23 | Valence versus displacement | departs | C-04, D-09; Topic 2 |
| P-24 | Transit time and heating | departs | B-03, B-04, E-04; Topic 4 |
| P-25 | Phase and symmetry of the mechanism | departs | D-05, D-08, D-10; Topic 3 |
| P-26 | Mode tied to independent spectrum and structure factors | departs | D-04, D-07; Topic 3 |
| P-27 | SHG change separated from optical changes | departs | C-03, C-04; Topic 5 |

## Effect on verdicts

No verdict changed. The methods review confirmed each Phase 3 verdict and added no new claim.
