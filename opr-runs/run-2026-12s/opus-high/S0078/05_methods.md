# Phase 5: Methods deep-dive

## Topic 1: The device data set and how it was sampled

**What the paper does.** More than 50,000 devices on 50 four-inch wafers, accumulated over three years of process optimization, with eight recorded parameters (pp. 19–23). Some wafers were processed off-centre and re-centred by minimizing the azimuthal variance of cluster maps (SI p. 2).

**What standard practice requires.** For observational data, the number of independent units (wafers) per condition, the coverage of the parameter space, and the variables that changed with time but were not recorded (P-20, P-8).

**Assessment.** Gap. The data set is large, which is a real strength: few studies of memristive variability use tens of thousands of devices. But the unit of replication for process effects is the wafer (about 50 in total), the number of wafers per (P, t, O2) condition is not given, and Fig. S2 lists example wafers at 125/50, 125/100, 170/40, 200/32 and 200/62 only. Device positions cover roughly |x|, |y| ≲ 37 mm on a 50 mm-radius wafer (Fig. S2), so r > 40 mm, where much of the radial effect sits, rests on the octagon corners and on re-centred off-centre wafers. Re-centring by minimizing azimuthal variance assumes the radial symmetry the analysis then reports. The Cu interlayer time (1.3–1.9 s), layer thicknesses and calendar date are not among the parameters.

**Claims affected.** B-01, B-04, B-07, B-08, C-11, E-02, E-04.

**What would close it.** A table of wafers per condition with device counts by radius band; Cu time and date added as parameters; a thickness map for at least one wafer per power.

## Topic 2: The clustering pipeline

**What the paper does.** Interpolation to a common grid, exclusion of |V| < 0.1 V, log|I|, per-curve min-max normalization, a 34 × 34 SOM chosen by five rounds of 5-fold cross-validated grid search, and manual aggregation into seven regimes "guided by feature engineering" (pp. 21–22). k-means, spectral clustering and HDBSCAN were tried and rejected (p. 21).

**What standard practice requires.** A stated objective for hyperparameter selection, a cluster-validity or stability check, a data-density (hit) map for SOMs, and robustness to normalization (P-9, P-11, P-24 [C-005, unverified]).

**Assessment.** Sound in its reporting of alternatives tried and of preprocessing, which few papers disclose; the rejected methods are named. Gaps: the CV objective for an unsupervised SOM is not stated; η = 0.01 sits at the edge of its search range (Table I); the aggregation rule is not given; no hit map or null test separates SOM interpolation from real intermediate states (A-05); per-curve min-max normalization of log current amplifies noise in low-current curves (A-06). Rejecting methods because they "failed to produce physically interpretable" clusters (p. 21) selects the method by the expected answer (P-7).

**Claims affected.** A-03, A-04, A-05, A-06.

**What would close it.** The CV objective, a hit-count map, a stability analysis of the class count, and the pipeline run on synthetic discrete classes with matched noise.

## Topic 3: KDE yield estimation and sensitivity analysis

**What the paper does.** One KDE for all devices and one per regime on eight min-max-normalized parameters; Y_c = P_c/P_total; bandwidths by cross-validated grid search on RMS yield error; marginal (ΔY)max per parameter (pp. 23–25, Table II, Fig. 9). Bandwidths are read as sensitivity scales.

**What standard practice requires.** Confidence bands from resampling at the level of the independent unit (wafer), cross-validation grouped by wafer [C-006, abstract], and conditional rather than marginal effects when parameters are correlated (P-21, P-25).

**Assessment.** Gap. The ratio estimator is a reasonable smoother for conditional class probabilities, and the bandwidth optimization is a principled choice. But no uncertainty is given on any yield; whether CV folds were grouped by wafer is not stated (device-level folds would let within-wafer correlation favour small bandwidths, notably for r_wafer); U_sweep, a KDE axis, was set "depending on device behavior" (p. 20), so it is partly an outcome; and Fig. 5 panels may lie where P_total is small. Reading bandwidths as sensitivity scales conflates sensitivity with sampling density.

**Claims affected.** B-01, B-02 (robust to these), B-05, B-06, B-08, C-08, C-11, E-03.

**What would close it.** Wafer-level bootstrap bands on Fig. 5 and 6b; wafer-grouped CV; P_total shown over the plotted (P, t, r) domain; U_sweep removed or treated as an outcome.

