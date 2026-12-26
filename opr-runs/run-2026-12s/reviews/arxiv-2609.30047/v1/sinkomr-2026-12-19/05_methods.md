# Phase 5: Methods deep-dive

## Topic 1: The device dataset and its electrical characterization

**What the paper does.** About 50,000 devices on 50 four-inch wafers, made over three years of "empirical process optimization", with P = 100–200 W, t_SiOx = 32–145 s, O₂ fraction 5–25 %, Cu time 1.3–1.9 s, device areas 100–2500 µm² (pp. 19–20). I–V sweeps on an HP 4156A with step times 0.1–1 s, amplitudes 1–1.8 V and degradation times of 3 days to 3 months (pp. 20–21). Details are deferred to [31].

**What standard practice requires.** A statement of the unit of replication and of what was held fixed, with data and procedures sufficient to repeat the work (C-012, FAIR principles, abstract). For a dataset accumulated over three years from process development, the order of runs, the recorded settings of every step and the measurement protocol of each wafer should be tabulated.

**Assessment.** Gap. The dataset is large and covers a wide process space, which is a strength for a descriptive map. Missing: layer thicknesses and rates, process pressure and gas flows, the number of wafers and devices per (P, t) condition, how many curves per device, which cycle and sweep branch were clustered, compliance current, step size, and the wafer run order. Cu deposition time varies by ±19 % and is not among the eight variables of the yield model (p. 23).

**Claims affected.** A-01, B-02, B-03, B-07, F-02.

**What would close it.** A table of wafers with all recorded settings (including Cu time and layer thicknesses) and protocol, and the raw data in a repository.

## Topic 2: Preprocessing of the I–V curves

**What the paper does.** Voltage normalized by the sweep amplitude; the window |V| < 0.1 V removed; the logarithm of |I|; each curve min–max normalized to 0–1; 103-point curves interpolated linearly to 203 points (pp. 21–22).

**What standard practice requires.** Each step described with its parameters, raw and processed data shown together, and the features a claim rests on shown to survive other choices (checklist items P-9 to P-11).

**Assessment.** Partly sound, with gaps. The steps are listed and the voltage normalization and logarithm are reasonable for currents spanning nine decades. Gaps: (i) min–max scaling after the logarithm turns noise-floor curves into full-range traces (Fig. 4c, Fig. S1), so the largest class (capacitive: 28–53 % of devices at the wafer centre, Fig. 5) is a class of curves whose normalized shape is noise; (ii) the window |V| < 0.1 V removes the zero-crossing region that the companion paper uses to identify capacitive behaviour (C-001, Section 8); (iii) "subsampling (i.e., piecewise linear interpolation)" of 103-point curves to 203 points is an upsampling and so adds no information, which matters when curves of different protocols are compared; (iv) no raw curves are shown beside normalized ones, and the absolute current and the sweep amplitude of each class are not given; (v) no test of other choices.

**Claims affected.** A-08, A-11, A-05, C-02.

**What would close it.** The unnormalized current level and the sweep protocol for each class, and a repeat of the clustering with a noise-robust treatment of the low-current curves.

## Topic 3: SOM clustering and the seven regimes

**What the paper does.** A 34 × 34 rectangular SOM (MiniSom), Euclidean distance, η = 0.01, σ = 10, 10⁵ iterations; hyperparameters by "five consecutive 5-fold cross-validated grid searches" with no named metric; neuron count by a heuristic; other methods "failed to produce physically interpretable" clusters; the neurons aggregated into seven regimes "guided by feature engineering" (pp. 21–22).

**What standard practice requires.** A stability analysis and a stated criterion for the number of clusters (C-008, abstract: the stability method selects the number of clusters whose results are most stable); the SOM's topological ordering is imposed by the method, so claims about continuity need a test that the SOM cannot pass by construction.

**Assessment.** Gap. A SOM is a reasonable exploratory tool for 50,000 curves, and the paper reports the hyperparameters and the search ranges in Table I, which is more than many papers do. Two of the three chosen values sit at the edges of the search ranges (η at the lower edge, t at the upper edge). The choice of method by interpretability, the hand aggregation into seven regimes without a criterion, and the lack of a stability test leave the taxonomy and the "continuum" interpretation untested.

**Claims affected.** A-02, A-03, A-04, A-06, A-09, A-10.

**What would close it.** Stability of the regime assignment across seeds, map sizes and σ; the aggregation rule stated; the number of regimes justified by a criterion.

## Topic 4: Yield estimation and the sensitivity analysis

**What the paper does.** Yield Y(x) = P_cluster(x)/P_total(x) from kernel density estimates in eight normalized variables, exponential kernel, bandwidths from cross-validated grid search on held-out data; a sensitivity analysis from the maximum yield change per variable with the others "marginalized" (pp. 23–25, Fig. 9, Table II).

