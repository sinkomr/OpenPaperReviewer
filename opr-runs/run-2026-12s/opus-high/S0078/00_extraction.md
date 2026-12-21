# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices
- **Authors as printed:** Tobias Gergs, Rouven Lamprecht, Sahitya Yarragolla, Ole Gronenberg, Luca Vialetto, Hermann Kohlstedt, Thomas Mussenbrock, Jan Trieschmann
- **Venue:** arXiv preprint, cond-mat.mtrl-sci
- **Identifier:** arXiv:2609.30047 (DOI 10.48550/arXiv.2609.30047)
- **Version reviewed:** v1, submitted 24 Sep 2026 (title page dated September 25, 2026; Supplementary Information dated September 24, 2026)
- **Public:** yes (arXiv)
- **Length:** 48 PDF pages: main text pp. 1–37 (references pp. 32–37), Supplementary Information appended as pp. 38–48 (SI pages numbered 1–11).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.30047v1, fetched 2026-12-21) shows no withdrawal, comment field, journal reference or ancillary files. No correction, expression of concern or retraction found.

## 2. Abstract (verbatim, from the PDF, p. 2)

> Resistive switching in oxide-based devices is widely governed by stochastic defect processes, yet a predictive link between fabrication conditions and functional behavior remains elusive. Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems. By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations, we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence. Data-driven clustering reveals a continuous functional state space composed of operational switching types, while inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology. This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics. Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices. These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability in such oxide-based systems, such as memristive or resistive-switching devices.

The abstract on the arXiv listing is the same text (with LaTeX subscripts); no difference in wording was found.

Abstract sentences, numbered for the coverage table in Phase 2: S1 "Resistive switching in oxide-based devices…"; S2 "Here, we establish a multiscale framework…"; S3 "By combining large-scale statistical analysis…"; S4 "Data-driven clustering reveals…"; S5 "This latent descriptor is strongly coupled…"; S6 "Furthermore, macroscopic switching behavior is argued…"; S7 "These findings shift the perspective…".

## 3. Figures, tables and equations

- **Fig. 1 (p. 4).** Schematic of the deposition process (target/substrate processes, Ar and O2 electron-impact processes). No data.
- **Fig. 2 (p. 5).** Schematic of wafer-scale device variability and the TiN/SiOx/Cu/SiOx/TiN stack. No data.
- **Fig. 3 (p. 6).** Schematic of the forward/reverse engineering information flow. No data.
- **Fig. 4 (p. 7).** (a) SOM U-matrix, 34 × 34 neurons, colour bar "mean distance (a.u.)" 0–1; (b) aggregation of the neurons into seven regimes (capacitive, leakage, hysteretic leakage, gradual switching, abrupt switching, hysteretic resistive, resistive); (c) per regime, 200 randomly selected min-max-normalized experimental curves (grey), the regime centroid (colour), and a CIC device simulation (black), on axes V (a.u.) 0–1 and I (a.u.) 0–1. Text values (p. 7): "mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid)". No definition of the deviation metric is given. In panel (b) the hysteretic-resistive (brown) region is split into two non-contiguous patches, as the text (p. 8) says.
- **Fig. 5 (p. 9).** Stacked "generalized manufacture yields" Ydevice (%) of the seven regimes versus r_wafer (0–50 mm) for P = 125 and 200 W and t = 50, 75, 100 s. No uncertainty bands. Values read from the 300-dpi crop by pixel classification of the band colours at r ≈ 2 mm and r ≈ 25 mm (±2 percentage points), and by eye at r ≈ 50 mm (±3 points; the label box covers the top right of each panel):
  - 125 W, 50 s: r≈2: capacitive 27, leakage 34, hysteretic leakage 12, gradual 3, abrupt 9, hysteretic resistive 6, resistive 9. r≈25: 15, 29, 5, 4, 18, 10, 19. r≈50: ≈6, 6, 1.5, 17, 20, 20, 29.5.
  - 125 W, 100 s: r≈2: 44, 23, 10, 2, 7, 6, 8. r≈25: 24, 23, 6, 6, 14, 10, 16. r≈50: ≈13, 14, 3, 12, 14, 21, 23.
  - 200 W, 50 s: r≈2: 51, 15, 7, 3, 8, 7, 10. r≈25: 30, 17, 8, 7, 16, 10, 11. r≈50: ≈7, 12, 8, 17, 23, 14, 19.
  - 200 W, 75 s: r≈2: 53, 12, 9, 2, 8, 8, 8. r≈25: 35, 11, 10, 9, 15, 11, 10. r≈50: ≈13, 7, 11, 17, 23, 12, 17.
  - 200 W, 100 s: r≈2: 51, 9, 11, 2, 8, 9, 9. r≈25: 31, 7, 11, 12, 17, 12, 10. r≈50: ≈21, 6, 9, 19, 18, 12, 15.
