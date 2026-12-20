# Phase 0: Extraction

Review mode: standard (no concerns given; the run is automated and the intake question was not asked).

Page numbers are PDF pages of arXiv:2609.30047v1 (48 pages: main text p. 1-31, references p. 32-37, Supplementary Information p. 38-48, which has its own page numbers 1-11). "SI p. n" means the supplementary page number.

## 1. Bibliographic header

- **Title:** From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices
- **Authors as printed:** Tobias Gergs, Rouven Lamprecht, Sahitya Yarragolla, Ole Gronenberg, Luca Vialetto, Hermann Kohlstedt, Thomas Mussenbrock, Jan Trieschmann
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-lists cs.LG, physics.plasm-ph)
- **Identifier:** arXiv:2609.30047
- **Version reviewed:** v1, submitted 24 Sep 2026 (the PDF is dated 25 September 2026; the SI title page 24 September 2026)
- **Publicly available:** yes (https://arxiv.org/abs/2609.30047v1)
- **Notices on the landing page:** none. The abstract page (fetched 2026-12-20) shows one version, no comments field, no journal reference, no DOI, no withdrawal or correction notice, and no ancillary files.

## 2. Abstract (verbatim, from the PDF, p. 2)

"Resistive switching in oxide-based devices is widely governed by stochastic defect processes, yet a predictive link between fabrication conditions and functional behavior remains elusive. Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems. By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations, we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence. Data-driven clustering reveals a continuous functional state space composed of operational switching types, while inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology. This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics. Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices. These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability in such oxide-based systems, such as memristive or resistive-switching devices."

The abstract on the arXiv listing is the same text (with SiO$_x$ in TeX form).

## 3. Figures, tables and equations

Values marked "read" were taken from panels rendered at 300 dpi and sampled by pixel against the axis ticks or the colour bar; the uncertainty given is the reading uncertainty. Colour maps in the paper are drawn as filled contours, so a colour-map reading is one contour bin (a factor of about 1.2 wide on the log scales).

- **Fig. 1 (p. 4).** Schematic of the reactive sputter deposition process. No data.
- **Fig. 2 (p. 5).** Schematic of wafer-scale variability and the TiN/SiOx/Cu/SiOx/TiN stack. No data.
- **Fig. 3 (p. 6).** Schematic of the forward- and reverse-engineering information flow. No data.
- **Fig. 4 (p. 7).** (a) SOM U-matrix, 34 x 34 neurons, with centroid curves; (b) aggregation into seven regimes; (c) per regime, 200 randomly selected min-max-normalized experimental I-V curves (gray), the regime centroid (colour) and the CIC simulation (black). Text, p. 7: "mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid)". Seen in panel c: in the "capacitive" panel the gray curves fill the whole normalized range 0-1 and the black simulated curve is a noise-like trace spanning 0-1 while the centroid lies near 0.7-0.85; in "leakage" the simulated curve also carries large noise-like excursions.
- **Fig. 5 (p. 9).** Stacked "generalized manufacture yields" of the seven regimes against r_wafer (0-50 mm) for six conditions: 125 W and 200 W, each at 50, 75 and 100 s. No uncertainty bands; the number of wafers or devices behind each panel is not given. Read (band thickness, +/- 1 percentage point): 
  - 125 W/50 s: r = 0: capacitive 28, leakage 35, hysteretic leakage 12, gradual 3, abrupt 9, hysteretic resistive 5, resistive 8 (%); r = 50 mm: 6, 5, 2, 17, 20, 21, 28.
  - 125 W/100 s: r = 0: 45, 23, 10, 2, 7, 6, 7; r = 50 mm: 13, 15, 3, 12, 14, 22, 23.
  - 200 W/50 s: r = 0: 51, 15, 7, 3, 7, 8, 10; r = 50 mm: 6, 12, 8, 17, 24, 14, 18.
  - 200 W/100 s: r = 0: 51, 10, 11, 2, 8, 9, 8; r = 50 mm: 20, 6, 10, 20, 18, 12, 15.
- **Eq. (1) (p. 9).** n_Cu = n_Cu^max [1 - exp(-k (n_VO - n_VO^min))], with "a relative error of 2.53 %" and coefficients "n_Cu^max = 0.50 nm^-3, k = 32.7 nm^3 and n_VO^min = 0.02 nm^-3".
- **Fig. 6 (p. 10).** (a) n_Cu against n_VO for the seven regimes, with the Eq. (1) curve. Read (marker centres, +/- 2 %): (n_VO, n_Cu) in nm^-3 = capacitive (0.030, 0.08), leakage (0.050, 0.30), hysteretic leakage (0.079, 0.40), gradual switching (0.30, 0.50), abrupt switching (0.79, 0.50), hysteretic resistive (3.0, 0.50), resistive (6.0, 0.50). The plotted curve crosses n_Cu = 0 at n_VO = 0.024 +/- 0.001 nm^-3. (b) "expected value of the oxygen vacancy densities" against r_wafer and t_SiOx for 125 W and 200 W. Read (contour bins): 125 W/50 s: 0.11-0.14 (r = 0), 0.17-0.21 (20 mm), 0.40-0.48 (30 mm), 0.91-1.11 (50 mm); 125 W/100 s: 0.09-0.11, 0.17-0.21, 0.21-0.26, 0.49-0.59; 200 W/50 s: 0.09-0.11, 0.14-0.17, 0.21-0.26, 0.49-0.59; 200 W/100 s: 0.09-0.11, 0.17-0.21, 0.21-0.26, 0.32-0.39 nm^-3.
- **Fig. 7 (p. 12).** Plasma simulation at one condition ("5 % O2, 0.5 Pa, 300 K, Vrf = 250 V, and VSB = -110 V"). Read: (a) x = 1.71-1.72 for r = 0-10 mm, 1.68 at 20 mm, 1.58 at 30 mm, 1.44 at 40 mm, 1.26 at 50 mm (+/- 0.02). (b) Ar+ flux 1.20e18 m^-2 s^-1 for r < 18 mm, a step down to about 1.03e18 at 20 mm, 0.78e18 at 30 mm, 0.45e18 at 40 mm, 0.08e18 at 50 mm (+/- 0.03e18). (c) mean Ar+ energy 26.5 eV (0-10 mm), 28 eV (10-20 mm), 25 eV just beyond 20 mm, 24 eV at 30 mm, 21.5 eV at 40 mm, 16-17 eV at 50 mm (+/- 0.5 eV); the changes at r = 10 mm and 20 mm are abrupt steps. Text, p. 12-13: target oxidation "between 0.9 at the center of the racetrack up to 1.8 at the target center"; electron energy "10 eV to 26 eV"; deposition rate underestimated "by approximately one order of magnitude".
- **Fig. 8 (p. 14).** MD maps against x (1.0-2.0) and Ar+/Si flux ratio (1e-3 to 1, log axis). The caption says "x ∈ [0, 1]" and "mean ion energies of 35 eV". Read (contour bins, nm^-3): (a) n_VO at flux ratio 1e-3: 0.05-0.06 (x = 2.0), 0.14-0.17 (1.8), 0.21-0.26 (1.7), 0.26-0.32 (1.5 and 1.25), 0.33-0.39 (1.0); n_VO at flux ratio 1: 0.21-0.26 (2.0), 0.61-0.73 (1.7), 0.75-0.90 (1.5, 1.25 and 1.0); n_VO at ratio 0.1: 0.33-0.39 (1.7), 0.61-0.73 (1.25). n_DB: 2.1-2.5 (x = 2.0, ratio 1e-3), 6.0-7.1 (1.7, 1e-3), 9.0-10.4 (1.25 to 1.7, ratio 1), 7.3-8.8 (1.25, ratio 0.1). n_NBO: 0.6-0.7 (2.0, 1e-3), 2.1-2.5 (1.7, ratio 1), 1.7-2.1 (1.25, ratio 0.1), 3.9-4.7 (2.0, ratio 1). (b) n_Si-Si/n_Si-O (bins of 0.1): < 0.1 for x >= 1.7, 0.1-0.2 at 1.6, 0.2-0.3 at 1.5, 0.5-0.6 at 1.25, 0.9-1.0 at 1.0, nearly independent of flux ratio. (c) density (bins of 0.025 g cm^-3) at ratio 1e-3: 2.20-2.22 (x = 2.0 to 1.7), 2.23-2.25 (1.5), 2.30-2.32 (1.25), 2.35-2.37 (1.0); at ratio 1: 2.28-2.30 (2.0 to 1.5), 2.35-2.37 (1.25), 2.38-2.40 (1.0). Text, p. 13: Ar content "1.23 ± 0.37 nm^-3"; p. 15: residual stress "between -53.48 MPa and -456.45 MPa".
- **Table I (p. 22).** SOM hyperparameters: 1156 neurons (search 9-5776), learning rate 0.01, sigma 10, 1e5 iterations, rectangular topology, Euclidean distance.
- **Table II (p. 23).** KDE: exponential kernel; bandwidths (normalized units) A_device 0.26, F_Ar/F_O2 5.11, P_SiOx 0.16, t_SiOx 0.10, r_wafer 0.05, t_measure 0.14, U_sweep 0.16, t_deg 0.10.
- **Fig. 9 (p. 24).** Maximum yield change per process parameter, mean and r.m.s. deviation across the seven clusters. Read (+/- 0.5 points): r_wafer 15 (range 7-23), t_SiOx 6 (2-10), P_SiOx 5.5 (1-10), t_measure 2, t_deg 1.7, U_sweep 1.5, A_device 0.8, F_Ar/F_O2 about 0.
- **Fig. 10 (p. 27).** Schematic of the cylindrical simulation domain and magnetic field.
- **Fig. S1 (SI p. 2).** Enlarged U-matrix.
- **Fig. S2 (SI p. 3).** Six example wafer maps of regime labels. Conditions: a) 125 W, 50 s; b) 125 W, 100 s; c) 125 W, 50 s; d) 170 W, 40 s; e) 200 W, 32 s; f) 200 W, 62 s. Seen: maps a) and c), both 125 W/50 s, differ strongly (a: mixed, c: a leakage-dominated centre about 25 mm in radius with a resistive rim). The device field is an octagon with flats at about +/- 38 mm; the fitted symmetry centres (black crosses) are offset from the wafer centre by roughly 5-12 mm.
- **Fig. S3 (SI p. 4).** Expected Cu density map (stated to be redundant with Fig. 6b).
- **Fig. S4 (SI p. 5).** Electron density and potential in the r-z plane. The domain spans r = 0-5 cm and z = -3.5 to +3.5 cm; peak plasma potential about 30 V, self-bias about -110 V.
- **Fig. S5 (SI p. 6).** Transient heat response to a single 25 eV electron (upper bound), relaxation in 1-10 ps.
- **Fig. S6 (SI p. 7).** Renderings of MD cells. Text SI p. 5: "The reduced oxygen content together with the increasing mass density (see main text) results in noticeably smaller simulation cell volumes."
- **Fig. S7 (SI p. 8).** Stress map, +80 to -480 MPa, linear flux-ratio axis.
- **Table S1 (SI p. 9).** Heat-model parameters; mass density a-SiO2 2200 kg m^-3, SiO 2130 kg m^-3.
- **SI p. 10.** After extra equilibration (90 ps + 10 ps): mean deviations 3.22 % (DB), 1.80 % (NBO), 19.18 % (V_O), 0.01 % (Si-O), 1.92 % (Si-Si), 0.09 % (density), "up to 166.56 %" (stress).

