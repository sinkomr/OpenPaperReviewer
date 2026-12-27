# Phase 5: Methods deep-dive

## Topic 1: THz emission set-up and detection

**What the paper does.** Transmission geometry; 800-nm, 35-fs, 1-kHz pulses at normal incidence and 0.25 mJ/cm2 (one fluence); split-coil magnet cryostat, 10-300 K, up to 7 T along x; off-axis parabolic mirrors; electro-optic sampling in 2-mm (110) ZnTe; a high-resistivity Si wafer blocks the pump; wire-grid polarizers select Ex or Ey; piezoelectric rotation stage for azimuthal scans (p. 1-2). Bandwidth about 0.1-2.5 THz, limited by detection (Fig. 1d).

**What standard practice requires.** The authors' own companion study of the same set-up ([32], C-001) gives the pump beam diameter (11 mm) and refers to a supplementary figure for the beam path; single-film THz-emission studies normally state spot size, fluence dependence and the detector's polarization response, especially when two orthogonal components (Ex and Ey) are compared in size, as the azimuthal analysis does (P-5).

**Assessment.** Gap. Sound: the geometry, laser, detection scheme and temperature/field ranges are clearly given and match the companion study; fields and temperatures are stated for each figure. Missing: pump spot size, the response of (110) ZnTe to horizontal versus vertical THz polarization (which affects the relative size of Ex and Ey in Fig. 3), absolute THz field (all in a.u.), fluence dependence, heating, and how the sample was flipped (Q-1).

**Claims affected.** B-06, C-05, E-01, E-03, E-06.

**What would close it.** Spot size and fluence series; a calibration of the detection response for both polarization components; the flipping procedure.

## Topic 2: Symmetry analysis (field-odd/even decomposition, flip and polarization tests)

**What the paper does.** Raw Ey(t, B) is split into field-odd and field-even parts by pairing opposite field-sweep branches (p. 3); pump polarization (LP angle, LCP, RCP) is varied at 7 T (Fig. 1e); field and film side are reversed (Fig. 1f); the sample is rotated at 0 T and 7 T (Fig. 3).

**What standard practice requires.** For single-film thermoelectric THz emitters the four-configuration test (sample flip, pump-direction reversal) and a thickness series are the standard route to separating ANE from demagnetization and AHE emission ([35], C-003).

**Assessment.** Gap. Sound: the odd/even decomposition is correct for hysteretic data (opposite branches are paired), the field-even part is shown and found to be nearly zero in the easy-plane configuration, and the flip test excludes interfacial and AHE-type emission (B-06). Gaps: the pump-direction reversal and a thickness series, which would separate bulk ANE from demagnetization dipole radiation; no fluence series; the 0-T and temperature data are not odd/even separated.

**Claims affected.** B-04, B-06, B-07, C-05, E-01, F-02.

**What would close it.** Pump-direction reversal; thickness (15-60 nm) and fluence series; opposite-field pairs at each angle and temperature.

## Topic 3: Sample preparation and characterization

**What the paper does.** One 30-nm epitaxial Mn3-xGa (x = 0.14) film on MgO(110), sputtered, capped with MgO(2 nm)/W(1 nm); composition by ICP; room-temperature theta-2theta XRD (Fig. 1b) (p. 1-2).

**What standard practice requires.** Epitaxial-film studies of anisotropic magnets add in-plane XRD and a rocking curve, a magnetization loop, resistivity and, where order is claimed, a direct probe of the magnetic structure; composition is the control parameter in Mn3-xGa ([43], C-002, [27], C-010).

**Assessment.** Gap. Sound: the growth, substrate, composition method and capping are specified, and the XRD peak assigned (02-20) is in the expected position for hexagonal Mn3Ga (07_verification.md). Missing: in-plane epitaxy and variant structure, phase purity against the tetragonal phase, any magnetization or transport data on the film, thickness calibration, and the composition uncertainty. The film is more Mn-rich than any sample in [43], whose Mn-rich end shows low-temperature instabilities, and the paper's own interpretation of the 190 K kink involves a reorientation of that kind.

