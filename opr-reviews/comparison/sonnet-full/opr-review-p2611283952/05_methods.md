# Phase 5: Methods deep-dive

## Topic 1: Critical scaling of the magnetic Bragg intensity (RXD)

**What the paper does.** Integrated (1 2 0) and (3 2 4̄) rocking-curve intensities are normalised so that the background is I = 1.0, then reduced by the value at the highest temperature, and fitted with I(T) = C + A (TN - T)^(2 beta1) + B (T3D - T)^(2 beta2) over 100-250 K, with TN and T3D free (Eq. 3; Sec. IV.A.1; Table I). The decomposition of the rocking curve into Pk1 and Pk2 comes from peak fits that are not described.

**What standard practice requires.** An exponent is quoted for a stated window of reduced temperature, with TN scanned or fixed from an independent measurement, corrections to scaling, and a check of the dependence on the window [C-001]. Vale et al. fit 1 - T/TN from about 10^-3 to 10^-1 and show that beta varies from about 0.16 to 0.24 over a 1.2 K range of TN [C-001]; Ye et al. quote beta = 0.18(1) for the (1,0,2) intensity [C-002]. A model with two free power laws needs evidence that the second is required.

**Assessment.** Gap. The window reaches a reduced temperature of 0.59; seven parameters are fitted to about two dozen points; the baseline is handled twice (a constant I = 1 and a subtraction of the highest-temperature value, plus a fitted constant C); residuals, correlations and window dependence are not shown. The quoted uncertainties (for example 0.03 K on T3D) are not credible. The raw rocking curves (SM Fig. 4) and the clear observation of two components (B-01) are a sound base for a better analysis.

**Claims affected.** B-02, B-03, B-04, B-05, B-08, C-08.

**What would close it.** Per-peak intensities with errors; fits in narrower windows with TN scanned; a one-term versus two-term comparison; tabulated uncertainties from the covariance or profile.

## Topic 2: The specimens and what links the techniques

**What the paper does.** One flux-grown crystal (dimensions, mosaic and mass not given) for RXD/XPCS; powder from ground crystals "from the same sample batch" for XPD (Sec. II). No composition, oxygen content, magnetometry, transport or specific-heat data are given for either; the room-temperature powder pattern (Fig. 1f) shows no secondary phase visible by eye.

**What standard practice requires.** Measured composition, evidence of a single grain or a description of the blocks, a statement of which specimen was used for each figure, an independent bulk probe of the transition, and consideration of strain from grinding [checklist items P-53 to P-60]. The compound is known to be sensitive to Sr and oxygen stoichiometry and to defects; the narrow Pk1 component is attributed to defects in the literature the paper cites [C-001].

**Assessment.** Gap. The comparison between the structural exponents (powder) and the magnetic exponents (crystal) assumes that TN is the same in both; the fitted TN values 243, 240 and 244 K, and the 225-227 K values of T3D, are all within 4 K of the literature values, but no bulk measurement ties the two specimens. A single crystal and a single powder batch give no estimate of sample-to-sample variation.

**Claims affected.** A-05, B-09, C-05, C-07, C-08, E-01.

**What would close it.** Magnetisation (or specific heat) of both the crystal and the powder, composition analysis, a second crystal, and structural refinement from single-crystal data of the crystal that was measured.

## Topic 3: Powder diffraction and Rietveld refinement of oxygen positions

**What the paper does.** 75 keV XPD, 15-375 K in 5 K steps; Rietveld refinement of lattice parameters and positions (SM Table I lists Rwp 14-15.5 %, GOF 62-66, Uiso values). Octahedral rotation, Ir-O1 and Ir-O2 distances are derived from O positions (Figs. 3a,b; SM Fig. 5).

**What standard practice requires.** Calibration of the angular scale; refinement uncertainties on each parameter; a plausible refined model (physical Uiso values, stable constraints); consideration that X-ray data are weakly sensitive to oxygen [checklist P-35, P-36].