**What standard practice requires.** A conditional probability estimated from kernel densities has bias and variance that depend on the effective number of independent points (C-009, one-sentence abstract that does not state the point, unverified; C-013, metadata); for effects of wafer-level settings the effective sample is of the order of the number of wafers in the kernel window. Interval estimates should resample the unit of replication (the wafer).

**Assessment.** Partly sound, with a gap. The ratio-of-densities form handles the very uneven sampling of the process space in a transparent way, and the bandwidths are chosen against held-out data, which is a correct way to avoid overfitting. Missing: the held-out error itself; any uncertainty on yields or on Fig. 9; the marginalization weights; interactions; the variables left out (Cu time, thicknesses, pressure); and the fact that the sensitivity depends on the ranges chosen. The "Nyquist–Shannon" sampling density of the evaluation grid is a grid-resolution choice and is not related to estimation accuracy.

**Claims affected.** B-01, B-04, B-05, B-07, B-09, C-08, C-09, C-10, E-02.

**What would close it.** Wafer-level bootstrap bands on Fig. 5 and Fig. 9, held-out errors, and the sensitivity repeated with Cu time and thickness included.

## Topic 5: Inverse device modelling

**What the paper does.** Each regime is assigned effective n_VO and n_Cu from a one-dimensional cloud-in-a-cell model "retrieved" by reconstructing I–V curves (Section II B, p. 9; Methods p. 25); details deferred to [32]; a saturating exponential is fitted to the seven pairs; yields weight the seven values to give ⟨n_VO⟩.

**What standard practice requires.** Calling a parameter retrieved or identified needs an estimation procedure, an uncertainty and an identifiability analysis (C-010, abstract: profile likelihood detects structural and practical non-identifiabilities, which show as functionally related parameters), or an independent measurement of the quantity.

**Assessment.** Gap. The model is physically motivated (vacancy drift, Schottky injection, Poole–Frenkel conduction), and the companion paper is open about the Cu state being heterogeneous, the permittivity being an effective quantity and the parameter sets being representative. The step from there to "inverse modeling identifies" a latent descriptor is not supported: values were chosen, with at least nine parameters co-varying per regime (C-001, Tables 2, S3, S4); the Cu plateau is an assumption; the vacancy density range was set from the trend in this paper; the curves compared are min–max normalized; no independent measurement of vacancies or Cu is shown. The statement in the Methods that the quantities are "effective latent descriptors … rather than direct physical concentrations" is a fair limit, but the abstract and the discussion proceed as if the descriptor were measured.

**Claims affected.** C-01 to C-08, A-05, D-08, E-03, E-04, F-01, F-03.

**What would close it.** An identifiability analysis, and a measurement (for example EPR or optical signatures of vacancies; TEM or EDX for Cu) on devices of known regime.

## Topic 6: Plasma simulation

**What the paper does.** A 2D axisymmetric PIC-MCC model with a machine-learned sputter surrogate (trained on TRIDYN) and a surface-site model, at 5 % O₂, 0.5 Pa, 300 K and V_rf = 250 V (pp. 26–27). The simulated deposition rate is about ten times too low; Γ_Si for the MD flux ratio is taken from measured growth rates (p. 13).

**What standard practice requires.** Validation against measured quantities, simulation at the experimental conditions, and a sensitivity analysis of the outputs that are used (C-011, abstract: benchmarking is needed to demonstrate the correctness of a code; here a simulation against measured data is needed to show that it describes the process).

**Assessment.** Gap. The paper states the rate discrepancy and the single condition openly. Missing: any comparison with a measured composition, flux, rate or thickness; the power the simulation represents; runs at the other powers, O₂ fractions and times; a sensitivity run for the Si flux, on which x(r) depends. The steps at r = 20 mm in Fig. 7b,c are not explained.

**Claims affected.** D-01, D-02, D-03, D-04, D-05, E-01, E-02, F-03.

**What would close it.** Measured composition and growth-rate profiles on a wafer, the simulation at the corresponding conditions, and a run with the sputter yield scaled to the measured rate.

## Topic 7: Molecular dynamics of ion bombardment

**What the paper does.** ReaxFF/ZBL MD in LAMMPS of a 1150-Si cell; compositions x = 1.0–2.0 in steps of 0.1 made by removing O at random and annealing; Ar⁺ at 35 eV inserted into a periodic slab with 1 ps propagation and 1 ps relaxation each, for Γ_Ar+/Γ_Si from 10⁻³ to 1; defects by distance and cone-sampling criteria; weak Gaussian smoothing (pp. 28–30). A robustness test in the SI re-equilibrates selected configurations (SI pp. 46–47).