- **Eq. (1) (p. 9).** n_Cu = n_Cu^max [1 − exp(−k(n_VO − n_VO^min))], with "a relative error of 2.53 %", n_Cu^max = 0.50 nm⁻³, k = 32.7 nm³, n_VO^min = 0.02 nm⁻³.
- **Fig. 6 (p. 10).** (a) n_Cu versus n_VO (log axis) for the seven regimes "required by CIC device-level simulations", with the Eq. (1) curve. Points read from the 300-dpi crop (log-axis reading ±3 %; n_Cu ±0.01 nm⁻³): capacitive (0.030, 0.08), leakage (0.050, 0.30), hysteretic leakage (0.080, 0.40), gradual switching (0.30, 0.50), abrupt switching (0.80, 0.50), hysteretic resistive (3.0, 0.50), resistive (6.0, 0.50) nm⁻³. Four of seven points lie on the plateau n_Cu = 0.50 nm⁻³. The plotted curve reaches n_Cu = 0 at n_VO ≈ 0.023–0.024 nm⁻³. (b) ⟨n_VO⟩ (log colour scale ≈0.05–10 nm⁻³) versus r_wafer (0–50 mm) and t_SiOx (50–100 s) for 125 W and 200 W. Values read by colour-bar matching (±1 contour level, ≈ ±20 %): 125 W/50 s: 0.13 (r=0), 0.20 (20 mm), 0.47 (30 mm), 0.72 (35 mm), 1.1 (50 mm); 125 W/100 s: 0.11, 0.20, 0.25, 0.31, 0.58; 200 W/50 s: 0.11, 0.17, 0.25, 0.31, 0.58; 200 W/100 s: 0.11, 0.20, 0.25, 0.31, 0.38.
- **Fig. 7 (p. 12).** Plasma simulation at 5 % O2, 0.5 Pa, 300 K, V_rf = 250 V, V_SB = −110 V; quantities at the substrate versus r (0–50 mm). Read from the page image (±0.02 in x, ±0.05×10¹⁸ in flux, ±1 eV): (a) x in SiOx ≈ 1.72 at r = 0–20 mm, falling to ≈ 1.25 at 50 mm; (b) Γ_Ar+ ≈ 1.2×10¹⁸ m⁻² s⁻¹ to r ≈ 20 mm, falling roughly linearly to ≈ 0.1×10¹⁸ at 50 mm; (c) mean Ar+ energy ≈ 26–27 eV at r < 10 mm, ≈ 28 eV at 10–20 mm, a step to ≈ 25 eV at 20 mm, falling to ≈ 15–19 eV (noisy) at 50 mm. Text (p. 12): x "of 1.7" to "1.25"; energies "25 − 27 eV" centre, edge "up to 17 eV"; target surface x from 0.9 (racetrack) to 1.8 (target centre). Text (p. 13): electron energies 10–26 eV; simulated deposition rate "underestimate[d] … by approximately one order of magnitude"; Ar+-to-Si flux ratio "approximately unity".
- **Fig. 8 (p. 14).** MD results versus x (1.0–2.0) and Γ_Ar+/Γ_Si (10⁻³–10⁰, log) at "mean ion energies of 35 eV". Caption says "x ∈ [0, 1]" while the axes and text (p. 13) say 1 ≤ x ≤ 2. (a) Defect densities (log colour scale). Read by colour-bar matching (±1 contour level, ≈ ±20 %): at Γ ratio 1: n_DB ≈ 9.7 (x=1.0–1.7), 6.9 (x=2.0); n_NBO ≈ 3.0 (x=1.0–1.5), 2.4 (x=1.7), 4.5 (x=2.0); n_VO ≈ 0.86 (x=1.0–1.5), 0.69 (x=1.7), 0.56 (x=1.8), 0.25 (x=2.0) nm⁻³. At Γ ratio 0.1: n_VO ≈ 0.56–0.69 (x=1.0–1.5), 0.37 (x=1.7), 0.13 (x=2.0). At Γ ratio 10⁻³: n_VO ≈ 0.37 (x=1.0), 0.25 (x=1.7), 0.06 (x=2.0). (b) n_Si-Si/n_Si-O, grey scale 0–1: ≈ 0 for x ≥ 1.7, rising to ≈ 0.9 at x = 1.0, with near-vertical contours (little flux dependence). (c) Mass density ρ 2.20–2.45 g cm⁻³: lowest (≈2.2) at x ≈ 1.6–1.9 and low flux, highest (≈2.4) at x = 1.0.
- **Table I (p. 22).** SOM hyperparameters: n_neurons search [9, 5776], selected 1156; η [0.01, 10], selected 0.01 (at the lower edge of the range); σ [1, 100], selected 10; t [10³, 10⁵], selected 10⁵; topology Rect; distance Euclid.
- **Table II (p. 23).** KDE hyperparameters (normalized axes): kernel Exp; bandwidths A_device 0.26, F_Ar/F_O2 5.11, P_SiOx 0.16, t_SiOx 0.10, r_wafer 0.05, t_measure 0.14, U_sweep 0.16, t_deg 0.10.
- **Fig. 9 (p. 24).** (ΔY_device)max (%) per process parameter, mean and RMS across clusters. Read from the page image (±1 point): r_wafer ≈ 15 (range ≈ 7–23); t_SiOx ≈ 6 (2–10); P_SiOx ≈ 5.5 (1–10); t_measure ≈ 2; t_deg ≈ 1.8; U_sweep ≈ 1.5; A_device ≈ 0.8; F_Ar/F_O2 ≈ 0.
- **Fig. 10 (p. 27).** Schematic of the PIC-MCC simulation domain and magnetic field. No data.
- **Fig. S1 (SI p. 2).** Enlarged U-matrix.
- **Fig. S2 (SI p. 3).** Six wafer maps of cluster assignment: (a) 125 W/50 s, (b) 125 W/100 s, (c) 125 W/50 s, (d) 170 W/40 s, (e) 200 W/32 s, (f) 200 W/62 s. Devices occupy an octagonal region of roughly |x|, |y| ≲ 37 mm on a 50 mm-radius wafer; symmetry centres (black crosses) are offset by a few mm from the wafer centre. Panels (a) and (c), at the same nominal conditions, look very different (c: mostly leakage in the centre).
- **Fig. S3 (SI p. 4).** Reconstructed ⟨n_Cu⟩ versus r and t (redundant with Fig. 6b via Eq. 1).
- **Fig. S4 (SI p. 5).** Electron density and potential from the plasma simulation; self-bias ≈ −110 V, bulk potential up to ≈ 30 V.
- **Fig. S5 (SI p. 6).** Transient temperature after one 25 eV electron, 6 nm a-SiO2 and a-SiO1.3 films; relaxation within ≈ 1–10 ps.
- **Fig. S6 (SI p. 7).** MD configurations for x = 2, 1.5, 1 and flux ratios 0, 0.1, 1. Text: out-of-plane expansions 0.06, 0.05, 0.12 nm.
- **Fig. S7 (SI p. 8).** MD stress σ versus x and linear flux ratio; colour bar −480 to +80 MPa.
- **Table S1 (SI p. 9).** Thermal parameters for a-SiO2, SiO, TiN.
- **Other text values.** Incorporated Ar "1.23 ± 0.37 nm−3" (p. 13); SiO2-like residual stress "between −53.48 MPa and −456.45 MPa" versus literature 1.91–2.38 g cm⁻³ and −1 to −440 MPa [38], −90 to −300 MPa [39] (p. 15); topological transition "near x ≈ 1.7" (p. 14); equilibration deviations 3.22 % (DB), 1.80 % (NBO), 19.18 % (V_O), 0.01 % (Si-O), 1.92 % (Si-Si), 0.09 % (density), up to 166.56 % (stress) (SI p. 10); SOM size heuristic n_neurons ≈ 5√n_data (p. 22).

