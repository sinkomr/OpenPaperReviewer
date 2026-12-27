# Phase 5: Methods deep-dive

## Topic 1: Film growth and characterization

**What the paper does.** Full CeO2 PLD and YBCO sputtering parameters, radiative heating, protection of the opposite face during the second deposition (Sec. II.A). Thickness by XRD and dc conductivity on a single-sided control sample; neither data set is shown. Oxygen content δ is not stated. The two films of the device are not characterized separately.

**What standard practice requires.** Growth conditions repeatable (P-27; card T-THIN-FILM-GROWTH); thickness and composition measured on the reported films (P-28, P-29).

**Assessment.** Sound for repeatability of growth; gap in characterization of the device's own films. The assumption of identical films enters the ε′, σ inversion and App. B.

**Claims affected.** A-02, A-03, B-02, C-09.

**What would close it.** Tc and THz response of each side (or of a single-sided film taken through the second-deposition cycle); dc and XRD data shown.

## Topic 2: THz measurement and extraction of film parameters

**What the paper does.** TDS for broadband complex transmission; BWO for narrow resonances; bare sapphire measured in the same cryostat for its permittivity; full multilayer Fresnel inversion of |t| and φ for a film–substrate–film system (Sec. II.B); in the SC state additional values from fitting individual BWO resonances ([11], [22]). Normal-state TDS and BWO spectra coincide (Fig. 4b).

**What standard practice requires.** Reference, thicknesses, echo handling, formula and valid range stated (P-25); polarisation relative to anisotropic axes (P-24).

**Assessment.** Sound in approach: a full multilayer model with a measured substrate is the right method, and the two instruments cross-check. Gaps: the polarization relative to the in-plane projection of the c-axis of r-cut sapphire (birefringent at THz) is not stated, though App. B's n2 = 3.1 matches the 3.6 cm-1 spacing, implying a single, consistent polarization; the frequency range where TDS signal is above noise at 5 K (transmission down to 10^-5, Fig. 4a) is not stated; no uncertainties on ε′, σ.

**Claims affected.** B-01, B-02, B-07, C-08 (minor).

**What would close it.** Polarization statement; dynamic-range plot; uncertainty bands on Fig. 2.

## Topic 3: Resonance parameter extraction

**What the paper does.** Table I and Figs. 5, 7 give νpeak, Trpeak, FWHM, Q, F. How FWHM and Trpeak were obtained from BWO scans (lineshape fit or direct reading), the frequency step and the absolute normalization of BWO transmittance are not described. Q and F are internally consistent with FWHM (recomputed, C-02, C-03).

**What standard practice requires.** Lineshape fits with uncertainties, instrument resolution relative to width (P-31, P-33, P-34), and calibration of absolute transmittance (P-23, P-40; ad hoc, unverified judgement).

**Assessment.** Gap in disclosure. The resolution itself is adequate (A-04). Standing waves in the quasi-optical path could modulate Trpeak; the irregular peak heights in Fig. 4b are not discussed. Because coarse sampling would make Q and Trpeak conservative, the gap lowers confidence rather than the verdicts.

**Claims affected.** C-02, C-04, C-06, D-01, D-02.

**What would close it.** State the extraction procedure, BWO step, normalization, and give uncertainties in Table I.

## Topic 4: Model fits and derived superconducting parameters

**What the paper does.** Least-squares fits of Eq. 1 to ε′(ν) (Fig. 2b), λL = (2πνpl)^-1, extrapolation to λL(0) ≈ 0.30 µm, a dashed linear line through low-T [νpl]^2 (Fig. 3d). BCS fit for MoRe [27] (Fig. 6).

**What standard practice requires.** Fit ranges, residuals, parameter uncertainties (P-31–P-33); robustness of the functional-form claim (P-16).

**Assessment.** Sound for λL (recomputed, B-02). Gap for the linear-in-T statement: four low-T points, no error bars, no comparison with T^2 (B-05).

**Claims affected.** B-02, B-05, C-09.

**What would close it.** Uncertainties on νpl; linear vs power-law fit comparison with denser low-T data.

## Topic 5: Comparison with the MoRe resonator

**What the paper does.** Compares its YBCO device at 5 K with previously published MoRe data [11,12] at 5 K, on a different substrate (0.5-mm Si vs 0.45-mm sapphire); discloses the reduced-temperature difference (T/Tc ≈ 0.65–0.7 vs 0.06) and shows MoRe data to 2.5 K in Fig. 7.

