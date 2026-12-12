# Phase 5: Methods deep-dive

## Topic 1: Samples and the control film

**What the paper does.** Four RPCVD films on Ge-buffered Si, only the CBr4 flow varied (Methods p. 14). Sn by RBS and XRD, C by calibrated SIMS (Table 1). Carrier density from Hall (Table 2) and ECV (Fig. S1c). C0 is thermally activated (Fig. S1d) and has no tabulated Hall density.

**What standard practice requires.** A control that differs only in the variable of interest, or measured covariates that let the effect of each be separated (P-5, P-30; core card C-CONTROLS item 1).

**Assessment.** Gap. Growth and composition measurement are sound: one growth variable, composition measured on the films by two methods for Sn and SIMS for C. But carbon brings with it a >10-fold change in hole density, a 4-fold change in mobility and a shift in Sn content, and C0 is in a different conduction regime at 5 K (frozen-out carriers, ≈ +22 % isotropic MR). Every "composition dependence" is therefore also a doping and mobility dependence, and the C0 "absence" of NLMR is not a like-for-like null. The paper acknowledges the Fermi-level question but asserts its effect is weak without analysis (A-06). The Ge buffer is a possible parallel conduction path, most relevant for C0 (P-27), and is not discussed.

**Claims affected.** A-06, B-01, B-06, C-03, G-01, G-02, G-04.

**What would close it.** Carbon-free GeSn films doped (e.g. with B or Ga) to the hole densities of C6–C18, measured in the same way; or gate/doping series at fixed carbon. A bare-buffer control or a conductance estimate for the buffer.

## Topic 2: Conversion to resistivity and the PHE/AMR amplitudes

**What the paper does.** Hall bars 140 µm wide, 250 µm between voltage contacts (Methods p. 15; SI-5 says ≈ 200 µm). ρxx and ρxy derived from four-terminal voltages; angular data fitted with Eqs. 10–11, Δρxx = A2, Δρxy = B2 (p. 17).

**What standard practice requires.** The geometric factors used for ρxx (t·w/L) and ρxy (t), the conducting thickness, and which contact pairs were used (card T-TRANSPORT items 1–2; P-17, P-18). For a uniform in-plane tensor, the AMR and PHE amplitudes are the same quantity [C-001, C-002], which makes their ratio a direct internal check of the measurement.

**Assessment.** Gap. The ratio Δρxy/Δρxx is 2.7 in C12 at 5 K (≈ 5 on the Eq. 2 convention, D-01), 0.05 in C0, and 0.45 in C12 at 200 K, where any equality the model requires fails in both directions. A ratio ≠ 1 that varies with temperature and sample is what a geometric conversion error, contact misalignment, non-uniform current in a depth-graded film (Fig. S1c) or crystalline anisotropy would produce; the paper treats it instead as physics. The PHE amplitude appears to be reported as half its peak-to-peak value in Fig. 3a while the AMR is reported as the full peak-to-peak value (D-01). Contacts, excitation and ohmicity are not described (P-17).

**Claims affected.** D-01, D-02, E-02, E-03, E-04, D-07, D-10.

**What would close it.** State the conversion factors and the amplitude convention; repeat the angular measurement with a second contact pair and a second current direction relative to the crystal axes; show that Δρxy = Δρxx holds in a reference sample.

## Topic 3: Reconstruction of the parallel and orthogonal channels

**What the paper does.** ρϕ=90 = A3 from the ρxx fit; ρϕ=0 "reconstructed from the fitted values" (p. 17), which in Fig. 3e–g equals ρϕ=90 − Δρxy, i.e. it is built from the PHE amplitude rather than taken from the measured ρxx at ϕ = 0.

**What standard practice requires.** Processing steps between raw data and the plotted result described and checked against the raw data (C-PROCESSING items 1–2; P-2).