## 4. Methods (as stated)

- **Samples (p. 19–20).** "more than 50,000 devices designed as TiN/SiOx/Cu/SiOx/TiN stack and fabricated across 50 individual 4-inch wafers", "accumulated over three years of empirical process optimization". Device areas 100–2500 µm². RF (13.56 MHz) magnetron sputtering, target-to-substrate 7 cm. SiOx: pure Si target, 100–200 W, O2 flow fraction 5–25 %, 32–145 s. Cu: 40 W, pure Ar, 1.3–1.9 s ("sub-monolayer"). SiO passivation by thermal evaporation; TiN by Ar/N2 reactive DC sputtering. Further details deferred to [31].
- **Sample lists across sections.** Abstract: "more than 50,000 experimentally characterized devices". Sec. II A (p. 6): "50,000 individual I–V characteristics". Sec. V A (p. 19): "more than 50,000 devices … across 50 individual 4-inch wafers". Sec. V B (p. 21): "more than 50,000 experimentally measured I–V characteristics obtained from 50 wafers". Figures show: Fig. 5 and 6b, KDE-derived yields for 125/200 W × 50/75/100 s; Fig. S2, six example wafers (125 W/50 s twice, 125 W/100 s, 170 W/40 s, 200 W/32 s, 200 W/62 s). The number of wafers or devices per (P, t, O2) condition is not stated.
- **Electrical characterization (p. 20).** Semi-automated probe station, HP 4156A; bipolar sweeps; 0.1–1 s per step; U_sweep 1–1.8 V "depending on device behavior and measurement protocol"; t_deg 3 days–3 months.
- **Clustering (pp. 21–22).** Up to 203 points per curve, shorter curves interpolated; V normalized by U_sweep; |V| < 0.1 V excluded; log|I|; per-curve min-max normalization; MiniSom SOM; k-means, spectral, HDBSCAN tried and rejected as not "physically interpretable"; HPs by "five consecutive 5-fold cross-validated grid searches" (objective not stated); 1156 neurons aggregated into seven regimes "guided by feature engineering" (procedure not specified).
- **Cluster yields (pp. 23–25).** KDEs on 8 normalized process parameters, one for all data and one per regime; Y_device(x) = P(x)/P_total(x); bandwidths by cross-validated grid search minimizing RMS deviation of predicted yields; sensitivity by maximum yield change per parameter with the others marginalized (Fig. 9). Wafer re-centring by minimizing azimuthal variance of cluster distributions (SI p. 2).
- **Device simulations (pp. 25–26).** 1D cloud-in-a-cell model from [60], details in [32]; V_O drift, Schottky and Poole–Frenkel transport, Cu as modulation of TiN/SiOx Schottky barriers. One parameter set per regime (n_VO, n_Cu) chosen to reproduce the centroid; how the sets were found (fit, search, by hand) and whether they are unique is not stated.
- **Ensemble ⟨n_VO⟩ (p. 10).** "By weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions, an ensemble averaged defect state expectation value is obtained." Averaging scale (linear or logarithmic) not stated.
- **Plasma simulation (pp. 26–27).** 2D/3V PIC-MCC with hybrid neutral transport, surface-coverage model, ML surrogate for sputtering trained on Tridyn; OpenFOAM v12; one condition only: 5 % O2, 0.5 Pa, 300 K, V_rf = 250 V. No mapping from V_rf to the experimental 100–200 W is given. Deposition rate underestimated ≈10×; Γ_Si taken from experimental growth rates (values not given).
- **MD (pp. 28–30).** LAMMPS, ReaxFF + ZBL; 1150 Si + 2300 O in 3.65 × 3.75 × 3.75 nm³; O removal in Δx = 0.1 steps with 1500 K relaxation and 10 K/ps quench; Ar at ≈35 eV, random lateral positions, 1 ps impact + 1 ps relaxation per ion, flux ratio 0–1 (41 log-spaced samples); defect definitions by distance cutoffs and cone test; weak 2D Gaussian smoothing of maps (σ ≈ 0.1 in x, 5 samples in flux ratio). One structure series (one random seed) per x is implied; replicas are not mentioned.
- **Thermal model (SI pp. 8–9).** 2D Crank–Nicolson, one 25 eV electron in one surface cell.
- **Left unstated:** number of wafers and devices per process condition; how many curves per device; the cross-validation objective for the SOM and whether CV folds were split by wafer or by device; the aggregation rule from 1156 neurons to seven regimes; the definition of the 16.5 %/17.1 % deviations; uncertainty on any yield, on ⟨n_VO⟩ or on the Eq. (1) coefficients; how CIC parameter sets were chosen and whether they are unique; the averaging used for ⟨n_VO⟩; the power-to-V_rf mapping for the plasma model; Cu-layer thickness and its radial profile; SiOx thickness and its radial profile; any experimental measurement of SiOx stoichiometry across the wafer; O− ion flux and energy at the substrate; the number of MD replicas.

