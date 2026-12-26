# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and sample characterization

**What the paper does.** Crystals grown by high-oxygen-pressure optical floating-zone growth after Ref. 21; monoclinic P21/a described in a pseudotetragonal cell (a = b = 3.829 A, c = 27.5 A); Laue pattern from the (001) surface for quality and orientation (p. 2, S1-S2, Fig. S1).

**What standard practice requires.** For a metallic oxide whose density-wave properties depend on oxygen content and domain structure, the crystal's transition temperature (resistivity or susceptibility), oxygen stoichiometry and, for a twinned crystal, the domain population in the measured area are usually reported (P-5, P-19).

**Assessment.** Gap. Quality and orientation are shown; no transport, stoichiometry or domain information is given for the measured piece, and the number of crystals or spots is not stated.

**Claims affected.** A-01, A-02, E-01.

**What would close it.** The density-wave transition of the measured crystal, its oxygen content, the illuminated spot size and the twin fractions in it.

## Topic 2: Polarization-dependent XAS (energy scale, detection, normalization)

**What the paper does.** TEY and TFY measured simultaneously; point-by-point scans for calibrated edges and continuous scans for overviews; sigma and pi at theta = 15 deg in the (H,H,L) plane; spectra scaled to 0 and 1 at the window endpoints for the polarization comparison (S2-S4, Figs. S2, S3). The O K and Ni L3 shifts are 0.2-0.3 eV (read from Fig. 2 and S2) and the Ni L2 shows no visible shift. In Fig. 2a and S2a,d the Ni L3 main peak and leading edge move, while the shoulder near 857 eV and the high-energy side coincide for sigma and pi.

**What standard practice requires.** A shift of this size between two polarization settings calls for a stated common energy calibration and, for TFY at grazing incidence, a statement on saturation and self-absorption [C-011]. A second detection channel that agrees is a standard internal check.

**Assessment.** Mostly sound, with a gap. TEY and TFY agree (Fig. S2), which argues against saturation as the cause, and Ni L2 shows no shift; the coincidence of the Ni L3 shoulder and high-energy side for the two settings also argues against a rigid offset. The absolute energy scale is not stated (the La M4 peak plotted in Fig. 2a implies a scale about 3 eV from the one in Ref. 31), and no reference measurement establishes that the energy scale is the same for sigma and pi settings. The shifts are therefore a relative measurement that is probably, not demonstrably, free of an offset between settings. The main-text figure does not say whether Fig. 2 is TEY or TFY.

**Claims affected.** B-02, B-03, B-04, B-06, C-01.

**What would close it.** A reference-edge or reference-sample measurement with both polarization settings on the same day, and the detection mode and normalization stated for Fig. 2.

## Topic 3: Incident-energy RIXS maps (Ni L3 and O K)

**What the paper does.** Incident-energy scans with sigma and pi at both edges, with a wider exit slit (26 meV at Ni L3, 34 meV at O K), spectra normalized to incident flux; integrated profiles in Fig. 3c,f and La comparison in Fig. S5 normalized to the dd intensity or the charge-transfer intensity (S3, S5-S7).

**What standard practice requires.** Quantification of the polarization dependence (ratios with uncertainties), integration windows stated, and, where La data are compared, a common normalization [P-8, P-17, P-18].

**Assessment.** Sound for qualitative statements, with a gap for quantitative ones. The integrated profiles have no tick labels (Fig. 3c,f), no ratios or uncertainties are given for the pi enhancement of dd or the O K charge-transfer divergence (about 10-20%, my estimate), and the interpretation in terms of orbital character is not backed by a cross-section calculation. The La comparison data come from another beamline and are used after normalization.

**Claims affected.** C-01 to C-07, B-06.

**What would close it.** Tabulated pi/sigma ratios with uncertainties and polarization-dependent RIXS calculations.

## Topic 4: Spectral fitting of the low-energy RIXS data

**What the paper does.** Each spectrum from -0.20 to 0.55 eV is fitted with a Gaussian elastic line, an error-function MIR step whose width is tied to the elastic width, and one or two damped oscillators, with a third broad oscillator added "when residual magnetic spectral weight remains"; T = 30 K detailed balance (S11-S12, Eqs. S2-S5, Figs. S13-S17). The elastic line is also integrated independently (Fig. S12).

**What standard practice requires.** For excitations close to the elastic line and the resolution (45-85 meV against 24.5 meV), the definition of the reported energy (undamped energy or peak position), the choice of one or two modes and the background shape should be justified, and the sensitivity of the energies to them shown [C-010].

**Assessment.** Sound in design and clearly documented, with gaps. The raw spectra and the full decompositions are shown for all four datasets, which allows a reader to judge them. Not stated: whether Fig. 4 shows omega_0 or the peak position; the number-of-modes decision rule beyond "when resolved"; uncertainties on most points. The MIR width tie is a modelling choice not tested.