**Assessment.** Gap. Because Δρxy ≠ Δρxx, the reconstructed parallel channel differs from the measured ρxx(ϕ = 0): by ≈ 5 µΩ cm in C12 (1754 vs 1759, Fig. 3f vs 3a), by ≈ 23 µΩ cm in C6 (Fig. 3e vs Fig. 2a), and by ≈ 3.3 mΩ cm in C0 (Fig. 3g vs 3b). The reconstruction makes the parallel channel look more strongly enhanced in CGeSn and makes the two C0 channels look identical, when the direct C0 data show a 5 % split. Read from the direct data, the carbon films' in-plane NLMR is mostly independent of the in-plane angle (C12: −1.4 % at ϕ = 0 versus −1.2 % at ϕ = 90°). The statement that the orthogonal channel should equal ρ0 because "the Lorentz force within the plane vanishes" does not hold for 300 nm, three-dimensional films (D-08).

**Claims affected.** D-07, D-08, D-09, D-10, G-06, E-06, C-04, G-02.

**What would close it.** Plot the directly measured ρxx at ϕ = 0 and 90° against B for each film, and separate the cos²ϕ and ϕ-independent parts of ρxx(ϕ) at each field and temperature.

## Topic 4: Magnetoconductance fitting (Lu–Shen and 3D models)

**What the paper does.** Eq. 1 (WAL + σ0 + C_W B²) fitted to each curve; cross-checked with a 3D HLN-type model (Eq. 7) with N fixed to 1 or 2; fit range chosen to estimate C_W (SI-2).

**What standard practice requires.** Stated free parameters, residuals, parameter correlations and uncertainties, and robustness to fit range and model (T-MODEL-FITTING items 1, 2, 4, 6, 7; T-QUANTUM-TRANSPORT item 4; P-22, P-23).

**Assessment.** Partly sound. Using two models and showing that C_W agrees between them (Fig. S3b) is good practice, and the 3D form fits the film thickness. Gaps: no residuals, no parameter uncertainties on C_W, a fit range tuned to C_W, and lφ differing by ≈ 2× between models while the text calls them consistent (B-05). The fit cannot identify what the B² term is: the paper itself lets it stand for either the anomaly or orbital MR [C-007]; C_W at θ = 0 measures whatever in-plane conductivity enhancement exists, which is mostly ϕ-independent (Topic 3).

**Claims affected.** B-04, B-05, B-06, C-02, C-03.

**What would close it.** Residual plots, C_W with confidence intervals, fits over common field ranges, and C_W as a function of the in-plane angle ϕ.

## Topic 5: Alternative mechanisms

**What the paper does.** SI-4 argues against quantum-limit, jetting, inhomogeneity/percolation, magnetic, thin-film WL, impurity-conduction and generic Berry-curvature origins, mostly by estimates and by appeal to the angular dependence.

**What standard practice requires.** Each ordinary alternative tested by a measurement where possible, not only argued against (C-CONTROLS item 3; CL-TOPOLOGICAL-SEMIMETALS item 3 [C-008]).

**Assessment.** Mixed. The quantum-limit and jetting exclusions are sound (F-01, F-02: B0 ≈ 80–100 T, Bcyc ≥ 100 T, µB < 0.5). Several other exclusions lean on "strong angular dependence", which holds for the θ tilt but not for the in-plane ϕ rotation that isolates the B–E angle (F-03, F-04, F-06). An in-plane-isotropic negative MR of non-anomaly origin in a degenerate, strained, strong-SOC hole gas, and in-plane/out-of-plane anisotropy of the strained valence band, are not discussed. The argument that PHE/AMR angular dependence excludes conventional origins is contradicted by the paper's own SI-3 and by [48] (F-07).

**Claims affected.** F-03, F-04, F-06, F-07, C-04, G-02.

**What would close it.** The in-plane ϕ dependence of the NLMR, and a doping-matched carbon-free control (Topic 1).

## Topic 6: Replication, uncertainties and reporting

