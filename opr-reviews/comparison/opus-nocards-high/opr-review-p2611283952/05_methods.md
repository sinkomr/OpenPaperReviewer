# Phase 5: Methods deep-dive

Single agent; date 2026-12-15.

## Topic 1: Resonant diffraction and the 2D/3D decomposition

**What the paper does.** Rocking curves of (1 2 0) and (3 2 4̄) at the Ir L3 edge with an unfocused about 200 µm beam (Sec. II); resonance confirmed by energy scans (SM Figs. 2–3); the (1 2 0) curve split into two angularly offset components (Fig. 1(g)); their total integrated intensity fitted with two power laws (Eq. (3), Fig. 2(a)); component widths fitted separately (Fig. 2(b)). Raw rocking curves at all temperatures are shown (SM Fig. 4).

**What standard practice requires.** Showing that a component is 2D needs its L-dependence (rod against peak), as in Fujiyama et al. [C-001]; separating regions of a crystal needs spatial mapping; order parameters are normally taken from each resolved component.

**Assessment.** Gap. The energy dependence and the raw scans are sound and allowed the checks in Groups A–B. But no L-scan, polarization analysis or beam-position mapping is shown, the 2D/3D labels come from a model fitted to the total intensity, and the (3 2 4̄) peak moves by about 0.2° in ω and changes shape with temperature (SM Fig. 4(b)), so the illuminated region may not be constant. An ordinary alternative, two regions or crystallites with different TN, is not tested.

**Claims affected.** A-04, B-04, B-07, B-08, B-09, B-12, D-04, C-08, F-01.

**What would close it.** L-scans through both components; real-space maps of both components; separate integration of Pk1 and Pk2; a second crystal with its magnetization measured.

## Topic 2: Critical-exponent fitting

**What the paper does.** Power-law fits with free transition temperatures over 100–250 K for (1 2 0) (seven parameters), about 100–227 K for (3 2 4̄), 150–270 K for the rotation and 200–300 K for the c-axis quantity (Tables I–II). Uncertainties are quoted without derivation; data points in Figs. 2(a) and 3 have no error bars.

**What standard practice requires.** Fits restricted to the asymptotic region (about 10⁻³ to 10⁻¹ in reduced temperature), χ² examined against the chosen TN, and temperature precision of order 0.01 K, as in Vale et al. [C-002]; comparison with accepted exponents for all candidate classes [C-004, C-003].

**Assessment.** Gap. The fits reach reduced temperatures of about 0.4–0.6, so they give effective exponents; T3D = 225 ± 0.03 K is not credible from data spaced several kelvin apart; class assignments are made against misquoted (2D XY 0.26 rather than 0.23) or non-discriminating values. The data do show where each signal vanishes, which is sound.

**Claims affected.** B-03, B-05, B-06, B-07, B-11, C-06, C-08, C-09.

**What would close it.** Critical-region fits with stated temperature steps and stability, data error bars, χ² against TN, and exponents as a function of fit range.

## Topic 3: Powder diffraction and refined structural parameters

**What the paper does.** 75 keV powder diffraction of ground crystals, 15–375 K in 5 K steps, Rietveld refinement (SM Table I at five temperatures); octahedral rotation, Ir–O1 bond length and bond angle plotted without esd's (Fig. 3).

**What standard practice requires.** Esd's on refined positions; physical displacement parameters; derived angles checked against accepted values (rotation 11.8(1)° [C-007]).

**Assessment.** Gap. SM Table I shows GOF 61.8–66.4, a negative Sr Uiso at 15 K, O Uiso falling as temperature rises, and O1 and O2 Uiso constrained equal. From its O1 x and a, the rotation is 10.78° (15 K) and 10.57° (200 K), and d(Ir–O1) is 1.973–1.974 Å; Fig. 3 shows about 8.9° and 1.9645 Å at 200 K. The figures and the table cannot both describe the same refinement, and the figures are about 3° below the accepted rotation. The lattice parameters, which do not depend on oxygen positions, are sound (C-01).

**Claims affected.** C-03, C-04, C-05, C-06, C-07, C-08, C-11.

**What would close it.** One refinement model stated in full, with esd's for every plotted parameter, reconciled with SM Table I, ideally checked with neutron data for the oxygen positions.