## 4. Methods

- **Samples (as stated each time).** Abstract: "more than 50,000 experimentally characterized devices". Results, p. 6: "50,000 individual I-V characteristics". Methods, p. 19: "more than 50,000 devices designed as TiN/SiOx/Cu/SiOx/TiN stack and fabricated across 50 individual 4-inch wafers ... accumulated over three years of empirical process optimization". Methods, p. 21: "more than 50,000 experimentally measured I-V characteristics obtained from 50 wafers". Figures show data for: the whole set (Fig. 4, Fig. 9), six process conditions (Fig. 5, Fig. 6b), and six individual wafers (Fig. S2).
- **Fabrication (p. 20).** Thermally oxidized 4-inch Si; device areas 100-2500 µm^2; sequential RF magnetron sputtering at 13.56 MHz, target-to-substrate distance 7 cm; SiOx from a Si target at 100-200 W, O2 flow fraction 5-25 %, deposition time 32-145 s "(to explore the influence of different SiOx thicknesses)"; sub-monolayer Cu at 40 W in Ar for 1.3-1.9 s; SiO passivation by thermal evaporation; TiN by reactive DC sputtering.
- **Electrical measurement (p. 20).** Probe station with HP 4156A; bipolar sweeps; time per voltage step 0.1-1 s; maximum amplitude 1-1.8 V; time since fabrication 3 days to 3 months.
- **Clustering (p. 21-22).** Curves of up to 203 points, interpolated to a common length; voltage normalized by sweep range; points with |V| < 0.1 V removed; log10 of |I|; each curve min-max normalized to 0-1; MiniSom SOM; hyperparameters from "five consecutive 5-fold cross-validated grid searches"; 1156 neurons aggregated to seven classes, "guided by feature engineering". k-means, spectral clustering and HDBSCAN were tried and "failed to produce physically interpretable and functionally coherent cluster representations".
- **Yields (p. 23-25).** Eight process parameters (A_device, F_Ar/F_O2, P_SiOx, t_SiOx, r_wafer, t_measure, U_sweep, t_deg); one KDE for all data and one per class; yield = ratio of the two; bandwidths by cross-validated grid search; sensitivity = maximum yield change along one parameter with the others marginalized.
- **Wafer position (SI p. 2-3).** For wafers "processed off-center", the symmetry centre was "determined by minimizing their azimuthal variance" of the cluster distributions, and r_wafer is measured from that fitted centre.
- **Device model (p. 25-26).** 1D cloud-in-a-cell model from Refs. [60] and [32]; oxygen-vacancy drift, Schottky and Poole-Frenkel transport, Cu through the Schottky barriers. p. 26: the state variables "should therefore be interpreted as effective latent descriptors of the internal transport environment rather than direct physical concentrations."
- **Plasma model (p. 26-27).** 2D/3V PIC-MCC, cylindrical symmetry, Ar/O2 chemistry, surface coverage model with sites s-Si, s-SiO, s-SiO2, machine-learning surrogate for sputter yields trained on Tridyn data, OpenFOAM 12. One condition simulated.
- **MD (p. 27-30).** LAMMPS, ReaxFF with ZBL; 1150 Si + 2300 O reference cell (3.65 x 3.75 x 3.75 nm^3); sub-stoichiometric cells made by sequential random O removal in steps of 0.1, each relaxed at 1500 K for 100 ps and cooled at 10 K/ps; Ar impacts "with an impact energy of approximately 35 eV, based on the plasma simulations"; 1 ps impact plus 1 ps relaxation per ion; flux ratios 0 to 1; bond cutoffs 1.8 Å (Si-O) and 2.7 Å (Si-Si); V_O identified from under-coordinated Si pairs separated by 2.7-3.2 Å with a cone test; maps smoothed with a 2D Gaussian (sigma of one stoichiometry step and five of 41 flux-ratio samples).