**Claims affected.** D-01, D-03, E-03.

**What would close it.** A table of fitted energies and widths with uncertainties, the energy definition, and the fits repeated with one- and two-mode choices and different MIR shapes.

## Topic 5: Spin-wave modelling and fitting

**What the paper does.** A Heisenberg model for the two outer layers (J1, J2, J3, Jz) with S = 1, calculated with Sunny (classical spiral minimization, then linear spin-wave dynamical structure factor), equal-weight twin average, 30 meV Gaussian convolution, a simultaneous least-squares fit of four cuts over 0-200 meV with a linear scale, J3 constrained by delta = 0.31 (S16-S20, Eqs. S6-S12) [C-009].

**What standard practice requires.** Linear spin-wave theory for a single-Q incommensurate structure is implemented in standard packages and is reliable where the ordered-moment expansion is controlled [C-009]; fitted parameters should come with correlations, systematic uncertainties from the assumed structure and the sensitivity to nuisance parameters (twin weights, broadening).

**Assessment.** Sound in construction, with gaps in the error analysis. I re-derived the SDW constraint and found the fitted parameters place the global minimum of the classical exchange energy at (0.31, 0.31) (E-02). The authors state that the quoted errors are statistical and exclude model systematics. Not given: covariance, residuals, the twin fraction, the treatment of the MIR in the fitted maps. A classical spiral state is used for an SDW whose moments are amplitude-modulated and metallic; this is acknowledged as phenomenological (S16).

**Claims affected.** E-01, E-03, E-04, E-05, E-06.

**What would close it.** The covariance matrix and residuals, a refit with free twin fraction, and a fit window and broadening test.

## Topic 6: Alternative models and consistency between descriptions

**What the paper does.** Three other descriptions: a 3x3 entangled-dimer supercell (fitted, delta = 1/3), a 13x13 supercell (three trial Jz values, no fit), and a stripe-dimer model (fitted, J2a = J2b = 0), all from the same data and twin assumption (S20-S24).

**What standard practice requires.** Where model choice dominates the uncertainty, a common figure of merit for the models and, for the quantity of interest, the spread across models reported as a systematic uncertainty.

**Assessment.** Sound as a robustness exercise and honest about its limits (the wave-vector mismatch, the qualitative 13x13 comparison). The models are not independent tests and are not compared with a figure of merit. The spread of Jz, 14.8-21.4 meV, is the honest systematic scale for Jz, and it exceeds the quoted +/- 0.6 meV by an order of magnitude. The stripe-dimer parameters agree closely with those of the same model for La4Ni3O10 in Ref. 31 [C-001], which is the strongest like-for-like piece of evidence for the La-Pr comparison.

**Claims affected.** E-05, E-10, F-02, F-04.

**What would close it.** The three models fitted with free parameters and compared by one figure of merit, with the spread stated as a systematic uncertainty.

## Topic 7: Comparison with La compounds and other literature

**What the paper does.** La4Ni3O10 XAS and RIXS spectra reproduced from Ref. 31 and shown beside Pr spectra (Fig. 2a, S4, S5); La exchange values from Refs. 31, 34, 35 and bilayer values from Refs. 5, 31, 46, 47 cited in the text (p. 6).

**What standard practice requires.** Comparisons between compounds are most informative when the same model and analysis are applied to both, or when the differences in model and data are stated and the uncertainties are propagated.

**Assessment.** Mixed. The data from other beamlines are used with stated limits (relative energies and line shapes only). The exchange comparison in the text uses the LSWT value for Pr (15.8 meV) beside 20-22 meV from other model classes; the supplement notes that the remaining difference "may reflect the different momentum coverage and fitting constraints". The like-for-like comparisons (LSWT in Ref. 34: 22.3 +/- 5.5 meV; stripe-dimer in Ref. 31: 22(1) meV) are consistent with the Pr values, so the conclusion is supported, though it is not shown that way in the main text. One cited source for the bilayer (Ref. 47) gives about 40 meV, not within 50-70 meV.

**Claims affected.** F-01 to F-05.

**What would close it.** A table in the main text of like-for-like exchange parameters for Pr and La with their uncertainties and models.

## Topic 8: Controls, alternatives and independent lines of evidence

**What the paper does.** The magnetic assignment relies on dispersion, softening toward the SDW wave vector, L-dependent weight and cited polarimetric work on related compounds. XAS and RIXS polarization dependence give the orbital anisotropy; the La comparison provides partial control for the rare-earth question.

**What standard practice requires.** For a RIXS magnon assignment: outgoing-polarization analysis or temperature dependence across the ordering temperature on the sample [C-008]; for an orbital-origin claim: a calculation or a control compound; for an exchange parameter: a second route to it.

**Assessment.** Gap, mitigated. The magnetic assignment is credible from the data shown (D-03 and D-07) but lacks the direct control. The attribution of Jz to the 3dz2-r2 channel and of dd/charge-transfer differences to orbital mechanisms is by argument, not by measurement or calculation. All exchange parameters come from one dataset.