## Topic 4: Baselines and derivatives of structural data

**What the paper does.** Δc_mag = c minus a linear fit to 340–375 K (p. 6); α(Ir–O1) as a point-to-point derivative on a 5 K grid (Fig. 3(b) inset); Fig. 3(c) plots "Δ dc/dT (Å/K)".

**What standard practice requires.** A physical non-magnetic baseline (for example the rescaled volume used in the cited method [C-013], or a Debye/Grüneisen form); propagated uncertainties for derivatives; plotting the fitted quantity with its units.

**Assessment.** Gap. The inset of Fig. 3(c) shows c leaving the linear baseline from well above TN; the fitted panel is a derivative-like, apparently normalized quantity whose units cannot be right; the 210 K α dip is comparable to the scatter.

**Claims affected.** C-04, C-05, C-09, C-10.

**What would close it.** A physical baseline, Δc_mag itself plotted and fitted, and derivatives with error bands.

## Topic 5: XPCS set-up: coherence, speckle and contrast

**What the paper does.** About 50 µm focused beam at about 11.215 keV, Eiger 1M with 75 µm pixels at 150 cm, 1 Hz frames for 30 min after 1 h equilibration (Sec. II). Contrast values appear only in the SM: g2 − 1 ≈ 0.003–0.012 for (1 2 0) at 100 K (SM Fig. 7), about 0.0065–0.094 for (3 2 4̄) at 200–220 K (SM Fig. 9).

**What standard practice requires.** A speckle size comparable to the pixel size, as in Shpyrko et al. (10 µm aperture, 20 µm pixels at 150 cm, speckle ≈ 25 µm) [C-005]; contrast and signal-to-noise reported.

**Assessment.** Gap, partly not enough detail to tell. Speckle size λL/D ≈ 1.106 Å × 1.5 m / 50 µm ≈ 3.3 µm, about 23 times smaller than a pixel, so speckle is not resolved and contrast is very low, as the SM values for (1 2 0) show. The Q scale bar of 0.004 Å⁻¹ spans about 5 pixels in Fig. 4(d) and SM Fig. 10, while about 14 unbinned pixels are expected (2.84 × 10⁻⁴ Å⁻¹ per pixel), so the images appear binned, which is not stated. The 1 h equilibration and the static (3 2 4̄) speckle at 170–190 K (a partial stability control) are sound.

**Claims affected.** D-01, D-02, D-04, D-05, E-02.

**What would close it.** Statement of binning, beam size at the sample, coherent fraction, contrast and count rate per ROI; or measurements with a smaller beam or longer distance.

## Topic 6: XPCS processing and fitting

**What the paper does.** Background image from a Savitzky–Golay high-pass filter of the time-averaged frame, subtracted and offset by the minimum residual (SM Sec. I); percentile-based ROIs; multi-τ correlation; g∞ fixed at 1 where no plateau is reached (p. 6), fitted elsewhere (SM Fig. 9); ISFs normalized to run from 1 to 0 (Fig. 4(e–h)); double (or single) compressed exponentials.

**What standard practice requires.** Consistent treatment of the baseline and contrast, reporting of static fractions, relaxation times beyond the window given as bounds, robustness to the fit model [C-005].

**Assessment.** Gap. For (3 2 4̄) the normalization hides that only 9–72 % of the correlation decays (D-07); for (1 2 0) τ_slow up to about 3000 s is extrapolated beyond the 1800 s window with g∞ forced to 1 (D-02); a single component is imposed for (3 2 4̄) (E-08). The SM's printing of the raw g2 and the fit parameters is good practice and made these checks possible.

**Claims affected.** D-02, D-05, D-07, D-08, D-09, D-12, E-08.

**What would close it.** ISFs shown as (g2 − 1)/β with g∞ fitted or bounded for every curve; static fractions tabulated; fits compared with one and two components.

## Topic 7: Samples, replication and consistency between techniques

**What the paper does.** One crystal for RXD and XPCS (as far as stated) and a powder ground from other crystals of the batch for XPD; no magnetization or TN of either specimen; (1 2 0) XPCS at one temperature.

**What standard practice requires.** A stated number of independent samples, a common characterization (TN by magnetization) linking specimens, and repeat measurements.