**Assessment.** Mixed. Lattice parameters are smooth and credible (Figs. 2c,d; A-04) and the O1 coordinate shows a systematic change (C-01). The oxygen-derived quantities carry no error bars; the apical Ir-O2 distance scatters by 0.01-0.03 Angstrom between neighbouring temperatures, 5-10 times the whole Ir-O1 anomaly (SM Fig. 5c); Uiso for Sr is negative at 15 K and the oxygen values are unphysical in sequence (larger at 15 K than at 300 K; O1 and O2 identical at four temperatures); the absolute rotation (8.3-9.2 degrees) and Ir-O1 distance (1.9645 Angstrom) differ from the neutron values (11.8 degrees at 4 K, 1.981 Angstrom) [C-002]. The software and refinement strategy are not stated.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, C-09.

**What would close it.** Per-point uncertainties (including correlation with Uiso), constrained refinements, a PDF analysis of the same data if "total scattering" is to be claimed, and comparison with a neutron refinement.

## Topic 4: Baselines and secondary-quantity scaling (c-axis, rotation)

**What the paper does.** The c-axis "magnetic strain" is the difference from a straight line fitted above 340 K and extended to 200 K (Fig. 3c inset), attributed to [37]; the rotation increment is taken relative to a flat baseline above about 245 K. Both are fitted with (TN - T)^(2 beta).

**What standard practice requires.** A baseline that represents anharmonic thermal expansion (a Debye-Gruneisen form, a non-magnetic analogue) and a test that the secondary quantity is proportional to M^2 by plotting one against the other [P-11, P-16, P-35]. In the critical region a quantity coupled to M^2 follows the energy density rather than M^2 itself (reasoning, Medium confidence).

**Assessment.** Gap. The linear baseline leaves a smooth, accumulating difference that begins at about 335 K, with no feature at TN (Fig. 3c inset), and SM Fig. 5 states that c/a and V are smooth through the transition; the plotted quantity in Fig. 3c carries units (Angstrom/K) and values that do not correspond to Delta c. Quadratic coupling is built into the fit form (C-05). The flat-baseline treatment of the rotation is reasonable (Fig. 3a).

**Claims affected.** C-04, C-05, C-06, C-07, C-08.

**What would close it.** An independent baseline, a direct plot of rotation (and Delta c) against the magnetic intensity for one crystal, and fits in a narrower critical window.

## Topic 5: XPCS acquisition, background handling and normalisation

**What the paper does.** 1 Hz frames for 30 min at each temperature (1800 frames) on an Eiger 1M at 150 cm, coherent focused 50 micron beam; background estimated by a Savitzky-Golay high-pass filter of the time-averaged image and subtracted frame by frame, intensities shifted by the minimum; multi-tau correlations with scikit-beam on percentile-selected ROIs (SM Sec. I); ISF = (g2 - g_inf)/beta with g_inf = 1 where there is no plateau (Sec. IV.C).

**What standard practice requires.** A normalisation that does not depend on a background model, a baseline determined from the data or checked, lags limited to a fraction of the acquisition time, and error bars on g2 and on fitted parameters. In the Cr benchmark [C-003] g2 = 1 + beta|F|^2 with times well inside the measurement window and a recorded static structural speckle as a reference.

**Assessment.** Gap. SM Fig. 9 shows speckle contrasts of 0.3-1.2 % and baselines as high as 1.085 at 200 K, so the normalisation is the dominant systematic (D-08). Taus of 400-660 s (and about 10^3 s at 100 K) are 20-56 % of the acquisition time (arithmetic: 1800 frames at 1 Hz). Error bars on tau and gamma are mostly absent in Fig. 4; fit errors in SM Fig. 11 (0.1-0.3 %) do not represent systematic effects.

**Claims affected.** D-01, D-04, D-06, D-07, D-08, D-10.

**What would close it.** Normalisation from raw frames, an independent baseline, error bars from resampling, and repeated runs.

## Topic 6: XPCS controls and the interpretation of the dynamics

**What the paper does.** Static ISF at 170-190 K for (3 2 4̄) and decays at 200-220 K, plus (1 2 0) at 100 K; three ROIs across the (1 2 0) profile; the interpretation is by comparison with the literature on compressed exponentials. No structural-peak control, no tau(q), no dose series, no repeat is reported.

**What standard practice requires.** A structural Bragg speckle (or other static scatterer) recorded under the same conditions to separate drift from magnetic dynamics [C-003]; tau(q) with the compressed exponent as the diagnostic of stress-driven relaxation [C-004]; a check of beam-induced effects (unverified judgement, P-64).

