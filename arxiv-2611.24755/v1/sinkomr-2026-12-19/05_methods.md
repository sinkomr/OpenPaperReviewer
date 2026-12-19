# Phase 5: Methods deep-dive

## Topic 1: Synthetic data and the forward model

**What the paper does.** Patterns come from a grain-resolved kinematic simulator ([26]; Sec. 4.1, 6.1, 6.2) with the instrument's geometry, a Kα1/Kα2 doublet, Poisson noise at a 150 s exposure, lognormal GSDs with σ_lnD = 0.25, a fibre-plus-random texture and a recovery benchmark that matches fitted components to a known catalogue (Sec. 6.5). Relative intensity is set by volume, structure factor, polarization and excitation weight from [27]. Spots are rendered with a Voigt radial and Gaussian tangential profile and ellipsoidal grain shape, while the fit uses paired Gaussians (p. 8).

**What standard practice requires.** A simulation study for a new estimator should vary the data-generating process away from the model the estimator assumes (spot shape, noise, GSD form, intensity law) and report replicate scatter [C-004 follows this practice with several competing algorithms and experimental data].

**Assessment.** Gap and sound. Sound: the benchmark compares against a known catalogue, with a defined matching tolerance, the geometry follows the instrument and the simulation includes shape and profile differences from the fit model (the spot profile is not identical). Gap: the intensity-volume law in the simulator and in the inversion is the same ([27]), so the synthetic tests do not probe its validity; one GSD family; one realization per condition (except Fig. 3); the flux and exposure (5.1 × 10^6 photons/s, 150 s) differ from the instrument values in [23] without explanation; grain size is independent of orientation by construction.

**Claims affected.** B-04, B-06, C-01, C-02, C-07, C-13.

**What would close it.** Data generated with a different intensity law or an added mismatch (absorption, extinction, wider spot profile), a σ_lnD and bimodal sweep, replicates, and a size-orientation correlated texture.

## Topic 2: Bayesian model, priors and sampler

**What the paper does.** A joint likelihood on native counts with a shared three-population lognormal intensity prior, a spatial count prior with ρ = 0.005 and α_c = 1, a mixed zero/exponential background, RJMCMC with seven move types, two chains, a stopping rule on the root-mean-square MCSE of histogram bars below 0.003 (Sec. 6.3, 6.4).

**What standard practice requires.** Prior sensitivity, multi-chain diagnostics and posterior summaries with uncertainty [Gelman & Rubin 1992, C-009; Vehtari et al. 2021, C-010]; fixed-width MCSE criteria are an accepted precision rule [C-005]. The RJMCMC multi-emitter method was developed by [18] (C-004).

**Assessment.** Gap and sound. Sound: the model is specified in enough detail to implement (priors, move set, acceptance ratio, budgets), chains start from an empty and a non-empty catalogue, and the stopping rule is a standard precision criterion. Gap: the intensity-population bounds (m_min, m_max) and recipe constants are "supplied" and their values and influence are not reported; MCSE precision is not between-chain agreement; only the posterior mean histogram is shown, with no credible intervals although the paper is Bayesian; the run time is not given (the parent method took hours for a data set of modest size, C-004).

**Claims affected.** B-01, B-02, B-03, F-01.

**What would close it.** The bounds used for each fit, results under widened bounds and altered ρ, α_c, a between-chain diagnostic, GSD credible bands in Figs. 2-5, and wall-clock times.

## Topic 3: Intensity-to-size conversion and calibration

**What the paper does.** Integrated intensity (both doublet lobes) → apparent volume by lookup table C_h(V) from the partiality model of [27] (Eq. 8), → spherical-equivalent diameter (Eq. 7). C_h depends on exposure, structure factor, wavelength, an angular parameter B and an angular offset distribution P(η|η0) (Sec. 6.6).

**What standard practice requires.** An absolute intensity calibration with an uncertainty propagated into the derived quantity (JCGM 100, the uncertainty card), and, for an intensity-to-volume mapping, an independent test on a specimen of known volumes (P-15, C-002).

**Assessment.** Gap. The values of B, P(η|η0), the flux calibration and the structure factor used for the experimental patterns are not given. The sensitivity is mild for the size (D ∝ V^1/3: a 30 % calibration error gives a 9 % error in D), so calibration alone cannot explain the factor of about 7 in D at 0.7 at.% (calculation), but it would shift well-matched cases by several per cent and is not carried into any figure. Partiality for stationary grains in a convergent beam depends on instrument parameters that are not described in the paper.

**Claims affected.** B-04, B-05, C-07, D-07, D-08.

**What would close it.** An uncertainty budget for D, the parameter values for the experimental fits, and a test on known volumes.

## Topic 4: Experimental XRD data

**What the paper does.** Four patterns (0.7, 3, 4, 5 at.% Ti) from the instrument of [23], 370 µm spot, 200 µm foils, taken "as part of a larger high-throughput study" optimized for lattice parameters, not for recovery (p. 4-5). The {1 1 1} ring is analysed with spots counted per sample (4,484, 2,177, 3,643, 740).

**What standard practice requires.** For a method test on real data: the exposure, the fitted azimuthal range, treatment of detector gaps (visible as white lines in Fig. 5a-d), the fitted response width for real spots, phase identification (the same instrument paper reports Cu4Ti and broadened peaks in the Ti-rich foils, C-001) and a texture measure.

**Assessment.** Gap. None of these is stated for the experimental fits. The patterns show the tested material at a spot-limited gauge volume (about 2.2 × 10^7 µm³, calculation), and one pattern per composition is shown.

**Claims affected.** D-02, D-04, D-05, D-07, D-08, F-01.