**Assessment.** Gap. Reported TN values for Sr2IrO4 crystals range from about 226 to 240 K [C-001, C-002, C-014]; within this paper the powder's structural onset (about 243 K) is compared with the crystal's magnetic components (244 K and 225–227 K) without a common reference. Quantities derived in different ways also disagree: TN appears as 240, 240.4, 243, 243.3 and 244 K, and T3D as 225, 226 and 227 K, with 210 K labelled T3D in one caption.

**Claims affected.** B-08, C-07, C-08, D-02, D-09.

**What would close it.** Magnetization of both specimens; structural and magnetic data on one specimen; a second crystal.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement; SM names scikit-beam.

**What standard practice requires.** Data for the main results in a repository, and analysis code or a complete description.

**Assessment.** Gap. Raw detector images, refinement files and fit scripts are not available, so the processing questions of Topics 3, 4 and 6 cannot be resolved by a reader.

**Claims affected.** All quantitative claims, in particular B-03, C-03, C-09, D-02, D-07.

**What would close it.** Deposit of reduced and raw data, refinement inputs and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Code or full analysis description | departs | Topics 6, 8 |
| P-3 | Uncertainties stated with origin | departs | B-03, C-06; Topic 2 |
| P-4 | Uncertainties propagated | departs | C-04, C-05, B-12; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | Topic 5 (Q scale, binning); SM Figs. 2–3 energy offset noted |
| P-6 | Control where effect absent | departs | D-06 (partial static control); C-09 (baseline); Topic 5 |
| P-7 | Protection against expectation | not enough detail to tell | fit ranges and models not stated as fixed in advance; Topic 2 |
| P-8 | Alternatives tested by measurement | departs | B-08, D-04, E-10, F-01; Topic 1 |
| P-9 | Tier-3 evidence strength | departs | B-08, F-01 |
| P-10 | Independent lines of evidence | departs | B-07, C-07, C-08 (single technique per claim) |
| P-11 | Conclusions match results | departs | F-01, F-02, E-04, E-10 |
| P-12 | Values beyond accepted limits | departs | C-03, C-11 (rotation about 3° below accepted value); B-03 (±0.03 K) |
| P-13 | One value per quantity | departs | B-03, B-09, C-03, C-04; Topic 7 |
| P-14 | Numbers recomputable | complies | D-11 (⟨γ⟩ recomputed 1.81); C-03 (rotation recomputed from SM Table I, disagrees with Fig. 3) |
| P-15 | Figures show what text says | departs | C-09 (Fig. 3(c) axis), B-11 (Fig. 2(b)), D-07 (Fig. 4(h)) |
| P-16 | Separate panels show different data | complies | SM Figs. 7–9 and Fig. 4(e–g) panels have different noise and shapes |
| P-17 | Processing steps described | departs | Topics 4, 6 (background filter, baseline, normalization) |
| P-18 | Unprocessed data shown | complies | SM Fig. 4 rocking curves; SM Figs. 7–9 raw g2 |
| P-19 | Robustness to processing choices | departs | B-03, C-09, D-02; Topics 2, 6 |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | B-06, B-07, D-09 (class assignments ignore uncertainties) |
| P-22 | Analysis choices disclosed | complies | percentile ROIs and their ranges stated (SM Sec. I); shown temperatures listed |
| P-23 | Scatter fits measurement noise | departs | C-05, C-02, C-06 (no error bars; derivative dips within scatter) |
| P-24 | Critical-region fitting | departs | B-03, C-06; Topic 2 |
| P-25 | Class assignment against accepted values | departs | B-05, B-06, B-07, C-08 |
| P-26 | L-scans for 2D character | departs | A-04, B-08; Topic 1 |
| P-27 | Speckle resolved, contrast reported | departs | Topic 5 |
| P-28 | Baseline and static fractions treated consistently | departs | D-02, D-07; Topic 6 |
| P-29 | XPCS stability control | complies in part; answered as departs for 100 K | D-06 (static 170–190 K); E-02 (none at 100 K) |
| P-30 | Rietveld esd's, physical ADPs, accepted angles | departs | C-03; Topic 3 |
| P-31 | Local-structure claims from a local probe | departs | A-05, E-10, F-02 |

## Effect on verdicts

No verdict changed. (The Phase 3 verdicts were written with Topics 1–8 already in view; this phase found no further consequence.)