**Assessment.** Gap, with one sound element. The (3 2 4̄) speckle is static for more than 10^3 s at 170-190 K in the same geometry (SM Fig. 9a-c), which makes a large generic drift of beam or sample unlikely at those temperatures; but no control was recorded for (1 2 0) at 100 K or at 200-220 K, and the (3 2 4̄) rocking curve moves by about 0.2 degrees between 100 and 220 K (SM Fig. 4b).

**Claims affected.** D-03, D-05, D-07, E-01, E-03.

**What would close it.** A structural speckle recorded at each temperature, tau(q) over a wide range, dose dependence, and a repeat of one temperature.

## Topic 7: Consistency between techniques and between text and supplement

**What the paper does.** Combines magnetic exponents (RXD), structural exponents (XPD) and dynamics (XPCS) in one argument, with the 2D/3D assignment carried across all three.

**What standard practice requires.** The same quantity with the same value throughout; temperature scales and transition temperatures that agree across techniques [P-3, P-5].

**Assessment.** Gap. TN appears as 240, 244, 243.26 and 240.38 K; T3D as 225, 226, 227 K; Fig. 3's caption labels the 210 K dip as T3D while the text calls it T2D-3D; the text describes an anomaly in c while SM Fig. 5 shows none; the main text gives gamma of 1.7-2.1 for (3 2 4̄) and the SM gives 1.067 at 210 K; Fig. 3(c) plots a quantity whose label differs from the text; SM Fig. 11 calls the exponent alpha and the ISF amplitude beta; the cited "SM Fig. 6" for 100 K static data shows 200 and 205 K. The synchrotron energy of the (1 2 0) and (3 2 4̄) edge scans differs by about 11 eV between SM Figs. 2 and 3 (explained in the caption).

**Claims affected.** B-03, C-03, C-06, D-06.

**What would close it.** One table of transition temperatures with their sources, and a revision of the figure labels and captions.

## Topic 8: Statistics, uncertainty and replication

**What the paper does.** Fit uncertainties are quoted in Tables I and II; most plotted points carry no error bars; one specimen per technique; no repeat of any measurement.

**What standard practice requires.** An uncertainty on each plotted and tabulated quantity, with its method, carried into derived quantities (alpha, strain, xi, nu), and either replication or a statement that none was done [P-17 to P-22].

**Assessment.** Gap. Exponent uncertainties are given for the critical fits, but with unexplained values (T3D to 0.03 K) and without the window dependence; derived quantities (alpha, xi, nu, tau) are given without uncertainties.

**Claims affected.** B-03, B-08, C-02, C-06, D-04, D-07.

**What would close it.** Uncertainties from covariances or resampling with window variation, and replicate measurements.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** A 13-page supplement is available as an arXiv ancillary file and was read. No data or code statement; no raw data, no Rietveld inputs, no correlation code beyond naming scikit-beam.

**What standard practice requires.** A repository with the data behind each main figure, or a stated reason [P-1, P-2].

**Assessment.** Gap (availability) but sound in one respect: the supplement contains the derivations, the Rietveld table and many raw-level plots (rocking curves, g2, speckle images) that allowed several of the checks in this review.

**Claims affected.** none directly.

