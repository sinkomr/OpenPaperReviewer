# Phase 5: Methods deep-dive

## Topic 1: The anharmonic baseline, the step on which every Raman anomaly depends

**What the paper does.** Every phonon anomaly, in CrPS4 (Figs. 2, 3, S5, S6, Table 1) and in In2Se3 (Figs. 7, 8), is defined as a departure of the data from a curve said to be Eq. 1 or Eq. 2 (p. 5). The paper does not define ω in the exponent, list any fitted parameter, or state the temperature range fitted.

**What standard practice requires.** The decay channel of the Klemens-Balkanski form is fixed by the mode (two phonons of half its energy); parameters and the fit window are reported; the baseline is fixed independently of the region in which the anomaly is then read (P-22; benchmark [C-001], record confirmed, text not opened, so this is unverified judgement). Instrument contributions to quoted quantities are stated [C-010].

**Assessment.** Gap. The digitised curves are reproduced by Eq. 1 only with a free frequency in the exponent: about 1360 cm⁻¹ for B1 (84.8 cm⁻¹), 800 cm⁻¹ for B3 (155 cm⁻¹), 567 cm⁻¹ for A8 (407 cm⁻¹) and 546 cm⁻¹ for A9 (519 cm⁻¹). The linewidth curves do not have the one-parameter form of Eq. 2 (plotted Γ(290 K)/Γ(5 K) of 2.5, 2.8 and 2.7 for B1, A8, A9 against 9.5, 2.15 and 1.76 from Eq. 2). The baselines are therefore empirical saturating curves. This matters least where the anomaly is large and has the wrong sign for anharmonicity (B1, B3 soften on cooling; A3 shifts by 4 cm⁻¹), and most where the anomaly is 0.1-0.3 cm⁻¹ (B4, A4, B5, A10, all linewidths, and all of the In2Se3 results). In the heterostructure the control and the test sample were given baselines of different shape, and the reported effect is the difference between the baselines (E-04, E-05).

**Claims affected.** B-01, B-02, B-03, B-05, B-07, E-03, E-04, E-05, E-06, E-07.

**What would close it.** Fit parameters and windows for every curve; fits with ω fixed at the mode frequency, with and without a four-phonon term; anomalies re-derived against those; for the heterostructure, one function and window for both samples and a plot of the difference.

## Topic 2: Raman linewidths against instrumental resolution

**What the paper does.** FWHM values from Lorentzian fits are plotted down to 0.56 cm⁻¹ (B1), 0.65 cm⁻¹ (B4) and 0.75 cm⁻¹ (B3) (Fig. 3); the stated resolution of the HR-800 configuration is "~1 cm-1" (p. 3). The resolution of the second spectrometer, used for the heterostructure, is not stated.

**What standard practice requires.** Widths comparable to the instrument function are obtained by deconvolution (a Voigt fit with the instrumental width fixed), and the instrument function is measured (P-23; unverified judgement, with [C-010] for the general requirement to state instrumental contributions).

**Assessment.** Gap. Either the resolution is better than stated or the widths below 1 cm⁻¹ are instrument-limited; in both cases the temperature dependence of sub-wavenumber widths cannot be interpreted as plotted. Widths well above the resolution (A8, A9, the 90 cm⁻¹ In2Se3 mode) are not affected.

**Claims affected.** B-07, E-05.

**What would close it.** The measured instrument function for each spectrometer and Voigt-deconvolved widths.

## Topic 3: Temperature sampling, thermometry and the definition of T*

**What the paper does.** Raman points are 20 K apart above 120 K and 10 K apart between 40 and 120 K; photocurrent has 12 temperatures with none between 100 and 150 K; the Huang-Rhys plot has none between 140 and 170 K. T* is drawn at 120 K (Fig. 2), about 133 K (Fig. 4a), 150 K (Fig. 4b), 140 K (Fig. 5f) and 110 K (Fig. 8), and described as "~120 K", "~130 K" and "120-140 K" in the text. The Raman laser power is 3-4 mW at 632.8 nm, above the band gap; the photoconductivity uses 2 mW; the heterostructure power is not given.

**What standard practice requires.** An onset temperature is quoted with an uncertainty set by the sampling and the criterion (P-3) and the same quantity has one value throughout (P-15).

**Assessment.** Gap, partly mitigated. The paper's own data limit laser heating in the bulk-crystal Raman run: the TN anomalies of A3, A8 and A9 appear at a nominal 35-45 K (Fig. 2), so the offset is at most a few kelvin at low temperature. That is a sound internal check, though the paper does not point it out. It does not carry over to the heterostructure or to the PL, where the set-up is not described. The spread of T* over 110-150 K across probes means the evidence is for changes in a range, not at a temperature.

**Claims affected.** B-03, C-05, D-02, F-01.

**What would close it.** Onsets with uncertainties from 5 K sampling, one thermometer and one crystal across probes, and the laser power for every optical measurement.

