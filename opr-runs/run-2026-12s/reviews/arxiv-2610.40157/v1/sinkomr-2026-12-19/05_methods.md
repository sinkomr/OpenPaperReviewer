# Phase 5: Methods deep-dive

## Topic 1: Backward Raman scattering (mTO regime)

**What the paper does.** 632.8 nm excitation on cleaved (110) faces of few-mm³ crystals, crossed polarisations mostly, azimuth series in 20° steps, peak areas normalised to the strongest peak (Methods p. 11; Figs. 2c,d, S2).

**What standard practice requires.** TO/LO selection rules follow from the crystal symmetry (textbook, unverified judgement, P-24); a claim about a sub-structure of a band needs fits with errors and a per-component symmetry check (P-25).

**Assessment.** Gap. The measurement is clean in that polarisation series are recorded at one spot per composition and the main Zn-Te peak follows the Greek-cross law at x = 0.12 and 0.37. The gaps are: the upper member of the putative duo is not analysed separately; at x = 0.67 only raw spectra are shown (Fig. S2h is labelled x = 0.37); x = 0.51 is "not so positive"; LO+ and LO^int are strong in a geometry that forbids LO, so leakage lies under the Zn-Te band; no fit parameters, spectrometer resolution, laser power or collection geometry are given.

**Claims affected.** D-02, D-03, D-04, D-05, H-01, H-02.

**What would close it.** Two-component fits with errors, per-component polarisation dependence at x = 0.51 and 0.67, and the spectrometer and spot parameters.

## Topic 2: Forward Raman geometry and the angle scale

**What the paper does.** Forward scattering through (110) crystal faces at near-normal incidence, with the angle θ per spectrum "derived" so that the Raman scan line meets the model PP dispersion at the observed frequency; refractive index from epitaxial-film ellipsometry (Ref. 15); Δθ ≈ ±0.5° taken from a GaN measurement (Ref. 41) (pp. 7, 12).

**What standard practice requires.** An independent angle and index measurement, and an angular-spread treatment that enters the shift as well as the width (P-27; benchmark Ref. 11, unverified judgement).

**Assessment.** Gap. θ is a fit output, so the θ axis is not independent of the model it tests; the n(ω) of films replaces that of the crystals, and the cone spread is used to explain widths (p. 7) but not shifts. My order-of-magnitude estimate (speculative, assumptions in F-04) gives a cone-averaged upward shift of the PP^- of 3 to 5 cm-1, about the size of the anomalies discussed. The reflected-mTO overlap the authors describe (p. 12) is not separated from the PP^int- feature.

**Claims affected.** F-01, F-02, F-04, F-08, F-09.

**What would close it.** An angle measured independently (for example via the photon-line extinction), n(ω) on the crystals, and a cone-averaged calculation with an uncertainty budget.

## Topic 3: Phonon-polariton Raman cross-section model

**What the paper does.** A linear-dielectric-function RCS (Eq. 1 of Ref. 29, Hon and Faust formalism) with parent parameters from Ref. 24, MnTe ω_TO, ω_LO and C_FH adjusted to fit, damping from backward spectra, oscillator strengths scaled by the fractions (1−x)³ + 2x(1−x)² and x²(1−x) (pp. 11-12); "uncoupled" curves by deleting oscillators; an assumed 30%-40%-30% fine structure of the Mn-Te oscillator (p. 6).

**What standard practice requires.** Competing models fitted to the same data with equal freedom and stated input uncertainties (P-28; benchmark Refs. 6 and 14, opened).

**Assessment.** Sound as a qualitative description of the LO and PP physics (my recomputation of the two-oscillator LO frequencies agrees with Fig. 1 to 1 to 3 cm-1, G-02). Gap as a test of the 3-mode scheme: no MREI fit is shown, inputs are partly adjusted, the environment classes are chosen to match the intensity pattern (D-04), decoupling and fine structure are imposed (F-05, F-06), and agreement on PP^- needs the hetero oscillator removed.

