# Phase 5: Methods deep-dive

## Topic 1: µSR measurements in three geometries on the same crystals

**What the paper does.** ZF, TF (40 mT to 1 T) and LF (0.075-200 mT) µSR on samples A-C at FLAME (dilution refrigerator, 40 mK-2 K), ZF on D, and a ZF repeat of B at VMS (Sec. II). Exponential rates ΛZF, ΛTF, ΛLF extracted with musrfit; the fit functions, background treatment and geometry are in the SI (Sec. II).

**What standard practice requires.** Separation of nuclear and electronic relaxation, LF to classify static vs dynamic fields, and a measured background from muons stopping outside the sample (T-NMR-MUSR items 5, 6, 7; P-24-P-26). In TF, how the nuclear Gaussian and the exponential are combined and how correlated they are.

**Assessment.** Sound in design, gap in disclosure. Measuring ZF and 80 mT TF on the same crystal in the same cryostat is a well-chosen control (C-01, C-06), and the LF scan in the normal state is the standard test (E-02). But the spectra, fit functions, background fractions and the treatment of the Gaussian term are not in the main text and the SI was unavailable, so the extraction of Λ cannot be checked (P-14, P-15, P-25, P-26). Below TΛ, LF data exist only in the superconducting state, where the paper itself notes that geometrical barriers distort the field distribution; the smallest LF (0.075 mT) already gives a larger Λ than ZF at 50 mK and 1 K (E-03), which suggests the LF data below Tc are not a clean decoupling test.

**Claims affected.** C-01, C-06, C-08, E-03, F-08.

**What would close it.** Representative raw asymmetry spectra (ZF, TF 80 mT, LF) with fits; the full fit function and parameter table including background fraction and Gaussian rate; LF data below TΛ without superconductivity.

## Topic 2: Extraction of TΛ with Eq. (1)

**What the paper does.** Fits Eq. (1) with n fixed at 2.5 for all data, to reduce correlations; free-n fits said to be consistent (Sec. III.B; SI). Applies the same form to literature data for Fig. 1, "where possible" (Sec. I).

**What standard practice requires.** Disclosure and sensitivity analysis of fixed parameters (T-MODEL-FITTING items 2, 6, 7; P-52, P-54, P-55), and a common, documented procedure when refitting others' data (P-19).

**Assessment.** Gap. The choice is disclosed, but the effect of n on TΛ is not shown and the quoted ±0.05-0.07 K omits it (B-03). For samples A and C the separation of TΛ from Tc is visible without any fit (B-01), so the gap does not change that conclusion; for sample B it matters more. The refitting of literature data is undocumented, and some refitted points lie above TΛ = Tc, which indicates the scale of refit uncertainty (B-04, B-05). The comparison of ZF and TF onsets is robust to n because both use the same n (C-02). Fig. 1 stars do not all match Table I (B-07).

**Claims affected.** B-01, B-03, B-04, B-05, B-07, C-02.

**What would close it.** A table of TΛ vs n; a description of the literature refit (data sources, fixed parameters, uncertainties); a corrected Fig. 1.

## Topic 3: Superconducting boundary (Tc and Hc2∥c)

**What the paper does.** Tc from the χ'' peak (A-C) and from Ref. [16] (D); Tc(H) from the onset of σTF and the Bint shift in ZFC/FC TF-µSR; WHH fits constrained by Tc-scaling from Ref. [30] (Sec. III.A, Fig. 2).

**What standard practice requires.** Stated criteria and agreement between probes (CL-SUPERCONDUCTIVITY items 4, 5; P-28, P-29); uncertainties of extrapolated values that include the extrapolation (P-22).

**Assessment.** Sound, with a minor gap. Criteria are stated; TF-µSR and ac-susceptibility points agree and match published Hc2∥c(T) (A-05; Kittaka et al. [C-008] use µ0Hc2∥c = 0.075 T for a 1.5 K crystal). The ±0.1 mT Hc2(0) uncertainties understate the extrapolation from ~0.3 K (A-04), but the 6-13.5 mT margin to 80 mT is comfortable, and Fig. 4 independently shows no vortex contribution at 80 mT (A-06). Sample D's Tc is imported and could not be confirmed (A-02).

**Claims affected.** A-02, A-04, A-06.

**What would close it.** Tc(H) at 70-80 mT measured to the base temperature; Tc of sample D measured on the specimen.

## Topic 4: Thermometry and sample environment

**What the paper does.** Dilution refrigerator in weak-thermal-link mode, 40 mK-2 K; VMS 3He cryostat for a repeat (Sec. II). Field geometry H ∥ c; ZFC and FC protocols for Tc(H). No statement on thermometer calibration, magnetoresistance correction up to 1 T, equilibration time, zero-field compensation, or how crystals were mounted.