## Topic 4: Magnetometry and the Curie-Weiss analysis

**What the paper does.** Zero-field-cooled M(T) at 100 Oe and at 2 T with H ⊥ c; χ = M/H in emu/(g Oe); a "Linear fit" to 1/χ in the insets of Figs. 1f and S3.

**What standard practice requires.** The fit range, C, θ and μeff are reported; μeff is compared with the ion's value; a temperature-independent term and the holder background are considered (P-25; unverified judgement).

**Assessment.** Gap. None of the parameters is reported. The slope read from the inset gives μeff ≈ 0.94 μB per Cr against 3.87 μB for S = 3/2, a factor of about 17 in the Curie constant, which suggests an error of normalisation or units in the plotted χ; the paper is silent on it. The position of the TN cusp is unaffected. The onset of the Curie-Weiss departure is not a robust marker of a characteristic temperature.

**Claims affected.** C-01, F-01.

**What would close it.** The fit parameters for several fit ranges, χ in molar units with the sample mass, and χT against T.

## Topic 5: Transport and photoconductivity

**What the paper does.** Four-probe resistance on cooling at 0.1 μA along b (Fig. 4a); two-probe I-V with and without 632.8 nm light at 12 temperatures (Fig. S7), from which the current at −10 V is taken (Fig. 4b).

**What standard practice requires.** Geometry and resistivity, contact characterisation, I-V linearity, more than one sample and thermal cycle, and a check that the signal is within the instruments' range (P-27; benchmark for the expected behaviour of CrPS4 [C-002]).

**Assessment.** Gap. No dimensions, contact material or second run is given. The resistance rises by a factor of 5.4 between 270 and 40 K and by 3.4 between 270 and 150 K (an effective activation energy of 0.036 eV), where the cited bulk value of 0.166 eV [C-002], fitted between 175 and 300 K, would give a factor of about 300 over the same interval; the dark two-probe current changes by a factor of 4 between 300 and 5 K. Conduction is therefore not ordinary activated bulk transport, and what the plateau near 130 K and the saturation below 40 K reflect is open. The photocurrent is reported consistently between Fig. 4b and Fig. S7, which is a point in its favour, but its temperature grid is too coarse to locate a feature.

**Claims affected.** C-03, C-04, C-05, C-06.

**What would close it.** A second crystal with stated geometry, warming and cooling curves, low-temperature I-V curves, and photocurrent every 5-10 K.

## Topic 6: Photoluminescence and the Huang-Rhys analysis

**What the paper does.** PL from 4 to 300 K (Figs. 5, S11), Gaussian decomposition, S = I(0-1)/I(0-0) at each temperature (Fig. 5f).

**What standard practice requires.** A stated excitation and detection scheme; one physically constrained model at all temperatures; S from a resolved progression of a localised centre, which is the setting of Huang-Rhys theory as the paper's own reference describes it [C-008]; identification of the emitting state where it is known to change with temperature [C-003].

**Assessment.** Gap. There is no PL methods paragraph. The number and width of the Gaussians change with temperature (two broad bands at 300 K, four or five components at 40-120 K), and the step in S falls where the model changes. The earlier report of temperature-dependent branching between fluorescence and phosphorescence in CrPS4 [C-003] is not used to test the interpretation. The spacing of 29 meV is given without uncertainty.

**Claims affected.** D-02, D-03, D-04, F-02.

**What would close it.** The PL set-up; a constrained Franck-Condon fit across temperature with uncertainties; PL lifetimes across 100-200 K.

## Topic 7: The heterostructure comparison and its control

**What the paper does.** One exfoliated stack, In2Se3 (96 nm) on CrPS4 (42 nm) on Si/SiO2; Raman against temperature at one overlap spot and one isolated In2Se3 spot; anharmonic curves drawn separately for each (Figs. 6-8, S10).

**What standard practice requires.** For a claim that a magnetic anomaly in one layer changes the phonons of its neighbour: the comparison in which the effect should be absent (P-6), with everything else equal, which means the same flake on a non-magnetic underlayer of similar stiffness and thermal expansion; more than one device; identical analysis of test and control; evidence that the effect scales as an interfacial effect should (P-11, P-28; unverified judgement).

**Assessment.** Gap. The control differs from the test in substrate as well as in magnetism. More decisively, the control and test data agree at low temperature (E-05 table; frequencies within about 0.1 cm⁻¹), and the reported anomalies arise mainly from the baselines. The inclusion of an isolated-In2Se3 reference measured in the same run is good practice and is what makes this check possible. The temperature dependence of the CrPS4 modes of the 42 nm flake, which would show whether the flake has a T* anomaly at all, is in the recorded spectra (Fig. S10) but is not analysed.

**Claims affected.** E-02, E-04, E-05, E-06, E-07, F-04.

**What would close it.** The difference between test and control against temperature with error bars; a non-magnetic control; two or more devices; the CrPS4 mode shifts of the same flake.