**Claims affected.** D-04, F-02, F-05, F-06, F-07, G-01, G-03, H-01, H-03.

**What would close it.** Fits of two- and three-oscillator models to the same forward series, with parameter uncertainties and the same freedom.

## Topic 4: Inelastic neutron scattering

**What the paper does.** IN22 triple-axis at room temperature on a 75 mm³ Bridgman crystal of x = 0.67 containing a second grain (~7° tilt) and twins; constant k_f; PG monochromator and analyser; scans at (3 3 0.9) and (3 3 0); two and three Gaussians after oblique baselines; error bars √counts; six hours per spectrum (pp. 5, 10).

**What standard practice requires.** Resolution-convolved fits with parameter errors and a comparison of component counts; a crystal whose domains are mapped (P-26; benchmark Shirane, Shapiro & Tranquada, unverified judgement).

**Assessment.** Gap. The data are of useful statistical quality for the overall broadening. The claimed third component lies at about one resolution width (≈ 2.0 meV against ≈ 1.7 meV by linear interpolation, the true resolution curve having a slight negative bowing), is a shoulder on a broad peak, no fit parameters are tabulated, and the crystal's domain structure is acknowledged but not mapped. The (3 3 0) point is exactly at the zone boundary (the caption's "90%" is a slip). The energy axis of the Raman trace added to Fig. 2e differs from Fig. 2c by about 3 to 4 cm-1.

**Claims affected.** E-01, E-02, E-03, E-04, H-01.

**What would close it.** Tabulated fits with errors, a 2- versus 3-component comparison, a domain map or a single-domain piece, and a zone-boundary calculation.

## Topic 5: Ab initio calculation

**What the paper does.** SIESTA, 2×2×2 (64-atom) ZnTe supercell with one Mn, finite-displacement force constants after relaxation, no long-range field, Γ-projected mTO PhDOS taken as a Raman proxy (p. 10).

**What standard practice requires.** Stated functional, basis, treatment of Mn 3d electrons, convergence, and a check against known bond lengths and the Mn impurity mode (P-29).

**Assessment.** Gap in reporting; the sign of the Zn-Te compression and the 5 to 6 cm-1 upshift are plausible. The relaxed Mn-Te bond is only 0.8% longer than Zn-Te (a different quantity from the parent mismatch of 2.75% quoted, or ≈ 4% to x = 1 in Fig. S1b); the calculated frequencies sit about 7% above the experimental parents (≈ 191 against 177.5 cm-1, ≈ 222 against ≈ 207 cm-1), so a scaling of the 5 to 6 cm-1 gap is expected but not discussed. A single Mn cannot model the pure-Mn environment used as the hetero class.

**Claims affected.** C-01, C-02, D-04.

**What would close it.** A calculation set-up table, a multi-Mn cell, and a comparison of the computed Mn-Te bond with EXAFS.

## Topic 6: Sample preparation and characterisation

**What the paper does.** Bridgman growth, powder XRD (laboratory and synchrotron), ICP-OES on powders, a(x) linear within about 0.01 Å (pp. 10; Fig. S1).

**What standard practice requires.** One composition with uncertainty per sample, and structural evidence for each sample on which a conclusion rests (P-3, P-9, P-20).

**Assessment.** Gap. The middle sample is x ≈ 0.33 in Fig. S1b and 0.37 elsewhere; XRD is shown for 2 of 5 samples; x = 0.51 has no structural or compositional evidence in the paper. Powder XRD cannot speak to twinning, which the INS crystal has. The linear a(x) trend with the film line is a positive check on composition for three samples.

**Claims affected.** A-02, A-03, A-04, D-05.

**What would close it.** XRD and ICP-OES for every sample with uncertainties, and a single label per sample.

## Topic 7: Data processing and statistics