**What would close it.** The listed parameters, the phase content and texture of each foil, and several patterns per composition.

## Topic 5: EBSD reference and the 3D to 2D conversion

**What the paper does.** Cu/Ti foils were polished and ion-milled; EBSD with step 0.01-2 µm, 15° HAGB threshold, area-weighted equivalent-circle diameters in 2.45 µm bins; XRD volume-weighted GSD converted by a sphere-section transform (p. 5, 8, 13).

**What standard practice requires.** Report the grain definition including twin handling, pixel-per-grain minimum, mapped area and grain count; check the EBSD map is representative of the XRD gauge volume and the same position (P-26, P-28; Humphreys 2001, C-011); state the uncertainty of the conversion for non-spherical grains (P-27).

**Assessment.** Gap and sound. Sound: sample preparation is thorough (mechanical + ion milling), the 15° threshold and the equivalent-circle diameter are stated, the conversion is the standard Wicksell construction with the weights stated. Gap: no grain counts or area; a single map per sample; positions on a compositional gradient not matched in the text; twin handling not stated; EBSD histogram clipped at the axis limit in Fig. 5e; no uncertainty for the EBSD distribution.

**Claims affected.** D-01, D-07, D-08.

**What would close it.** Grain counts and mapped areas, bootstrap intervals for the EBSD histograms, and matched positions.

## Topic 6: Statistics, replication and uncertainty

**What the paper does.** One pattern per synthetic condition (five at 10-40 µm); RMSE between histograms as the single performance measure, with unstated bin counts; no intervals on recovered distributions; "agreement" with EBSD stated qualitatively.

**What standard practice requires.** Replicates, intervals on the performance measure, and a stated criterion for success (P-20, P-21, P-23).

**Assessment.** Gap. RMSE depends on bin width and histogram support, so values are comparable only within the paper; differences such as 0.0070 to 0.0106 (Fig. 2k, l) cannot be separated from realization scatter.

**Claims affected.** C-01, C-02, C-03, C-08, C-13, E-01, D-07.

**What would close it.** 20-50 independent realizations per condition with the median and interquartile range of the RMSE, and a defined success threshold.

## Topic 7: Availability

**What the paper does.** Names the analysis code ("grainsize-xrd version 0.2.0") and cites a GitHub repository for the simulator; no data or code availability statement.

**What standard practice requires.** Data and code with identifiers or a stated reason [Wilkinson et al. 2016; Munafò et al. 2017, the availability card].

**Assessment.** Gap. The model description in Sec. 6.3-6.4 is detailed, which helps reimplementation, but data and the analysis code are not located.

**Claims affected.** None directly.

**What would close it.** A repository with versioned code and the synthetic and experimental patterns and EBSD maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis detail | departs (detailed description, no location) | Topic 7 |
| P-3 | Uncertainty on reported quantities | departs | claims C-13, D-07; Topic 6 |
| P-4 | Calibration uncertainty carried through | departs | B-04; Topic 3 |
| P-5 | Calibration of instruments described | departs | B-04, B-06; Topics 3, 4 |
| P-6 | Control or benchmark for real data | departs (EBSD is the only benchmark) | D-02, D-08 |
| P-7 | Alternatives to interpretation tested | departs | C-11, D-02, D-04, D-05 |
| P-8 | Every processing step described | departs | B-02; Topics 2, 4 |
| P-9 | Unprocessed data shown | complies in part (patterns shown, fits not) | Fig. 5; Topic 4 |
| P-10 | Robustness to processing choices | departs | B-02; Topic 2 |
| P-11 | Evidence for tier-3 claims | departs | B-04, C-07 |
| P-12 | Independent lines of evidence | complies in part (EBSD only) | C-07, D-07, D-08 |
| P-13 | Conclusions matched to results | departs | A-02, F-01, F-04, E-03, E-04 |
| P-14 | Values beyond established limits | complies (none found; recovered diameters up to 85 µm are within the spot size) | C-07 |
| P-15 | Independent test of intensity-volume relation | departs | B-04; Topic 3 |
| P-16 | Same values everywhere | departs (spot size 250/370/510 µm, exposure 1-10/30/150 s, flux) | B-06, B-07, F-02 |
| P-17 | Numbers recomputable | complies in part (C-05 consistent; 22 % not shown) | C-05, D-04 |
| P-18 | Figures show what text says | departs in part (RMSE of pooling not shown; "b, f, j" panel reference) | C-06, C-08, C-09 |
| P-19 | Separate measurements show different data | complies (Fig. 4e repeats the 8 µm, 1 MRD case of Fig. 2k without saying so; cosmetic) | Fig. 2k, 4e |
| P-20 | Number of independent samples/realizations | departs | C-01, C-02, D-07; Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | C-13, D-07; Topic 6 |
| P-22 | Analysis choices disclosed | departs (choice of four compositions, bounds) | D-08; Topic 2 |
| P-23 | Scatter fits the measurement | not enough detail to tell | Fig. 3, 4; Topic 6 |
| P-24 | Multi-chain convergence diagnostics | departs (MCSE only) | B-03; Topic 2 |
| P-25 | Robustness to misspecification, replicates | departs | B-01, C-01; Topic 1 |
| P-26 | EBSD grain definition and statistics | departs in part (threshold stated; counts, area, twins not) | D-07; Topic 5 |
| P-27 | Stereological conversion tested for shape | departs | D-01; Topic 5 |
| P-28 | XRD and EBSD sample the same material | not enough detail to tell | D-02, D-07; Topics 4, 5 |

## Effect on verdicts

No verdict changed.