**What standard practice requires.** T-CRYOGENICS-THERMOMETRY items 1, 2, 6, 7 (P-43-P-46); T-SAMPLE-ENVIRONMENT items 1, 2, 4 (P-57-P-59).

**Assessment.** Gap in disclosure, partly compensated internally. The key comparison (TΛ vs Tc) is protected against a thermometer offset because TF-µSR Tc(H) in the same cryostat extrapolates to the ac-susceptibility Tc (Fig. 2), and because ZF and TF onsets are measured in the same setup (C-02). Magnetoresistance of the thermometer at 0.5-1 T could shift the high-field temperature scale (D-03), which is not addressed. Mounting strain is not discussed, although Ref. [30] v1 [C-001] attributes one zero-pressure TΛ < Tc case to residual strain (B-01).

**Claims affected.** B-01, D-03.

**What would close it.** Thermometer type, location and calibration; field correction; mounting method; a statement on residual strain.

## Topic 5: Sample characterization and impurity phases

**What the paper does.** Four crystals from four rods (Sec. II). ac susceptibility for Ru inclusions (Fig. S3) and dc magnetization for 113/327 phases (Fig. S4) on "pieces cut from the same growth rods" (Sec. IV.B.3). Impurity levels quoted for sample A (600 ppm, 1.3%).

**What standard practice requires.** Characterization on the specimens measured, with detection limits and normalization (T-CRYSTAL-GROWTH items 6-8; T-MAGNETOMETRY items 2, 4, 5; CL-EXOTIC-GROUND-STATES items 2, 4; P-32, P-33, P-37-P-42).

**Assessment.** Gap. All characterization data are in the unavailable SI, and the impurity measurements were not made on the µSR specimens. The impurity-correlation argument uses three samples (F-07). Independent preparations (four rods) are a strength (P-61). Defect density, the quantity the paper's preferred explanation turns on, is not measured (F-08).

**Claims affected.** A-03, F-05, F-06, F-07, F-08.

**What would close it.** SI figures; impurity and defect characterization on the µSR crystals; a sample series with controlled defect density.

## Topic 6: Calculations (muon site, barriers, nuclear relaxation)

**What the paper does.** CASTEP + MuFinder site search confirming Ref. [45]'s site; hopping barriers with zero-point corrections; Monte Carlo nuclear relaxation (Sec. IV.A; Figs. 7, S12-S15). The use-of-AI statement says analysis and plotting scripts for the calculations were written with an AI tool and checked by the authors (Sec. II).

**What standard practice requires.** Functional, convergence, supercell and a test that could falsify the interpretation (T-FIRST-PRINCIPLES-EVIDENCE items 1-3, 7; P-47-P-50); a simulation validated against data (P-56).

**Assessment.** Sound for the site (matches Ref. [45], C-005, F-01); not checkable for barriers and nuclear simulation (F-02, F-03). The calculations do not test the muon-induced scenario that Sec. IV.B.4 leaves open, although Ref. [45] (C-005) already argues muon-induced fields are unlikely in Sr2RuO4.

**Claims affected.** F-01, F-02, F-03, F-08.

**What would close it.** SI calculation details; the simulated nuclear polarization overlaid on measured spectra.

## Topic 7: Replication across samples and comparison with the literature

**What the paper does.** Four crystals (three for TF/LF) from different rods; the TΛ < Tc result is replicated in all; Fig. 1 compares with ~20 literature points.

**What standard practice requires.** Yield, independent preparations, sources of variation, comparison with inter-laboratory spread (T-REPRODUCIBILITY-ACROSS-SAMPLES items 1-3, 6; P-60-P-63).

**Assessment.** Sound for internal replication (4 of 4; independent rods). Gap for generalization: all tested crystals are in the minority with TΛ < Tc, and no crystal with TΛ ≈ Tc was tested at 80 mT, so the comparison with the literature cannot tell whether the normal-state channel is generic (G-01). The literature refit is undocumented (Topic 2).

**Claims affected.** B-04, B-05, C-06, G-01, G-04.

**What would close it.** The 80 mT test on a crystal with TΛ ≈ Tc.

## Topic 8: Availability

**What the paper does.** Data "available within the Article and its Supplementary Information" and on request; no repository, no code (Data availability).

**What standard practice requires.** C-AVAILABILITY items 1, 2 (P-1, P-2).

**Assessment.** Gap. The SI is not posted with the arXiv version, and raw µSR data (which PSI normally archives) are not linked. Many claims could not be evaluated for this reason (A-02, A-03, B-02, B-03, F-02, F-03, F-05, F-06).

**Claims affected.** As listed.