**What would close it.** A data statement with a repository and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 1, 3, 5; A-05 |
| P-3 | Same value everywhere | departs | Topic 7; B-03, C-06, D-06 |
| P-4 | Numbers recomputable | complies | Topic 7; C-05, D-07 (recomputed here) |
| P-5 | Figures match text | departs | C-06, D-06; Topic 7 |
| P-6 | Separate data for separate measurements | complies | D-02; Fig. 4 and SM Figs. 7-11 show distinct ROIs and temperatures |
| P-7 | Control comparison | departs | Topic 6; D-05 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-9 | Alternatives tested | departs | B-09, D-03, E-01 |
| P-10 | Evidence vs claim size (tier 3) | departs | E-01, E-03 |
| P-11 | Independent lines of evidence | departs | C-05, C-08; E-01 |
| P-12 | Conclusions match results | departs | E-03, D-10 |
| P-13 | Values beyond established limits | departs | B-04, C-01 (beta and rotation differ from the literature) |
| P-14 | Processing steps described | departs | D-08; Topic 5 |
| P-15 | Unprocessed data shown | complies | SM Figs. 4, 8, 9 show rocking curves and g2 |
| P-16 | Robustness to processing | departs | B-02, C-06 |
| P-17 | Number of independent samples | departs | Topic 2, 8 |
| P-18 | Effect sizes with uncertainty | departs | B-04, B-05 |
| P-19 | Analysis choices disclosed | departs | Topic 1; D-08 |
| P-20 | Scatter consistent with errors | departs | C-01, C-02 |
| P-21 | Uncertainty stated | departs | B-03, C-02, D-04 |
| P-22 | Uncertainty carried through | departs | C-02, Topic 8 |
| P-23 | Calibration described | not enough detail to tell | A-06; Topic 3 |
| P-24 | Order parameter named | complies | A-03; B-01 |
| P-25 | Transition vs crossover | departs | B-03, B-06 |
| P-26 | Bulk thermodynamic signature | departs | Topic 2 (none shown) |
| P-27 | Order of the transition | not enough detail to tell | not addressed in the paper; no hysteresis data |
| P-28 | Exponent window, TN, corrections | departs | Topic 1; B-02, B-04, B-05, C-04 |
| P-29 | Width intrinsic or inhomogeneous | departs | B-09 |
| P-30 | Static long-range order, bulk | not enough detail to tell | B-09, D-03 |
| P-31 | Signal from main phase | departs | B-09 |
| P-32 | Disorder quantified | departs | B-09 (defects invoked, not quantified) |
| P-33 | Incident-energy dependence | complies | A-02; SM Figs. 2-3 |
| P-34 | Self-absorption and normalisation | not enough detail to tell | A-03 |
| P-35 | Lattice parameters calibration | not enough detail to tell | A-04, C-06 |
| P-36 | Refinement quality | departs | A-01, C-01; Topic 3 |
| P-37 | Phase purity and detection limit | not enough detail to tell | A-01 |
| P-38 | Model form justified | departs | B-02, D-01 |
| P-39 | Parameter correlations | departs | B-02, C-04 |
| P-40 | Weights and error model | not enough detail to tell | Topic 1, 5 |
| P-41 | Residuals shown | departs | B-02, C-04 |
| P-42 | Model comparison | departs | B-02, D-01, D-04 |
| P-43 | Fixed parameters | departs | D-08 |
| P-44 | How uncertainties were obtained | departs | B-03, D-04, D-06 |
| P-45 | Instrument response | departs | B-07 |
| P-46 | Beam damage and dose | departs | Topic 6; D-05 |
| P-47 | Region and specimen seen | not enough detail to tell | Topic 2 |
| P-48 | Resolution stated | departs | B-07 |
| P-49 | Background treatment | departs | D-08; Topic 1 |
| P-50 | Normalisation | departs | D-08 |
| P-51 | Software and version | departs | Topic 3, 5 |
| P-52 | Instrument configuration | complies | Sec. II lists energy, beam size, detector, distance, time |
| P-53 | Growth conditions | departs | Topic 2 (ratio given; temperatures, times not) |
| P-54 | Composition measured | departs | Topic 2 |
| P-55 | Single grain | departs | B-01, B-09 |
| P-56 | Which specimen for each figure | departs | A-05; Topic 2 |
| P-57 | Flux residue checked | not enough detail to tell | Topic 2 |
| P-58 | Yield, best vs typical | departs | Topic 2 |
| P-59 | Independent preparations | departs | Topic 2 |
| P-60 | Sample history | not enough detail to tell | A-06 |
| P-61 | Control separating sample dynamics from drift | departs | Topic 6; D-05 |
| P-62 | q dependence of tau | departs | D-05, E-06 |
| P-63 | Lags in the reliable window; baseline | departs | D-01, D-07, D-08 |
| P-64 | Beam heating and contrast | departs | Topic 6; D-05 (unverified judgement) |

## Effect on verdicts

No verdict changed after the methods read. D-05 was set to Partially Supported (not Unsupported) in Phase 3 because the methods review found the static (3 2 4̄) speckle at 170-190 K to be a partial control (Topic 6).