**What standard practice requires.** A force field validated for the defect energetics and structures it is used for (the paper cites [86]), an ensemble of independent cells for statistics, a stated link between simulated dose and film growth, and the sensitivity of the descriptors to the protocol and the defect definitions.

**Assessment.** Partly sound, with gaps. The SI quantifies the protocol sensitivity (3 % to 19 % for most descriptors, and up to 167 % for stress), which is open and useful, and the paper states the methodological bias of static-slab versus growth simulations (SI p. 46). Gaps: one realization per composition; an ion energy (35 eV) that is not that of the plasma simulation (D-06); a static slab in which each ion hits the same near-surface region without new film being deposited; only Ar⁺ ions, while the plasma model includes O⁺₂ and O⁻; the V_O definition depends on cutoffs and is the least robust descriptor (19 % protocol change); smoothing of the maps on the scale of the grid in x; no comparison of the descriptors with measured films.

**Claims affected.** D-06 to D-13, F-03.

**What would close it.** Several independent cells per composition, the MD at the simulated ion energies of the centre and the edge, and V_O with its definition varied.

## Topic 8: Uncertainty, statistics and availability

**What the paper does.** Percent deviations for the regime fits (16.5 %, 17.1 %), a relative error of 2.53 % for Eq. (1), mean deviations in the MD robustness test; no uncertainty on yields, on ⟨n_VO⟩, on the simulated profiles or on the sensitivity values. Data "available from the corresponding author upon reasonable request"; no code (p. 30).

**What standard practice requires.** Uncertainties with their components and propagation (checklist items P-3, P-4), the unit of replication, and archived data and code (C-012).

**Assessment.** Gap. The paper is open about several limits (the rate error, the effective nature of the latent variables, "mechanisms remain to be resolved"). The statistics lack uncertainty on nearly every quantity that carries a headline claim, and the analysis cannot be repeated from the paper because the data and code are not deposited.

**Claims affected.** A-05, B-07, B-09, C-04, C-08, C-09, F-01.

**What would close it.** Deposit the data and the code; give uncertainty from resampling wafers for yields and for ⟨n_VO⟩.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8; A-01 |
| P-2 | Code or repeatable analysis | departs | Topics 3, 4, 8; A-04 |
| P-3 | Uncertainty on quantities | departs | Topics 4, 8; B-09, C-04 |
| P-4 | Uncertainty carried through | departs | Topics 4, 6; D-03, C-08 |
| P-5 | Noise floor, validation | departs | Topics 2, 6; A-08, D-01 |
| P-6 | Control comparison | departs | E-01, F-01 |
| P-7 | Choices fixed in advance | departs | Topic 3; A-09 |
| P-8 | Alternatives tested | departs | B-03, C-01, E-01, E-06 |
| P-9 | Every processing step | not enough detail to tell | Topic 2; A-11 |
| P-10 | Raw beside processed | departs | Topic 2; A-08 |
| P-11 | Robustness to choices | departs | Topic 3; A-02, A-06 |
| P-12 | Tier-3 evidence strength | departs | C-05, C-07, E-01, E-06 |
| P-13 | Independent lines | departs | C-05, C-07, F-01 |
| P-14 | Conclusions match results | departs | F-01 to F-04 |
| P-15 | Values beyond limits | complies | C-05 (no value beyond a limit found) |
| P-16 | Same value everywhere | departs | D-06, Fig. 8 caption, A-01 |
| P-17 | Numbers recomputable | departs | C-04, C-08, B-05 |
| P-18 | Figures show what text says | departs | B-05, D-05, D-07 |
| P-19 | Separate panels, separate data | complies | C-08 (the derivation of Fig. 6b is stated; its weight as evidence is limited) |
| P-20 | Independent units stated | departs | Topic 4; B-09 |
| P-21 | Effect sizes with uncertainty | departs | B-01, B-07 |
| P-22 | Analysis choices disclosed | departs | A-04, A-09 |
| P-23 | Scatter fits the method | departs | A-05 (noise in the simulated capacitive curve) |
| P-24 | Number of regimes justified | departs | A-04 |
| P-25 | SOM smoothness vs continuum | departs | A-03, A-06 |
| P-26 | Preprocessing keeps labelling features | departs | A-08, Topic 2 |
| P-27 | Yield uncertainty, effective n | departs | B-09 |
| P-28 | Confounding in sensitivity | departs | B-03, B-07 |
| P-29 | Identifiability of n_VO | departs | C-02, C-05 |
| P-30 | Independent test of latent variable | departs | C-05, C-07 |
| P-31 | Plasma model validation | departs | D-01 to D-03 |
| P-32 | Force field and protocol validation | not enough detail to tell | D-09, D-12 |
| P-33 | Simulated and experimental conditions match | departs | D-01, D-06, E-01 |

## Effect on verdicts

No verdict changed.