## Topic 4: The inverse step (CIC parameter sets)

**What the paper does.** Assigns one CIC parameter set per regime and treats (n_VO, n_Cu) as reconstructed defect states (p. 9, pp. 25–26), from [32].

**What standard practice requires.** An inverse problem needs an objective, a fit, parameter uncertainties and an identifiability analysis (P-26).

**Assessment.** Gap, and the most consequential one. [32] (C-001) chose the sets by hand ("representative, physically motivated"), co-varied nine parameters, held n_Cu constant over four regimes by stated assumption, and chose the V_O ranges with this paper's radial result in view. Fig. 6a and Eq. 1 then display this choice as a finding, and ⟨n_VO⟩ is a fixed relabelling of the yields. The paper does say the CIC variables are "effective latent descriptors … rather than direct physical concentrations" (p. 26), which is a fair caveat, but the abstract's "inverse modeling identifies" and "strongly coupled to … Cu redistribution" go beyond it.

**Claims affected.** C-01, C-03, C-04, C-05, C-06, C-07, C-10, D-06, E-01, E-09.

**What would close it.** Fit the CIC model to each centroid (or to individual curves) with uncertainties and report the joint posterior of n_VO and n_Cu; or drop the inference language.

## Topic 5: The plasma simulation

**What the paper does.** 2D/3V PIC-MCC with hybrid neutral transport, a three-site surface-coverage model, self-consistent target poisoning, SEE and an ML sputtering surrogate (pp. 26–27); one condition (5 % O2, 0.5 Pa, V_rf = 250 V). Deposition rate too low by ≈ 10×; Γ_Si taken from experiment (p. 13).

**What standard practice requires.** Validation against measured deposition-rate and composition profiles, and runs at the experimental conditions being interpreted (P-27 [C-007, unverified]).

**Assessment.** Sound in physics content: a self-consistent kinetic discharge model with surface chemistry is far more than a typical process paper offers, and the paper reports its tenfold rate discrepancy openly. Gaps: one condition only, with no mapping from V_rf to 125/200 W, so no power or time dependence is simulated; the composition profile is not checked against measurement and, by the paper's own flux-balance description, should be sensitive to the Si-flux error (D-03); the radial Si-flux profile is not shown; O− flux and energy at the substrate are not reported although O− is simulated [C-004].

**Claims affected.** D-01, D-03, D-09, E-04.

**What would close it.** Simulations at the two experimental powers, with the sputter yield calibrated to the measured rate; measured x(r) by XPS/RBS on one wafer per power; the O− IEDF at the substrate.

## Topic 6: The MD simulations

**What the paper does.** ReaxFF/ZBL bombardment of SiOx (x = 1.0–2.0, Δx = 0.1) at ≈ 35 eV, flux ratio 0–1 (41 log samples), 1 ps impact + 1 ps relaxation per ion, defect detection by cutoffs and a cone test, weak Gaussian smoothing of the maps (pp. 28–30). A robustness check with 90 ps further equilibration is reported, with deviations of 0.01–19 % for structure and up to 167 % for stress (SI p. 10).

**What standard practice requires.** Ion energies and fluxes matched to the plasma model, replicas for statistical scatter, and descriptor robustness to cutoffs (P-28, P-11).

**Assessment.** Partly sound. The equilibration check and its candid reporting, including the large stress deviation, are good practice, and the cell density recomputes correctly (2.24 g cm⁻³ at x = 2, D-08). Gaps: 35 eV is above the 15–28 eV the plasma model gives (D-10); one sequential structure series with no replicas; the V_O descriptor is the least robust structural quantity (19 % change); stress is quoted to 0.01 MPa despite ≤167 % changes; smoothing of the maps (σ = one Δx step) can soften the apparent sharpness of the x ≈ 1.7 onset.

**Claims affected.** D-05, D-07, D-08, D-09, D-10.

**What would close it.** MD at 15 and 27 eV with three independent structure series per x; maps shown unsmoothed alongside smoothed.

## Topic 7: Consistency between techniques

**What the paper does.** Compares MD n_VO with CIC n_VO (D-06), and the plasma x profile with the MD transition (D-09); averages regime n_VO over yields (C-08).

**What standard practice requires.** Comparisons of the same quantity, in the same units, at matched conditions (P-16, P-17).