**Left unstated.**
- The exact number of devices and curves, how many curves per device, and whether any curves were excluded.
- How many wafers and devices lie at each (power, time) condition shown in Fig. 5 and Fig. 6b, and any uncertainty on the yields.
- The SiOx film thickness (or deposition rate) for each power and time, and its radial uniformity; the radial uniformity of the Cu dose. Cu deposition time (1.3-1.9 s) is not among the eight KDE parameters.
- Any measurement of film stoichiometry.
- The features and rule used to merge 1156 neurons into seven classes; the objective minimized in the SOM cross-validation; the definition of "mean percentage deviation".
- How the seven device-model parameter sets were obtained, and which parameters differ between them (given only in Ref. [32]).
- How the "expected value" of n_VO in Fig. 6b is formed (arithmetic or logarithmic mean).
- Which sputter power the plasma simulation (Vrf = 250 V) corresponds to; the real chamber radius; the radial profile of the simulated Si flux.
- The number of independent MD realizations per map point, and statistical uncertainties of the maps.

## 5. Supplementary material

Supplied: the Supplementary Information is part of the arXiv PDF (p. 38-48) and was read. Every supplementary item the main text refers to (enlarged U-matrix, wafer maps, target poisoning and potential, electron heating, hybrid-MD justification, equilibration test, stress) is present. One reference is loose: the main text (p. 12) points to the SI for the target oxidation values 0.9-1.8, which the SI shows only as a colour overlay in Fig. S4.