**What would close it.** Posting the SI with the preprint and depositing the µSR run files and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 8 |
| P-3 | Same value everywhere | departs | B-07; A-02 |
| P-4 | Numbers recomputable | complies | C-03; F-04 |
| P-5 | Figures match text | complies | B-07 (stars), C-01, D-02 |
| P-6 | Separate data per panel | complies | C-01 |
| P-7 | Control where effect absent | complies | C-06 (80 mT); G-01 (not on TΛ ≈ Tc samples) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 2 |
| P-9 | Alternatives tested by measurement | departs | C-05, F-08, G-03 |
| P-10 | Tier-3 evidence strength | departs | C-06, G-01 |
| P-11 | Independent lines of evidence | complies | C-01; Topic 1 |
| P-12 | Conclusions matched to results | departs | G-01, G-03, E-03 |
| P-13 | Values beyond limits | complies | none found |
| P-14 | Processing steps described | not enough detail to tell | Topic 1 |
| P-15 | Unprocessed data shown | departs | Topic 1 |
| P-16 | Robust to processing | not enough detail to tell | B-03; Topic 2 |
| P-17 | Sample size stated | complies | Topic 7 |
| P-18 | Effect sizes with uncertainties | complies | B-01, C-02 |
| P-19 | Analysis choices disclosed | departs | B-04 (literature refit) |
| P-20 | Scatter vs uncertainty | complies | B-01 (sample B noted) |
| P-21 | Uncertainty stated | complies | A-01, Table I; C-03 amplitudes lack errors |
| P-22 | Uncertainty propagated | departs | A-04 |
| P-23 | Calibration described | departs | Topic 4 |
| P-24 | Nuclear vs electronic; LF static/dynamic | complies | E-02; departs below TΛ, E-03 |
| P-25 | Background subtraction | not enough detail to tell | Topic 1 |
| P-26 | TF field-distribution model | not enough detail to tell | C-01, D-01 |
| P-27 | Muon site | complies | F-01 |
| P-28 | Tc definition and probe agreement | complies | A-01, A-05 |
| P-29 | Critical-field criterion | complies | A-04, A-06 |
| P-30 | Which phase superconducts | not enough detail to tell | F-05 |
| P-31 | Magnetic state static and bulk | departs | E-03, F-08 |
| P-32 | Signal from main phase | not enough detail to tell | F-07, F-08 |
| P-33 | Disorder quantified | departs | F-08 |
| P-34 | Transition vs crossover | departs | C-05 |
| P-35 | Thermodynamic signature at onset | not applicable | the paper argues there is none; G-04 |
| P-36 | Width intrinsic or inhomogeneous | departs | B-05 |
| P-37 | Homogeneity | not enough detail to tell | A-03 |
| P-38 | Single grain | not enough detail to tell | A-03 (Laue in SI) |
| P-39 | Checks on measured specimen | departs | F-06, A-02 |
| P-40 | Magnetization background | not enough detail to tell | F-06 |
| P-41 | Detection limit | not enough detail to tell | F-05, F-06 |
| P-42 | Normalization to impurity fraction | not enough detail to tell | F-06 |
| P-43 | Thermometer calibration | not enough detail to tell | Topic 4 |
| P-44 | Sample at thermometer temperature | complies | B-01 (internal Tc consistency) |
| P-45 | Thermometer in field | not enough detail to tell | D-03, Topic 4 |
| P-46 | Equilibration time | not enough detail to tell | Topic 4 |
| P-47 | DFT functional | not enough detail to tell | F-02 |
| P-48 | DFT convergence | not enough detail to tell | F-02 |
| P-49 | Structural model | not enough detail to tell | F-01 |
| P-50 | Calculation tests interpretation | departs | F-08 (muon-induced scenario untested) |
| P-51 | Model form justified | complies | Eq. (1) phenomenological, disclosed; D-03 high-field caveat |
| P-52 | Parameter correlations | departs | B-03 |
| P-53 | Residuals shown | departs | Topic 2 |
| P-54 | Fixed parameters, sensitivity | departs | B-03 |
| P-55 | How fit uncertainties obtained | not enough detail to tell | A-04, B-03 |
| P-56 | Simulation validated | not enough detail to tell | F-03 |
| P-57 | Field at sample, ZF compensation | not enough detail to tell | Topic 4 |
| P-58 | Thermal/field history | complies | Fig. 2 (ZFC/FC stated) |
| P-59 | Residual strain | departs | B-01, Topic 4 |
| P-60 | Yield | complies | 4 of 4, Topic 7 |
| P-61 | Independent preparations | complies | four rods, Topic 7 |
| P-62 | Variation tied to sample properties | departs | F-07 (three samples, other pieces) |
| P-63 | Comparison with inter-lab spread | departs | B-04, B-05, G-01 |

## Effect on verdicts

No verdict changed.