**Claims affected.** D-02, B-05, C-03, C-07, E-07, E-08.

**What would close it.** Polarimetric or temperature-dependent data on this crystal; calculations of the polarization-dependent spectra and of the interlayer superexchange.

## Topic 9: Replication, statistics and uncertainty

**What the paper does.** One crystal measured at one temperature; counting statistics shown as error bars in the raw spectra; fit uncertainties given for some quantities; no repeated or independent crystals mentioned.

**What standard practice requires.** The number of samples and spots, the repeat reproducibility of a shift or an intensity ratio, and an uncertainty budget for headline numbers (P-3, P-4, P-19, P-20).

**Assessment.** Gap, typical of single-crystal synchrotron work. The dispersion data show their scatter (Fig. 4, S8-S17), which is consistent with counting statistics. Headline numbers (the 0.2 eV shifts, the dd enhancement, the exchange constants) have no combined uncertainty; Jz has a statistical +/- 0.6 meV and a model spread of several meV.

**Claims affected.** B-02, B-03, C-02, E-03, E-06, F-02.

**What would close it.** A second crystal or spot, and an uncertainty budget.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** Supplement provided in full (appended to the PDF); the Zenodo reference is a placeholder; the ESRF raw data are embargoed for three years; the Sunny package is open; no fitting code is mentioned (p. 6, Ref. 54).

**What standard practice requires.** An identified repository with the data for the main figures and the analysis described in enough detail to repeat it (P-1, P-2).

**Assessment.** Gap in this version. The analysis is described in unusual detail (Eqs. S1-S13), so a reader could reimplement it; the data are not yet accessible.

**Claims affected.** G-01.

**What would close it.** The repository DOI with the processed data and the fitting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | G-01; Topic 10 |
| P-2 | Code or analysis repeatable | departs | G-01; Topic 10 (analysis detailed; no code) |
| P-3 | Uncertainty stated | departs | E-03, D-01; Topics 4, 5, 9 |
| P-4 | Uncertainty carried through | departs | E-03, E-10; Topics 5, 6 |
| P-5 | Calibration described | departs | A-02, B-04; Topic 2 |
| P-6 | Control comparison | departs | D-02; Topic 8 |
| P-7 | Alternatives tested, not argued | departs | B-04, C-03, E-07; Topic 8 |
| P-8 | Processing steps described | complies | D-05, A-05; Topics 3, 4 |
| P-9 | Unprocessed data shown | complies | D-01, D-03; Topic 4 |
| P-10 | Robustness to processing choices | not enough detail to tell | E-03, E-10; Topics 4, 5 |
| P-11 | Evidence for tier-3 claim | departs | F-05 |
| P-12 | Independent lines of evidence | departs | E-05, E-10; Topic 8 |
| P-13 | Conclusions match results | departs | F-05, E-07 (abstract "a key", conclusions "a primary") |
| P-14 | Values beyond established limits | complies | E-05 (Jz acknowledged as large and compared to bilayer) |
| P-15 | Same value everywhere | departs | B-03 (0.2 against 0.3 eV); E-02 (10.189 against 10.187 meV); A-03 explained |
| P-16 | Derived numbers recomputable | complies | E-02, E-06 |
| P-17 | Figures show what the text says | departs | C-02, C-06, E-04 (no tick labels, different colour scales) |
| P-18 | Separate measurements, separate data | complies | C-04, D-06 (Fig. 4 and Figs. S8-S11 show the same data with and without elastic subtraction, as stated) |
| P-19 | Sample size and unit of replication | departs | Topic 9 |
| P-20 | Effect sizes with uncertainties | departs | E-06, F-02 |
| P-21 | Analysis choices disclosed | departs | E-03, E-10 (one/two-mode rule, best-of-three Jz) |
| P-22 | Scatter fits the measurement | complies | D-01, D-03 (error bars in the raw spectra, calculated curves marked as such) |
| P-23 | Energy scale equal for the two polarizations | not enough detail to tell | B-04; Topic 2 (unverified judgement) |
| P-24 | Saturation or self-absorption excluded or checked | complies | B-04; Topic 2 (TEY and TFY agree; no explicit correction) |
| P-25 | Magnetic versus phonon identification | departs | D-02; Topic 8 |
| P-26 | Energy definition and fit sensitivity | departs | D-01, D-03; Topic 4 |
| P-27 | Spin-wave model validity and parameter sensitivity | departs | D-08, E-03; Topic 5 (limits acknowledged, covariance not given) |
| P-28 | Like-for-like parameter comparison | departs | F-02, F-03; Topic 7 (like-for-like comparison exists in the supplement) |
| P-29 | Twin population measured or varied | departs | E-01; Topic 1 |

## Effect on verdicts

No verdict changed.