**What the paper does.** One film and one main device per composition; five more devices (same wafers, two other laboratories) reproduce the NLMR only (SI-5). No uncertainties on C_W, Δρ, ratios, crossover angles or temperatures. Several values disagree between sections (device size 140 × 250 µm vs "≈ 200 µm"; n3D "≈ 4 × 10¹⁸ cm²/Vs" vs 3.2 × 10¹⁸ cm⁻³; Table 1 cited as "Table 2"; Fig. 4a curves not labelled by temperature; C0's in-plane MR at 9 T ≈ +22 % in Fig. 2a vs ≈ +14.5 % for ρxx(ϕ = 0) in Fig. 3b relative to ρ0 in Fig. 3g).

**What standard practice requires.** Replication stated with its unit, uncertainties on derived quantities, consistent values across sections (C-STATISTICS item 1; C-UNCERTAINTY item 1; C-CONSISTENCY items 1, 3; T-REPRODUCIBILITY items 1–2).

**Assessment.** Gap, partly mitigated: the multi-laboratory NLMR replication is a strength; the angular/PHE results rest on single devices without uncertainties, and the cross-figure inconsistencies affect the channel analysis (Topic 3).

**Claims affected.** B-06, B-08, C-03, D-01, E-01, E-03, F-01.

**What would close it.** Uncertainties for all fitted quantities, PHE/angle data from a second device per composition, and a consistency pass over the values.

## Topic 7: Data availability

**What the paper does.** Data "available from the corresponding authors upon reasonable request" and "archived and maintained in the JuelichDATA repository", with no identifier (p. 17). No code.

**What standard practice requires.** A repository identifier for the data behind the main results (C-AVAILABILITY item 1).

**Assessment.** Gap: no identifier is given, so the raw angular data needed to check Topics 2 and 3 cannot be obtained from the paper.

**Claims affected.** D-01, D-07, D-10.

**What would close it.** A DOI for the JuelichDATA record, including raw ρxx(ϕ), ρxy(ϕ) at each field and temperature.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 7 |
| P-2 | Analysis described well enough | departs | Topic 3; D-07 |
| P-3 | Uncertainties on derived quantities | departs | Topic 6; B-06, C-03, E-01 |
| P-4 | Field/angle calibration described | not enough detail to tell | C-01 |
| P-5 | Like-for-like control | departs | Topic 1; B-01 |
| P-6 | Alternatives tested by measurement | departs | Topic 5; F-03–F-07 |
| P-7 | Tier-3 evidence excludes ordinary explanations | departs | G-02, D-09, E-03 |
| P-8 | Independent probe of topology | departs | G-02 |
| P-9 | Conclusions no stronger than results | departs | G-03, G-04, G-05 |
| P-10 | Same value everywhere | departs | Topic 6; A-01, F-01, D-10 |
| P-11 | Derived numbers recomputable | complies (with small errors) | F-01, F-02, F-05 |
| P-12 | Figures show what text says | departs | D-04, D-10, E-01 |
| P-13 | Number of devices stated | complies | B-08; Topic 6 |
| P-14 | Fit-range and representative choices disclosed | complies (disclosed, not tested) | B-05; Topic 4 |
| P-15 | Nodes relative to Fermi level | departs | A-06, G-02 |
| P-16 | Other NLMR origins excluded; anomaly-specific dependences | departs | C-04, D-07, F-07 |
| P-17 | Contacts, ohmicity, excitation | not enough detail to tell | Topic 2 |
| P-18 | Resistivity conversion factors | not enough detail to tell | Topic 2; D-01 |
| P-19 | Hall offset/misalignment separation | complies | Methods Eqs. 3, 10–11; D-01 |
| P-20 | Single-carrier model tested; uniformity | complies (model tested; depth non-uniform) | A-04 |
| P-21 | Current uniformity, contact pairs | complies (jetting excluded by mobility) | F-02 |
| P-22 | WAL formula regime and parameters | complies | B-04, C-02 |
| P-23 | Fitted parameters determined; residuals | departs | B-05; Topic 4 |
| P-24 | Growth repeatable | complies | A-02 |
| P-25 | Composition measured on films | complies | A-01 |
| P-26 | Strain measured | not enough detail to tell | Topic 1 (strain referred to [20], not shown) |
| P-27 | Signal from film, not buffer | not enough detail to tell | Topic 1 |
| P-28 | ECV vs Hall consistency | departs (≈ 3× difference, depth gradients) | A-04 |
| P-29 | HR-TEM sampling | complies | A-07 |
| P-30 | Composition separated from doping/Sn | departs | A-06, B-06, G-04 |
| P-31 | Independent replicates; which results reproduced | complies (NLMR only) | B-08 |
| P-32 | AMR = PHE amplitudes | departs | D-02, E-04; Topic 2 |
| P-33 | Quantitative comparisons with other materials | departs | B-07, D-05 |

## Effect on verdicts

No verdict changed.