**What standard practice requires.** Conditions and samples stated for comparisons with other results (P-38); like-for-like comparison or accounting for differences (P-39, ad hoc).

**Assessment.** Sound in disclosure of temperature conditions. Gap: substrate differences (index, loss, mode order) are not quantified; the MoRe finesse at ≈ 6 cm-1 is inconsistent with its FWHM (D-04); the MoRe 5-K values could not be checked against [12] in this run (abstract only). The large effects (factor 5–9) are robust to these.

**Claims affected.** D-01–D-05, D-08, E-01, E-04.

**What would close it.** Fresnel-model estimate of how each device would perform on the other substrate; corrected MoRe finesse.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** One device; no uncertainties in Table I or for λL(0), Tc; no data or code statement; in-house inversion software.

**What standard practice requires.** P-1, P-2, P-17, P-21, P-35.

**Assessment.** Gap. Acceptable for a first device report, but no reader can reanalyse the spectra.

**Claims affected.** C-02, C-04, E-01 (confidence only).

**What would close it.** Deposit spectra and Table I data; state number of devices; give uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or analysis detail | not enough detail to tell | Topic 2, 6 |
| P-3 | Same value everywhere | departs (minor: MoRe Tc 7 vs 7.7 K; FWHM 0.045 vs 0.043) | C-02, C-11, D-08 |
| P-4 | Derived numbers recompute | complies, except MoRe F | C-02, C-03, D-04, D-05 |
| P-5 | Figures show what text says | complies | C-04, C-06, B-06 |
| P-6 | Separate panels show different data | complies | Fig. 4, 7 inspected; C-05 |
| P-7 | Comparison where effect absent | complies (normal state 90 K) | C-01 |
| P-8 | Protection against expectation | not applicable | device characterization |
| P-9 | Alternatives tested | departs | C-09, A-02 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | complies (TDS and BWO; film parameters and resonances) | C-05, C-07 |
| P-12 | Conclusions matched to results | complies, with E-03 narrower | E-01, E-03 |
| P-13 | Values beyond limits | complies | B-04 |
| P-14 | Processing described | departs | Topic 3 |
| P-15 | Unprocessed data shown | complies (spectra in Fig. 4) | A-05, C-01 |
| P-16 | Robustness to processing | not enough detail to tell | B-05, Topic 4 |
| P-17 | Sample size stated | departs (one device, unstated whether others exist) | Topic 6 |
| P-18 | Effect sizes with uncertainty | departs (no uncertainties; effects large) | D-01, D-05 |
| P-19 | Analysis choices disclosed | departs ("selected resonances") | C-02 |
| P-20 | Scatter fits measurement | not enough detail to tell | Fig. 2a scatter; C-02 |
| P-21 | Uncertainty stated | departs | C-02, B-02 |
| P-22 | Uncertainty propagated | departs | Topic 2, 4 |
| P-23 | Calibration described | departs (BWO normalization, thermometry) | Topic 3; C-04 |
| P-24 | Polarisation and anisotropy | not enough detail to tell | Topic 2 |
| P-25 | THz extraction described | complies | Topic 2 |
| P-26 | Conductivity model and spectral weight | complies for Eq. 1; departs for linear-T form | B-05, Topic 4 |
| P-27 | Growth conditions | complies | Topic 1 |
| P-28 | Thickness on reported films | departs (control sample) | Topic 1 |
| P-29 | Composition measured | departs (δ not stated) | Topic 1 |
| P-30 | Signal from film not substrate | complies (bare substrate measured) | Topic 2 |
| P-31 | Model form justified | complies for Eq. 1; departs for resonance lineshape | Topic 3, 4 |
| P-32 | Residuals shown | departs | Topic 4 |
| P-33 | Fitted uncertainties | departs | Topic 4 |
| P-34 | Resolution vs width | complies | A-04 |
| P-35 | Yield, best vs typical | departs | Topic 6 |
| P-36 | Variation related to sample properties | departs (two films not compared) | A-02 |
| P-37 | Ageing and history | not enough detail to tell | Topic 1 |
| P-38 | Comparison conditions stated | complies (MoRe); could not check [13] | D-08, D-09 |
| P-39 | Like-for-like resonator comparison (ad hoc) | departs (different substrates, not quantified) | Topic 5; D-01 |
| P-40 | Absolute transmittance scale (ad hoc) | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