No ancillary files on arXiv.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." (p. 30). No code statement.

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems" (abstract) | 2 |
| H2 | "device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence" (abstract) | 2 |
| H3 | "Data-driven clustering reveals a continuous functional state space composed of operational switching types" (abstract) | 2 |
| H4 | "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology" (abstract) | 2 |
| H5 | "This latent descriptor is strongly coupled to both Cu redistribution and electrical response" (abstract) | 2 |
| H6 | "wafer position emerges as the dominant source of systematic variability through plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio" (conclusion, p. 18) | 2 |
| H7 | "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices" (abstract; presented as an argument) | 2 |
| H8 | "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed defect-state landscape" (conclusion, p. 18) | 2 |

## 8. Open questions

- Q-1 (p. 9-10): Is the n_VO map of Fig. 6b anything other than a re-encoding of the Fig. 5 yields with seven fixed numbers, and which kind of mean is the "expected value"?
- Q-2 (p. 9, 25): How were the seven (n_VO, n_Cu) pairs of Fig. 6a obtained, are they unique, and which other model parameters change between regimes?
- Q-3 (p. 9): Do the printed coefficients of Eq. (1) reproduce the stated 2.53 % error, and how many of the seven points constrain the fit?
- Q-4 (p. 12-14): Does the MD defect map, followed along the simulated radial path (x and flux ratio against r), reproduce the radial rise of Fig. 6b?
- Q-5 (p. 12, 29, Fig. 8 caption): Why is the MD ion energy 35 eV when Fig. 7c gives 16-28 eV?
- Q-6 (p. 13, 25): Is the simulated stoichiometry (1.25-1.7 at 5 % O2) compatible with a deposition rate missed by a factor of ten, with the "poisoned-mode" description, and with the absence of any dependence on O2 fraction in Fig. 9?
- Q-7 (p. 20): Could SiOx thickness (set by deposition time and by radial deposition non-uniformity) and Cu dose explain the time and radius dependence without any change in defect density?
- Q-8 (p. 9, SI p. 3): How many wafers support each panel of Fig. 5, given that two wafers at 125 W/50 s differ so much in Fig. S2?
- Q-9 (SI p. 2-3): Does fitting each wafer's symmetry centre to the cluster map inflate the r_wafer sensitivity, and how many devices lie beyond about 40 mm?
- Q-10 (p. 14-15, SI p. 5): The simulated density rises as x falls; is that "consistent with experimentally observed reductions in density" [40]?
- Q-11 (p. 14): Is x ≈ 1.7 a transition, or the position of the lowest contour level of a smoothly varying bond ratio?
- Q-12 (p. 17-18): Does averaging over many subdomains explain large device-to-device variability, and is the weak area dependence compatible with it?
- Q-13 (p. 7, Fig. 4c): Are "capacitive" curves a physical regime or measurements at the noise floor stretched by per-curve min-max normalization? Absolute currents per regime are not shown.
- Q-14 (Fig. 8 caption, Fig. S7 caption): "x ∈ [0, 1]" against 1.0-2.0 on the axes and in the text.
- Q-15 (p. 22): "203-dimensional feature space" although points with |V| < 0.1 V were removed from curves of up to 203 points.
- Q-16 (SI p. 5, Fig. S4): The simulation domain ends at r = 5 cm, the wafer radius; are the simulated edge gradients a property of the real chamber?
- Q-17 (p. 12, Fig. 7c): What produces the abrupt steps in mean ion energy at r = 10 mm and 20 mm?

No text addressed to a reviewer or to an AI system was found in the paper.