## 5. Supplementary material

The Supplementary Information (Figs. S1–S7, Table S1, SI methods) is appended to the arXiv PDF and was read. Items the main text refers to: enlarged U-matrix (Fig. S1, present); "representative spatial cluster distributions" (Fig. S2, present); target poisoning (Fig. S4 overlay, present in part: the target-surface stoichiometry profile itself is drawn only as an overlay); electric potential (Fig. S4, present); electron energies and thermalization (Fig. S5 and text, present; the 10–26 eV electron energy distribution itself is not plotted); residual stress (Fig. S7, present); hybrid bulk/surface applicability and equilibration check (SI S2.1, present). The CIC model and its parameter sets are deferred to [32] (arXiv:2609.10799); device fabrication and characterization to [31]. No ancillary files on arXiv.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." (p. 30). No code availability statement.

## 7. Headline claims

1. A multiscale framework connecting plasma-defined deposition conditions to device functionality is established (abstract S2; Conclusion p. 18). Tier 2.
2. Device behavior does not emerge from deterministic process-to-performance mappings but from a probabilistic cascade (abstract S3; Discussion p. 16; Conclusion p. 18). Tier 2.
3. Data-driven clustering reveals a continuous functional state space composed of operational switching types (abstract S4; Sec. II A p. 8). Tier 2.
4. Inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor of structural disorder and defect topology (abstract S4; Sec. III p. 17). Tier 2.
5. The latent descriptor is strongly coupled to Cu redistribution (abstract S5; Eq. 1, Fig. 6a; Sec. III p. 17). Tier 2.
6. Wafer position is the dominant source of systematic variability, through plasma-induced gradients in stoichiometry and ion-to-deposited-particle ratio (Sec. II B p. 10; Sec. III p. 16; Conclusion p. 18). Tier 2.
7. A stoichiometry-dependent atomistic transition near x ≈ 1.7 provides a physical origin for the reconstructed defect landscape (Sec. II C p. 15; Conclusion p. 18). Tier 2.
8. Macroscopic switching arises from ensemble integration across heterogeneous subdomains, explaining the variability of large-area devices (abstract S6; Sec. III p. 17). Tier 2.
9. The findings shift the perspective toward probabilistic defect-state design and establish a framework for understanding and controlling variability (abstract S7; Conclusion p. 19). Significance.