**Claims affected.** A-01, A-02, A-03, A-05, D-02, F-06.

**What would close it.** In-plane phi scan, rocking curve, M(H) and M(T), resistivity of the film.

## Topic 4: Controls and alternative mechanisms

**What the paper does.** A bare MgO substrate at 7 T (Fig. 1c); zero-field emission to exclude the ordinary Nernst effect for that signal; pump-polarization scans; film/substrate flip; the field-even part (Fig. 2c-d).

**What standard practice requires.** A non-magnetic reference film of the same type, since non-magnetic metal films emit field-odd THz at 10 K and 7 T ([32], C-001, same set-up); a quantitative estimate of dipole radiation from demagnetization; measurement of the net moment ([35], C-003; [28], C-006).

**Assessment.** Gap. Sound: the bare-substrate control, zero-field argument and flip test are clearly presented and well chosen for their purposes (B-02, B-06, C-01). Gap: the main alternatives with the same symmetries at 7 T (ordinary photo-Nernst, dipole radiation from the locked moment, a crystal-locked non-magnetic term of size comparable to the magnetic one in one orientation) are argued against rather than measured.

**Claims affected.** C-02, C-05, D-03, D-05, E-06.

**What would close it.** A non-magnetic reference film (Pt or W of similar thickness on MgO(110)) measured in both orientations; film magnetization; amplitude estimates.

## Topic 5: Data processing

**What the paper does.** Odd/even pairing; FFT of the waveforms (Fig. 1d); "peak amplitude" in Figs. 2-3 and "peak-to-peak amplitude" in Fig. 4; sinusoidal fits in Fig. 3a; offset |cos φ| and cos 2φ reference curves in Fig. 3b (no parameters).

**What standard practice requires.** The time point or window defining a "peak amplitude" and the fit procedure are stated, and the raw traces behind a hysteresis loop or angular scan are available (P-8, P-9, P-10).

**Assessment.** Gap. Sound: the processing is minimal and every step named is standard. Gap: the time point defining "peak amplitude" is not stated (the Fig. 2 caption marks 0 and 0.8 ps for the two configurations, but the Fig. 3b minima cannot be reconciled with Fig. 2d without knowing it, E-03), the fit parameters and uncertainties of Fig. 3a are not given, no window or apodization for the FFT is stated, and the 300-K and hard-axis amplitudes include field-even components that are not removed.

**Claims affected.** D-01, E-01, E-03, F-01, F-05.

**What would close it.** Stated peak time or window; fit parameters; odd/even separation at all angles and temperatures.

## Topic 6: Statistics and replication

**What the paper does.** One film; one fluence; single sweeps and scans; no error bars or repeat measurements; values given as "about" (p. 3-4).

**What standard practice requires.** The number of independent films or runs and some indication of scatter for any quantity the conclusions depend on (P-18, P-19, P-21).

**Assessment.** Gap. Sound: the data points in Figs. 2c and 3 form smooth, densely sampled curves with little visible scatter, which indicates good signal-to-noise within a run. Gap: reproducibility across films, compositions or runs, and uncertainty on the 0.4-T coercive field, 34 percent remanence, 24 and 16 percent retention and the 190-K breakpoint, cannot be assessed.

**Claims affected.** D-01, F-01, F-05, E-01.

**What would close it.** A second film (another thickness and composition), repeated sweeps, and error bars or fit uncertainties.

## Topic 7: Consistency between figures and with other techniques

**What the paper does.** Quantities recur across Figs. 1c, 1f, 2c, 4a and 4b; the THz signal is described qualitatively against dc anomalous transport "of Mn3X" but no dc measurement of the film is shown.

