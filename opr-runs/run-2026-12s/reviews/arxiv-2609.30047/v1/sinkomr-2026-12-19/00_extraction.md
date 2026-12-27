# Phase 0: Extraction

Page numbers are PDF page numbers of the arXiv PDF (48 pages: main text pp. 1–37, Supplementary Information pp. 38–48, which is bound into the same PDF).

## 1. Bibliographic header

- **Title:** From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiO$_x$ Memristive Devices
- **Authors as printed:** Tobias Gergs, Rouven Lamprecht, Sahitya Yarragolla, Ole Gronenberg, Luca Vialetto, Hermann Kohlstedt, Thomas Mussenbrock, Jan Trieschmann
- **Server and identifier:** arXiv:2609.30047 [cond-mat.mtrl-sci], cross-lists cs.LG, physics.plasm-ph; DOI 10.48550/arXiv.2609.30047
- **Version reviewed:** v1, submitted 24 Sep 2026 (PDF dated 25 Sep 2026 on the title page; the SI is dated 24 Sep 2026)
- **Public:** yes (arXiv)
- **Notices on the landing page** (https://arxiv.org/abs/2609.30047v1, opened 2026-12-19): none. No correction, withdrawal, retraction or comment field is shown. No ancillary files are listed.
- **Instructions addressed to a reviewer or an AI system found in the paper:** none.

## 2. Abstract (verbatim, p. 2)

"Resistive switching in oxide-based devices is widely governed by stochastic defect processes, yet a predictive link between fabrication conditions and functional behavior remains elusive. Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems. By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations, we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence. Data-driven clustering reveals a continuous functional state space composed of operational switching types, while inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology. This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics. Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices. These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability in such oxide-based systems, such as memristive or resistive-switching devices."

The abstract on the arXiv listing is the same text apart from markup (checked against the `citation_abstract` metadata). There is no difference to quote.

## 3. Figures, tables and equations

Values read off plots come from panels rendered at 300 dpi and cropped. Reading uncertainty is ±2 percentage points for stacked yields in Fig. 5 and ±0.02 in n_Cu / ±10 % (log axis) in n_VO for Fig. 6a.

- **Fig. 1 (p. 4):** Schematic of the sputter deposition (target and substrate processes). No data.
- **Fig. 2 (p. 5):** Schematic of wafer-scale device variability and the TiN/SiOx/Cu/SiOx/TiN stack, with exemplary I–V curves. No data.
- **Fig. 3 (p. 6):** Schematic of the forward and reverse engineering information flow. No data.
- **Fig. 4 (p. 7):** (a) SOM U-matrix, 34 × 34 neurons, with the neuron-centroid I–V curves overlaid; (b) aggregation of the 1156 neurons into seven regimes; (c) per regime, 200 randomly selected normalized experimental I–V curves (gray), the CIC simulation (black) and the regime centroid (colour). Text, p. 7: "mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid)". Reading of (c): the black "simulation" curve for the capacitive regime is a noisy trace that spans nearly the full 0–1 range; for leakage and hysteretic leakage it is noisy near the minimum. The x axis is "V (a.u.)" 0 to 1 with the minimum at 0.5. In (a), the darkest (largest-distance) boundary is near neuron (x ≈ 30–34, y ≈ 10–14), between the capacitive (blue), abrupt-switching and hysteretic-resistive regions. The capacitive region is the whole upper right of the map (x ≳ 14, y ≳ 18).
- **Fig. 5 (p. 9):** Stacked "generalized manufacture yields" Y_device vs r_wafer (0–50 mm) for P_SiOx = 125 W and 200 W and t_SiOx = 50, 75, 100 s. No uncertainty bands. Readings (percent of devices, ±2):
  - 125 W, 50 s: at r = 0 capacitive 28, leakage 34, hysteretic leakage 12, gradual 2, abrupt 10, hysteretic resistive 5, resistive 9. At r = 50 mm: 6, 6, 1, 18, 21, 20, 29.
  - 125 W, 100 s: at r = 0 capacitive 45; at r = 50 mm capacitive 13, resistive 23, hysteretic resistive ≈ 21.
  - 200 W, 50 s: at r = 0 capacitive 51; at r = 50 mm capacitive 7, leakage 12, hysteretic leakage 8, gradual 17, abrupt 23, hysteretic resistive 14, resistive 19.
  - 200 W, 75 s: capacitive 53 at r = 0 and 13 at r = 50 mm.
  - 200 W, 100 s: at r = 0 capacitive 51; at r = 50 mm capacitive 21, leakage 6, hysteretic leakage 9, gradual 20, abrupt 17, hysteretic resistive 12, resistive 15.
  - So at 200 W the capacitive fraction at the edge rises with deposition time (7 → 13 → 21 %), as it does at 125 W (6 → 9 → 13 %). The sum gradual + abrupt + hysteretic leakage + hysteretic resistive at 200 W, r = 50 mm is ≈ 62 % (50 s) and ≈ 58 % (100 s); at 125 W, r = 50 mm it is ≈ 60 % (50 s) and ≈ 49 % (100 s).
- **Fig. 6 (p. 10):** (a) effective Cu density n_Cu vs effective oxygen-vacancy density n_VO "required by CIC device-level simulations", seven points with a fitted curve. Readings: capacitive (0.03, 0.08), leakage (0.05, 0.30), hysteretic leakage (0.08, 0.40), gradual (0.3, 0.50), abrupt (0.8, 0.50), hysteretic resistive (3, 0.50), resistive (6, 0.50), with n_VO in nm⁻³ and n_Cu in nm⁻³. Four of seven points lie on the plateau n_Cu = 0.50. The curve crosses n_Cu = 0 at n_VO ≈ 0.023 and continues to negative n_Cu below that. (b) "expected value" ⟨n_VO⟩ vs r_wafer (0–50 mm) and t_SiOx (50–100 s) at 125 W and 200 W. Readings: 125 W, 50 s: ≈ 0.1 nm⁻³ at r = 0 and ≈ 1 nm⁻³ at r = 50 mm; 200 W: ≈ 0.1 nm⁻³ at the centre and ≈ 0.3–0.5 nm⁻³ at the edge.
- **Eq. (1) (p. 9):** n_Cu = n_Cu^max [1 − exp(−k (n_VO − n_VO^min))] with, as printed, n_Cu^max = 0.50 nm⁻³, k = 32.7 nm³, n_VO^min = 0.02 nm⁻³, "relative error of 2.53 %".
- **Fig. 7 (p. 12):** Ar/O₂ plasma simulation at 5 % O₂, 0.5 Pa, 300 K, V_rf = 250 V, V_SB = −110 V. (a) x in SiOx vs r: ≈ 1.7 flat to ≈ 20 mm, falling to ≈ 1.25 at 50 mm. (b) Ar⁺ flux ≈ 1.2 × 10¹⁸ m⁻² s⁻¹ up to 20 mm, with a step down at ≈ 20 mm, then falling to ≈ 0.1 × 10¹⁸ at 50 mm. (c) mean Ar⁺ energy ≈ 26–28 eV to 20 mm (bump at 10–20 mm), a step down to ≈ 25 eV at 20 mm, ≈ 17 eV at 50 mm. Text, pp. 12–13: target oxygen content 0.9 (racetrack centre) to 1.8 (target centre).
- **Fig. 8 (p. 14):** MD of Ar⁺ bombardment of a-SiOx at 35 eV; (a) densities of DBs, NBOs and V_O (colour scale 10⁻¹–10¹ nm⁻³) vs x (1.0–2.0) and Γ_Ar+/Γ_Si (10⁻³–10⁰); (b) Si–Si/Si–O bond ratio, ≈ 0 for x ≥ 1.7 and rising for smaller x; (c) mass density 2.20–2.45 g cm⁻³. Reading of (a), V_O: ≲ 0.1 nm⁻³ at x = 2 at low flux ratio; ≈ 0.3–0.5 nm⁻³ near x = 1.7; ≈ 1–3 nm⁻³ at x = 1.0–1.3 (colour reading, ±factor 2). The caption says "x ∈ [0, 1]" but the axes run 1.0–2.0.
- **Fig. 9 (p. 24):** Maximum yield change (ΔY)_max vs process variable, mean and RMS spread over the seven clusters. Readings: r_wafer ≈ 15 % (range ≈ 7–23), t_SiOx ≈ 6 % (≈ 2–10), P_SiOx ≈ 5.5 % (≈ 1–10), t_measure ≈ 2 %, t_deg ≈ 1.8 %, U_sweep ≈ 1.5 %, A_device ≈ 1 %, F_Ar/F_O2 ≈ 0.
- **Fig. 10 (p. 27):** Schematic of the PIC-MCC simulation domain.
- **Table I (p. 22):** SOM hyperparameter ranges and selection: n_neurons [9, 5776] → 1156; η [0.01, 10] → 0.01; σ [1, 100] → 10; t [10³, 10⁵] → 10⁵; topology rectangular; distance Euclidean.
- **Table II (p. 23):** KDE hyperparameters: exponential kernel; bandwidths (normalized 0–1) A_device 0.26, F_Ar/F_O2 5.11, P_SiOx 0.16, t_SiOx 0.10, r_wafer 0.05, t_measure 0.14, U_sweep 0.16, t_deg 0.10.
- **SI (pp. 38–48):** Fig. S1 enlarged U-matrix (p. 39); Fig. S2 wafer maps of cluster distributions for six wafers, with re-centring of off-centre wafers (p. 40; P/t: 125 W/50 s, 125 W/100 s, 125 W/50 s, 170 W/40 s, 200 W/32 s, 200 W/62 s); Fig. S3 reconstructed Cu density vs r and t (p. 41); Fig. S4 electron density and potential, with surface stoichiometry overlaid (p. 42); Fig. S5 thermal response to a single 25 eV electron, relaxation about 1–10 ps (p. 43); Fig. S6 renderings of MD configurations (p. 44); Fig. S7 stress vs flux ratio (p. 45); Table S1 thermal material parameters (p. 46); SI text, p. 46–47: MD robustness test with mean percentage deviations 3.22 % (Si DB), 1.80 % (NBO), 19.18 % (V_O), 0.01 % (Si–O), 1.92 % (Si–Si), 0.09 % (mass density), and "up to 166.56 %" for stress.
- **Text values with no figure:** MD residual stress −53.48 to −456.45 MPa compared with −1 to −440 MPa and −90 to −300 MPa in the literature (p. 15, refs [38, 39]); average incorporated Ar 1.23 ± 0.37 nm⁻³ (p. 13); plasma simulation "underestimate[s] the absolute SiOx deposition by approximately one order of magnitude" (p. 13); Γ_Ar+/Γ_Si "approximately unity" (p. 13); onset of radial defect rise "approximately 20 mm" at 125 W and "approximately 35 mm" at 200 W (p. 11).

## 4. Methods

**Samples and dataset (p. 19–20).**
- "more than 50,000 devices designed as TiN/SiOx/Cu/SiOx/TiN stack and fabricated across 50 individual 4-inch wafers"; accumulated "over three years of empirical process optimization".
- Abstract: "more than 50,000 experimentally characterized devices". Section II A (p. 6): "50,000 individual I–V characteristics". Methods (p. 21): "more than 50,000 experimentally measured I–V characteristics obtained from 50 wafers". Whether each device contributed one I–V curve is not stated.
- Fabrication: thermally oxidised 4-inch Si; device areas 100–2500 µm²; sequential RF magnetron sputtering (13.56 MHz, target-to-substrate 7 cm); SiOx from a Si target at 100–200 W in Ar/O₂ with O₂ fraction 5–25 %, t_SiOx 32–145 s; sub-monolayer Cu from a Cu target at 40 W in Ar for 1.3–1.9 s; SiO passivation by thermal evaporation; TiN by reactive DC sputtering.
- Electrical: HP 4156A semiconductor parameter analyzer on a semi-automated probe station; bipolar sweeps; step time 0.1–1 s; U_sweep 1–1.8 V; post-fabrication degradation time 3 days–3 months. "Additional electrical characterization details are provided in Ref. [31]."

**Data processing (pp. 21–22).**
- Subsampling "(i.e., piecewise linear interpolation)" of 103-point curves to a common 203-point representation.
- Voltage normalized by U_sweep to −1…1; current within |V| < 0.1 V excluded; log of |I|; each curve min–max normalized to 0–1.
- SOM (MiniSom): 1156 neurons (34 × 34); hyperparameters by "five consecutive 5-fold cross-validated grid searches" (metric not stated); 10⁵ iterations.
- Other methods tried (k-means, spectral, HDBSCAN, with and without PCA, various scalings) "failed to produce physically interpretable and functionally coherent cluster representations".
- Aggregation of the 1156 neurons into seven regimes "guided by feature engineering".
- KDE yield: Y(x) = P_cluster(x)/P_total(x) over eight variables x = (A_device, F_Ar/F_O2, P, t_SiOx, r_wafer, t_measure, U_sweep, t_deg), exponential kernel, bandwidths by cross-validated grid search minimizing RMS deviation of predicted yields on held-out sets.
- Sensitivity: (ΔY)_max per variable "while marginalizing over all remaining dimensions"; the marginalization measure is not stated.
- Wafer re-centring in SI (p. 38–39): off-centre wafers re-centred by minimizing the azimuthal variance of the cluster distributions.

**Device simulation (p. 25).** 1D cloud-in-a-cell model "adapted from previous work" [60], with the model details in Ref. [32] (arXiv:2609.10799). Oxygen-vacancy drift, Schottky and Poole–Frenkel transport, Cu through "effective modulation of the TiN/SiOx Schottky barriers". "The reconstructed oxygen-vacancy and copper related state variables should therefore be interpreted as effective latent descriptors of the internal transport environment rather than direct physical concentrations."

**Plasma simulation (pp. 26–27).** Cylindrically symmetric 2D/3V PIC-MCC, hybrid with a machine-learning sputter-yield surrogate trained on TRIDYN data, in OpenFOAM 12; one condition: 5 % O₂, 0.5 Pa, 300 K, V_rf = 250 V (amplitude).

**Atomistic simulation (pp. 28–30).**
- ReaxFF MD in LAMMPS; a-SiO₂ cell of 1150 Si and 2300 O atoms (3.65 × 3.75 × 3.75 nm³), oxygen removed randomly in steps of Δx = 0.1 with 1500 K relaxation and quenching at 10 K/ps.
- Ar⁺ at about 35 eV inserted into a periodic slab, 1 ps propagation and 1 ps relaxation per ion, flux ratios Γ_Ar+/Γ_Si from 0 to 1 (41 log-spaced values).
- Defect identification by distance cutoffs and a cone-sampling criterion for V_O.
- "weak two-dimensional Gaussian smoothing" with kernel width σ_x ≈ 0.1 in x and five sampling intervals in flux ratio.
- Heat transport: 2D Crank–Nicolson, 25 eV electron, upper bound (SI pp. 38–47).

**Left unstated.**
- SiOx and Cu layer thicknesses and the deposition rate; process pressure and gas flows of the experimental depositions; substrate temperature; wafer-to-wafer order.
- How many wafers and devices sit at each (P, t) condition; how many I–V curves per device; which sweep cycle was clustered; current compliance; the voltage step.
- The metric of the SOM cross-validation; the criterion that fixed the number of regimes at seven and the aggregation boundaries.
- Which distribution the sensitivity analysis marginalizes over.
- The measure of the "expected value" ⟨n_VO⟩ (arithmetic or geometric mean).
- Any independent measurement of SiOx composition, oxygen-vacancy density, Cu distribution, film thickness or film stress for these wafers.
- The simulated plasma conditions in terms of the experimental power, and the radial profile of Γ_Si used for the ion-to-Si flux ratio.
- The uncertainty of any simulated or reconstructed quantity; the code, trained models and data.

**Samples as stated at each place.** There are no named samples. Dataset: ">50,000 devices / 50 wafers / 3 years" (abstract, methods). Figures 5 and 6 show model-smoothed yields for 6 (P, t) combinations at 125 W and 200 W; the data behind them (number of wafers per combination) are not given. Fig. S2 shows six wafers, with 125 W/50 s, 125 W/100 s, 125 W/50 s, 170 W/40 s, 200 W/32 s, 200 W/62 s. Fig. 4c shows 200 random curves per regime.

## 5. Supplementary material

Supplied: the SI bound into the PDF (pp. 38–48; Figs. S1–S7, Table S1, methods S2.1). Every SI item the main text points to is in it: the enlarged U-matrix, wafer maps, target poisoning, stress, hybrid MD justification and robustness test. Not supplied, because they are other papers: Refs. [31] (Lamprecht et al., Adv. Funct. Mater. 36, e77024 (2026)) and [32] (arXiv:2609.10799), which hold the device characterization details and the CIC model details. No ancillary files on arXiv.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." (p. 30; same in SI p. 47). No code statement.

## 7. Headline claims

- **H1** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality" (Abstract). Tier 3.
- **H2** "device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence" (Abstract). Tier 2.
- **H3** "Data-driven clustering reveals a continuous functional state space composed of operational switching types" (Abstract). Tier 2.
- **H4** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology" (Abstract). Tier 3.
- **H5** "This latent descriptor is strongly coupled to both Cu redistribution and electrical response" (Abstract). Tier 3.
- **H6** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains" (Abstract). Tier 3.
- **H7** "wafer position emerges as the dominant source of systematic variability through plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio" (Conclusion, p. 18). Tier 2.
- **H8** "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed defect-state landscape" (Conclusion, p. 18). Tier 2.
- **H9** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design" (Abstract). Tier 2.

## 8. Open questions

- Q-1 (p. 6, 19): Is each of the "50,000" I–V curves from a distinct device, and which cycle of which sweep was clustered?
- Q-2 (p. 21): Does the current floor of the "capacitive" class (≈ 10⁻¹⁰ A) match a displacement current at these sweep rates? The paper gives no capacitance, thickness or sweep-rate numbers. A rough estimate (ε_r ≈ 4, d ≈ 10–30 nm, A = 100–2500 µm², dV/dt ≲ 0.4 V/s) puts a displacement current at ≲ 10⁻¹² A.
- Q-3 (p. 21–22): After per-curve min–max normalization of log current, is a noise-level curve distinguishable from a real one? In Fig. 4c the black "simulation" trace of the capacitive class spans the full 0–1 range.
- Q-4 (p. 22): How were the seven regimes chosen from the 1156 neurons, and how stable is the number seven? The SOM neighbourhood σ = 10 is large for a 34 × 34 map (about 30 % of the map width). Is the "continuous" state space a property of the data or of the SOM smoothing?
- Q-5 (p. 7): What does a deviation of 16.5 % mean against a baseline such as a random neuron, a different cluster count or an unnormalized comparison?
- Q-6 (p. 9, 24): What fixes the uncertainty of the yields in Fig. 5 and of the sensitivity in Fig. 9, given about 50 wafers in an eight-dimensional space? The RMS bars in Fig. 9 are spreads across clusters, not statistical errors.
- Q-7 (p. 24): Is the radial dependence really a property of the SiOx deposition? The Cu layer, the TiN layers, lithography and etching also depend on wafer position, and r_wafer is the dominant variable.
- Q-8 (p. 9–10): Eq. (1) fits seven points, four of which are at the same plateau value. How much do k and n_min depend on the three non-plateau points? Do the printed coefficients (n_min = 0.02 given to one digit) reproduce the plotted curve and the stated 2.53 % error?
- Q-9 (p. 10): Is ⟨n_VO⟩ in Fig. 6b the arithmetic mean? An arithmetic mean of the Fig. 6a values weighted by the Fig. 5 yields gives ≈ 0.8 nm⁻³ at 125 W/50 s, r = 0 and ≈ 2.6 nm⁻³ at r = 50 mm; a geometric mean gives ≈ 0.12 and ≈ 1.1 nm⁻³, which is what the plot shows.
- Q-10 (p. 11): Fig. 6b is a deterministic function of Fig. 5 and the seven assigned n_VO values. Does it add information on the defect landscape?
- Q-11 (p. 12–13): Why is the plasma simulation run at V_rf = 250 V and 5 % O₂ only, when the experiments vary power and O₂ fraction? Which experimental power does V_rf = 250 V correspond to? The steps at r = 20 mm in Fig. 7b, c: are they physical?
- Q-12 (p. 13): The simulated deposition rate is about ten times too low. How can the stoichiometry x(r), which is a ratio of oxygen to Si arrival, be insensitive to a ten-fold error in the Si flux?
- Q-13 (p. 13, 14, 29): The MD uses 35 eV "based on the plasma simulations"; Fig. 7c gives 17–28 eV.
- Q-14 (p. 13, 25): F_Ar/F_O₂ has no effect on yield (BW 5.11, ΔY ≈ 0) over 5–25 % O₂, while the proposed mechanism is stoichiometry set by O₂. How is this compatible?
- Q-15 (p. 17, 18): The area dependence (100–2500 µm²) is described as weak. Where is it shown? Does weak area dependence argue for ensemble averaging or against it?
- Q-16 (p. 14): The caption of Fig. 8 reads "x ∈ [0, 1]" while the axes run 1.0–2.0. Is the description of the Si–Si/Si–O transition "near x ≈ 1.7" resolved by the Δx = 0.1 grid and the σ_x ≈ 0.1 smoothing?
- Q-17 (p. 14): The paper says the MD and device-model oxygen-vacancy densities are of "comparable range", while also saying the reconstructed value is not "a direct physical concentration". What would a quantitative test look like?
- Q-18 (p. 15): The text says simulated stress lies "within experimentally reported ranges"; the upper simulated magnitude (−456 MPa) exceeds the quoted −440 MPa, and the SI gives deviations of up to 166.56 % for stress.
- Q-19 (p. 2, 18): "Cu redistribution" is named in the abstract. Is any Cu quantity measured in this work?
- Q-20 (p. 30): The data are available "upon reasonable request"; the clusters, yields and models cannot be rebuilt from the paper.