## 8. Open questions

- Q-1 (p. 7). What is the "mean percentage deviation" of 16.5 % and 17.1 %, computed on min-max-normalized log-current curves, and why is a ~17 % deviation evidence of "statistical robustness"?
- Q-2 (p. 22, Table I). What objective did the 5-fold cross-validation of an unsupervised SOM minimize, and were folds split by wafer or by device? η = 0.01 sits at the edge of its search range.
- Q-3 (p. 22). How exactly were 1156 neurons aggregated into seven regimes ("guided by feature engineering"), and how robust is the count of seven?
- Q-4 (p. 8). Is the continuity of the SOM landscape a property of the data, or of a topology-preserving method that interpolates between neighbours by construction? Is there a null comparison?
- Q-5 (Fig. 5). How many wafers and devices sit behind each (P, t) panel, were all six combinations measured or are some KDE interpolations, and what are the uncertainties on the yields?
- Q-6 (Fig. 5, Fig. S2). Device positions cover roughly |x|, |y| ≲ 37 mm; how many devices lie at r > 40 mm, where much of the radial "amplification" in Figs. 5 and 6b sits?
- Q-7 (Fig. S2a vs S2c). Two wafers at the same nominal 125 W/50 s look very different; which recorded or unrecorded variables (O2 fraction, t_deg, U_sweep, protocol, date) differ between them?
- Q-8 (Fig. 6a, Eq. 1). How were the seven (n_VO, n_Cu) pairs obtained, are they unique, and what are their uncertainties? Four of the seven points sit at n_Cu = 0.50 nm⁻³ exactly; how is a 3-parameter fit to effectively three informative points evidence of a "shared trajectory"?
- Q-9 (Eq. 1). With the printed n_VO^min = 0.02 nm⁻³, Eq. (1) gives n_Cu(0.030) ≈ 0.14 nm⁻³, against the plotted 0.08; the plotted curve crosses zero near 0.0235. Is n_VO^min rounded too coarsely?
- Q-10 (Fig. 6b). Is ⟨n_VO⟩ an arithmetic or a logarithmic (geometric) average? Recomputing from Fig. 5 suggests a log-average.
- Q-11 (pp. 26–27). The plasma model is run at one condition (5 % O2, V_rf = 250 V); how does it support any power- or time-dependent statement?
- Q-12 (Fig. 8 vs Fig. 7). MD uses 35 eV Ar+; the plasma model gives 25–28 eV at the centre and ≈15–19 eV at the edge. Why 35 eV?
- Q-13 (Fig. 8 caption). The caption gives x ∈ [0, 1]; axes and text give 1–2.
- Q-14 (Fig. 8a vs Fig. 6b). At flux ratio ≈ 1, MD n_VO changes by less than a factor 1.5 between x = 1.7 and x = 1.25, while the reconstructed ⟨n_VO⟩ rises about 5–8× from centre to edge. How does the MD provide "the atomistic basis" for the landscape?
- Q-15 (p. 25, Fig. 9). If SiOx stoichiometry drives function, why is the O2 flow fraction (5–25 %) the least influential parameter, while the plasma model at 5 % O2 gives a sub-stoichiometric film?
- Q-16 (p. 20, Fig. 9). The Cu deposition time (1.3–1.9 s) and any radial profile of the Cu or SiOx thickness are not among the eight KDE parameters. Could the radial dependence come from film-thickness or Cu-loading non-uniformity?
- Q-17 (pp. 12–13). Negative oxygen ions (O−) are simulated but their flux and energy at the substrate are not reported. Were they considered as a radial damage source?
- Q-18 (p. 13). The simulated deposition rate is ≈10× too low; how confident is the simulated radial stoichiometry profile, given no experimental composition measurement across the wafer?
- Q-19 (p. 15). Stress values are quoted to 0.01 MPa, yet the SI reports deviations up to 166.56 % for stress on further equilibration. Also, −(pxx+pyy+pzz)/3 with pzz ≈ 0 equals 2/3 of the biaxial stress; was the factor applied?
- Q-20 (p. 17). What is the "defect-correlation length" the device sizes are said to exceed by "several orders of magnitude", and where is it measured?
- Q-21 (p. 18). Where is the "weak dependence on device area within the investigated 100–2500 µm2 range" shown? Fig. 9 shows A_device near zero sensitivity; is ensemble averaging over more subdomains not expected to reduce, rather than explain, device-to-device variability?
- Q-22 (p. 14). The text says DB, NBO and V_O densities are "separated by one order of magnitude each"; Fig. 8a reads as factors of ≈3–4.
- Q-23 (p. 26). "As discussed in Section III, this process step is most influential linking process to device parameters": where in Sec. III is this shown?
- Q-24 (p. 19 vs p. 20 vs p. 25). The gas ratio is written F_O2/F_total (5–25 %) in the methods and F_Ar/F_O2 in Table II and Fig. 9.
- No text addressed to a reviewer or an AI system was found.