## Topic 8: Structural evidence and XAS

**What the paper does.** Room-temperature θ-2θ XRD (Fig. 1d); STEM and EDS; Cr L-edge XAS at room temperature and at an unmeasured low temperature (Fig. S8).

**What standard practice requires.** A claim of a temperature-dependent local distortion needs a structural probe against temperature (P-7, P-12).

**Assessment.** Gap for the distortion claims; sound for basic characterisation. The crystal is identified by four consistent methods (Raman, XRD, STEM/EDS, TN). No structural quantity is measured against temperature, although the methods describe a synchrotron diffractometer. The two XAS spectra differ by amounts comparable to the baseline ripple, and the low temperature was "expected" and not measured.

**Claims affected.** A-03, B-09, C-07, F-02.

**What would close it.** Refined lattice parameters and Cr-S distances from 60 to 200 K; an XAS temperature series with repeats.

## Topic 9: Replication, uncertainties and availability

**What the paper does.** Error bars are drawn on fitted peak positions and widths without a statement of their origin; no derived quantity (λ, S, T*, 29 meV) has an uncertainty; no measurement is reported as repeated; the number of crystals is not stated; there is no data or code statement.

**What standard practice requires.** Uncertainties with their origin [C-010]; the number of independent samples; data availability or a reason [C-011], [C-012].

**Assessment.** Gap. For B1 the scatter of the points above 120 K (up to 0.05 cm⁻¹) exceeds the drawn error bars (about 0.01 cm⁻¹), so the bars are fit uncertainties and understate the run-to-run reproducibility; this matters for every 0.1 cm⁻¹ effect in the paper.

**Claims affected.** B-03, B-05, B-07, C-05, D-02, D-04, E-01, E-04, E-05.

**What would close it.** Repeat runs, stated error-bar definitions, uncertainties on Table 1 and S, and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs (no statement) | Topic 9 |
| P-2 | Analysis repeatable | departs | Topic 1; B-02, B-05 |
| P-3 | Uncertainties stated | departs | Topics 3, 9; B-03, B-05, D-04 |
| P-4 | Uncertainties propagated | departs | B-05; Topic 9 |
| P-5 | Calibration described | not enough detail to tell | Topics 3, 4; C-01, C-07 |
| P-6 | Control where effect absent | departs (control present, but it shows the same low-temperature data) | Topic 7; E-05, E-06 |
| P-7 | Alternatives tested by measurement | departs | B-04, B-09, C-04, D-03, E-07, F-01, F-02 |
| P-8 | Processing steps described | departs | Topics 1, 6; D-02 |
| P-9 | Raw data shown | complies (spectra stacks in Figs. S4, S10, S11) | B-08, D-01 |
| P-10 | Robust to baseline choice | departs | Topic 1; B-01, E-04, E-05 |
| P-11 | Tier-3 evidence excludes ordinary causes | departs | Topic 7; E-06, E-07 |
| P-12 | Independent lines of evidence | complies for changes near 100-170 K in CrPS4; departs for the heterostructure and the distortion | F-01; E-06; B-09 |
| P-13 | Conclusions matched to results | departs | B-04, D-03, E-06, E-07, F-01, F-02, F-04 |
| P-14 | Values beyond established limits | departs (χ scale; sub-resolution widths; R(T)) | C-01; Topic 2; C-04 |
| P-15 | Same values everywhere | departs (T* 110-150 K; TN 38/40 K; "2D") | Topic 3; C-02, C-05, F-05 |
| P-16 | Numbers recomputable | complies for 29 meV = 234 cm⁻¹ and OFF − ON; partly for λS² | D-04, C-05, B-05 |
| P-17 | Figures show what text says | departs for the mode-selectivity rule and Fig. S5 caption | B-01 |
| P-18 | Separate panels, separate data | complies (isolated and heterostructure panels show different point sets) | E-04, E-05 |
| P-19 | Number of independent samples | departs (not stated; one of each) | Topic 9; C-03, E-01 |
| P-20 | Analysis choices disclosed | departs | B-01, B-05; Topic 1 |
| P-21 | Scatter consistent with error bars | departs (B1 above 120 K; XAS) | Topic 9; B-03, C-07 |
| P-22 | Anharmonic baseline practice | departs | Topic 1; B-02 |
| P-23 | Linewidths against resolution | departs | Topic 2; B-07 |
| P-24 | Spin against lattice origin | departs | B-04, B-09, F-02 |
| P-25 | Curie-Weiss parameters | departs | Topic 4; C-01 |
| P-26 | Huang-Rhys from a resolved progression | departs | Topic 6; D-02, D-03 |
| P-27 | Transport details and bulk behaviour | departs | Topic 5; C-04 |
| P-28 | Proximity control and equal treatment | departs | Topic 7; E-04, E-05, E-06 |

## Effect on verdicts

No verdict changed.