**What standard practice requires.** Recompute derived numbers, make panels agree, and compare the THz amplitude with the dc coefficient on the same sample (P-14, P-15, P-26).

**Assessment.** Gap (in part). Sound: Fig. 4a and 4b agree (peak-to-peak 8.9 at 10 K; 24 and 16 percent recomputed), the 0-T amplitude in Fig. 1c agrees with the remanence in Fig. 2c, and the Fig. 2c amplitude at 7 T (about 4.5) is consistent with the larger lobe of the Fig. 1f/4a waveforms. Gap: Fig. 3b's minima do not match what Fig. 2d plus the paper's own sign argument would give (E-03; 07_verification.md); there is no cross-check with dc anomalous Hall or Nernst data.

**Claims affected.** E-03, D-01, C-03, F-04.

**What would close it.** Stating the time point; dc anomalous Hall and Nernst on the same film.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "The data that support the findings of this study are available from the corresponding authors upon reasonable request"; no code statement; no supplementary material referred to.

**What standard practice requires.** Deposited data for the main figures, or a stated reason for not sharing (P-1, P-2).

**Assessment.** Gap. Data on request only; the analysis (odd/even pairing, peak picking, fits) is short but incompletely specified.

**Claims affected.** all quantitative claims (reproducibility).

**What would close it.** A repository deposit of the time-domain waveforms for Figs. 1-4 with the field and angle sequence.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | departs | Topic 5; claims D-01, E-03 |
| P-3 | Uncertainty on reported quantities | departs | Topic 6; claims D-01, F-01, F-05 |
| P-4 | Uncertainty carried into derived values | departs | Topic 6; claim F-01 |
| P-5 | Calibration described | departs | Topic 1; claims B-02, E-01 |
| P-6 | Comparison where effect should be absent | complies | Topic 4; claims B-02, C-01 |
| P-7 | Alternatives tested by measurement | departs | Topic 4; claims C-02, C-05, D-05, E-06 |
| P-8 | Processing steps described | departs | Topic 5; claims D-01, E-01 |
| P-9 | Unprocessed data shown | departs | Topic 5; claims E-01, F-01 |
| P-10 | Robustness to processing choices | not enough detail to tell | Topic 5; claim F-05 |
| P-11 | Evidence proportionate to claim size | departs | Topic 4; claims C-05, E-06, G-03 |
| P-12 | Independent lines of evidence | departs | Topics 2, 4; claims C-05, E-06, D-05 |
| P-13 | Conclusions matched to results | departs | claims E-07, G-02, G-03 |
| P-14 | Same quantity, same value | complies | Topic 7; claims D-01, F-01 |
| P-15 | Numbers recomputable | departs | Topic 7; claim E-03 |
| P-16 | Figures show what text says | departs | Topic 7; claim E-03 |
| P-17 | Separate measurements show separate data | complies | claims B-03, B-06 (Figs. 1c, 1e, 1f differ) |
| P-18 | Number of independent samples | departs | Topic 6; claim B-01 |
| P-19 | Effect sizes with uncertainties | departs | Topic 6; claims D-01, F-01 |
| P-20 | Analysis choices disclosed | departs | Topic 5; claim E-01 |
| P-21 | Scatter fits the measurement | not enough detail to tell | Topic 6; claims E-01, E-02 |
| P-22 | Separation of ANE from other mechanisms by full symmetry set | departs | Topic 2; claims B-06, B-07, C-05 |
| P-23 | Thickness versus penetration depth; gradient estimated | departs | Topic 2; claim B-07 |
| P-24 | Ordinary (Lorentz) photo-Nernst bounded | departs | Topic 4; claims D-03, D-05 |
| P-25 | Magnetic and structural state of the film characterized | departs | Topic 3; claims A-02, A-03, A-05, F-06 |
| P-26 | Absolute amplitude compared with dc ANE | departs | Topic 7; claims C-03, F-04 |

## Effect on verdicts

No verdict changed.