**Assessment.** Gap. The averaged ⟨n_VO⟩ in Fig. 6b is a geometric mean, not the arithmetic expectation described (C-08), which changes centre-to-edge contrast from ≈ 3× to ≈ 8×. MD and CIC "V_O" are different quantities by the paper's own statement (p. 26). At matched centre conditions they differ ≈ 6× (D-06), and the radial contrast differs (≤ 2× in MD versus 3–8× reconstructed, D-09). Smaller inconsistencies: the Fig. 8 caption gives x ∈ [0, 1], the axes 1–2; the gas ratio is F_O2/F_total in one place and F_Ar/F_O2 in another; the stress proxy omits the 3/2 factor (D-08); "more than 50,000" against "50,000".

**Claims affected.** C-08, C-11, D-06, D-08, D-09.

**What would close it.** State the averaging; compare MD and reconstructed V_O at matched (x, Γ ratio) per radius with uncertainties; fix the caption and notation.

## Topic 8: Availability of data and code

**What the paper does.** "available from the corresponding author upon reasonable request" (p. 30); no code statement. CIC parameter sets are in [32] (public on arXiv).

**What standard practice requires.** Data and code for the main results in a repository (P-1, P-2).

**Assessment.** Gap. The analysis (SOM, aggregation, KDE) depends on choices that cannot be reproduced from the text alone; I–V data, labels and process parameters are not deposited.

**Claims affected.** All of groups A and B.

**What would close it.** Deposit the curves, labels, wafer coordinates and process parameters, and the analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 8 |
| P-2 | Code or full analysis detail | departs | Topics 2, 8 |
| P-3 | Uncertainties on quantities | departs | B-05, B-06, C-04, C-11; Topic 3 |
| P-4 | Uncertainty carried through | departs | C-08, D-03, D-06; Topic 7 |
| P-5 | Electrical measurement described | complies (with deferral to [31]) | p. 20; Topic 1 |
| P-6 | Null comparison for process effects | not enough detail to tell | B-01, B-08 (gas ratio acts as an informal null) |
| P-7 | Analysis choices independent of expectation | departs | A-03, C-01, C-03; Topics 2, 4 |
| P-8 | Ordinary alternatives tested | departs | B-04, E-02, E-04 |
| P-9 | Processing steps described | complies | A-01; Topic 2 |
| P-10 | Unprocessed data shown | departs (normalized curves only; absolute currents not shown) | A-06 |
| P-11 | Robustness to processing choices | departs | A-05, A-06, D-07; Topics 2, 6 |
| P-12 | Evidence proportional to claims | departs | E-01, E-09 |
| P-13 | Independent lines of evidence | departs (no thickness, composition or Cu measurement) | C-06, D-09, E-04 |
| P-14 | Conclusions matched to results | departs | E-01, E-06, E-09 |
| P-15 | Values beyond limits | complies (none found; D-10 energy exceeds the model's own range) | D-08, D-10 |
| P-16 | Same samples and values throughout | departs (minor) | Topic 7 |
| P-17 | Numbers recompute | departs in part (Eq. 1 coefficients; ⟨n_VO⟩ averaging); 5√n and cell density recompute | A-07, C-04, C-08, D-08 |
| P-18 | Figures show what text says | departs in part | B-05, B-06, C-11, D-05 |
| P-19 | Separate panels show different data | complies (Fig. 4c panels, Fig. S2 wafers differ) | — |
| P-20 | Independent units stated | departs | B-08; Topic 1 |
| P-21 | Effect sizes with uncertainties | departs | Topic 3 |
| P-22 | Analysis choices disclosed | complies in part (rejected methods named; example selection not stated) | Topic 2 |
| P-23 | Scatter fits the measurement | not enough detail to tell (smooth KDE surfaces; no raw yields shown) | Topic 3 |
| P-24 | Cluster null or stability test | departs | A-05; Topic 2 |
| P-25 | Wafer-grouped cross-validation | not enough detail to tell | Topic 3 |
| P-26 | Identifiable inverse step | departs | C-01, C-03; Topic 4 |
| P-27 | Plasma model validated and run at experimental conditions | departs | D-03, D-09; Topic 5 |
| P-28 | MD at simulated energies, with replicas, O− considered | departs | D-07, D-10; Topic 6 |

## Effect on verdicts

No verdict changed.