**What the paper does.** Peak areas by Lorentzian/Gaussian models, baselines subtracted from INS data, spectra offset in the figures, Gaussians fitted by hand-chosen number; sample size one crystal per composition; no statistical test (pp. 5, 10-11).

**What standard practice requires.** Stated processing, uncertainties and a stated criterion for a feature (P-3, P-12, P-13 to P-15).

**Assessment.** Gap. No uncertainty is stated on any frequency, ratio, fraction or fit parameter; the number of fitted components is not tested; the fraction values are given as "intensities scale as". The spectra themselves are shown at full length, which allows a reader to see the shoulders.

**Claims affected.** D-03, D-05, E-01, E-02, F-03, F-04, G-03.

**What would close it.** A table of fit parameters with errors for Figs. 2c and 2e and for the forward series.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Data "upon reasonable request"; MATLAB RCS code not shared; supplementary link given as "https://..." (p. 13); SI included in the PDF (pp. 23-30).

**What standard practice requires.** A repository with data or a stated reason (P-1, P-2; benchmark FAIR and the reproducibility manifesto, core cards).

**Assessment.** Gap for data and code, sound for the SI supplied: it contains the polarisation, forward-RS and XRD figures that the main text refers to, except the items marked "not shown".

**Claims affected.** All claims whose evidence is a spectrum.

**What would close it.** A deposit of the raw spectra, INS counts, fit parameters and the RCS code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | departs | Topics 3, 8 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; D-05, E-01, F-04 |
| P-4 | Uncertainty carried to derived quantities | departs | Topic 2; F-04, F-09 |
| P-5 | Calibration of instruments | not enough detail to tell | Topics 1, 4; Raman and XRD calibration unstated |
| P-6 | Control where the effect is absent | departs | D-03; Topic 1 (x = 0.12 and 0.37 serve as lower-x references; no one-mode reference fit) |
| P-7 | Protection against expectation | departs | E-01, F-05 |
| P-8 | Alternatives tested by measurement | departs | D-04, F-01, H-01 |
| P-9 | Number of independent samples | departs | Topic 6; one crystal per composition |
| P-10 | Effect sizes, not thresholds | departs | D-03, D-05 |
| P-11 | Analysis choices disclosed | departs | D-04, E-02 |
| P-12 | Scatter fits the measurement | departs | E-01, E-02 |
| P-13 | Processing steps described | departs | Topic 7 |
| P-14 | Unprocessed data available | departs | Topic 8; INS counts and baselines not available |
| P-15 | Robustness to processing choices | departs | D-03, E-01 |
| P-16 | Evidence in proportion to tier 3 claims | departs | F-02, F-06, H-01, H-03 |
| P-17 | Independent lines of evidence | complies in form, departs in strength | H-01: RS, INS and PP are three techniques, none discriminating |
| P-18 | Conclusions match results | departs | H-02, H-03 |
| P-19 | Values beyond established limits | complies | no value beyond a known limit; mismatch values disagree (B-01) |
| P-20 | Same samples and values everywhere | departs | A-03, D-02; Fig. S2h, Fig. 4 caption |
| P-21 | Derived numbers recomputable | departs | B-01, D-04, D-05 (formula values differ from quoted ratios by up to 40%) |
| P-22 | Figures show what text says | departs | D-02, E-04 |
| P-23 | Separate panels, separate data | complies | Figs. 2d / S2h show different samples; no duplication found, but Fig. 2d and Fig. S2h are both x = 0.37 by their labels |
| P-24 | Selection rules per component, LO leakage | departs | D-02 |
| P-25 | One- versus two-peak lineshape fits | departs | D-03, D-04 |
| P-26 | INS resolution, fits, domains | departs | E-01, E-03 |
| P-27 | θ, q_min, n(ω), cone averaging independent | departs | F-04, F-09 |
| P-28 | Competing model fitted equally | departs | F-02, H-03 |
| P-29 | Ab initio reporting and checks | departs | C-01, C-02 |

## Effect on verdicts

No verdict changed.
