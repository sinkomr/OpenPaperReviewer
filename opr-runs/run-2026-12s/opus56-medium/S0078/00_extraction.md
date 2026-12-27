# 00 Extraction

## 1. Bibliographic header

- **Title:** From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices
- **Authors (as printed):** Tobias Gergs, Rouven Lamprecht, Sahitya Yarragolla, Ole Gronenberg, Luca Vialetto, Hermann Kohlstedt, Thomas Mussenbrock, Jan Trieschmann
- **Server and identifier:** arXiv:2609.30047v1 [cond-mat.mtrl-sci], submitted 24 Sep 2026. Publicly available.
- **Notices:** none on the arXiv landing page (opened 2026-12-22). One version only; no journal reference; no ancillary files listed.
- **Pages:** 48 in the PDF: main paper pp. 1–37, Supplementary Information (SI) pp. S1–S11 (PDF pp. 38–48). Page numbers below are the printed ones.

## 2. Abstract (verbatim)

"Resistive switching in oxide-based devices is widely governed by stochastic defect processes, yet a predictive link between fabrication conditions and functional behavior remains elusive. Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems. By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations, we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence. Data-driven clustering reveals a continuous functional state space composed of operational switching types, while inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology. This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics. Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices. These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability in such oxide-based systems, such as memristive or resistive-switching devices."

The listing abstract is the same text.

## 3. Figures, tables and equations

Plot values were read from the embedded images at native resolution (600 dpi or more), by colour matching against each figure's own legend or colour bar.

| Item | Page | Shows | Values that a headline claim or an open question rests on |
|---|---|---|---|
| Fig. 1–3 | 4–6 | Schematics: deposition, wafer variability, information flow | none |
| Fig. 4 | 7 | SOM U-matrix (34 × 34), seven aggregated regimes, I–V curves per regime with centroid and CIC simulation, each min-max normalised | Mean percentage deviation 16.5 % (experiment-centroid), 17.1 % (simulation-centroid) (text, p. 7) |
| Fig. 5 | 9 | Yield of the seven regimes against wafer radius at 125 and 200 W and 50, 75, 100 s | Read-off ± 1–2 points. 125 W/50 s, centre: capacitive 28, leakage 34, hysteretic leakage 12, gradual 3, abrupt 9, hysteretic resistive 5, resistive 9 %. Same, edge (49.5 mm): 6, 5, 2, 17, 20, 21, 29 %. 200 W/50 s, centre: 51, 15, 7, 3, 8, 7, 9 %; edge: 7, 12, 8, 17, 24, 14, 18 %. No uncertainties shown |
| Eq. (1) | 9 | nCu as a saturating exponential of nVO | nCu,max = 0.50 nm⁻³, k = 32.7 nm³, nVO,min = 0.02 nm⁻³, "relative error of 2.53 %" |
| Fig. 6a | 10 | Seven (nVO, nCu) pairs "required by CIC device-level simulations" and Eq. (1) | nVO ≈ 0.03, 0.05, 0.08, 0.3, 0.8, 3, 6 nm⁻³; nCu ≈ 0.08, 0.3, 0.4, 0.5, 0.5, 0.5, 0.5 nm⁻³ |
| Fig. 6b | 10 | Map of ⟨nVO⟩ over radius and time at 125 and 200 W | Colour-band limits. 125 W, 55 s: 0.11–0.14 (r = 3 mm), 0.26–0.32 (25 mm), 0.91–1.11 nm⁻³ (49 mm). 200 W, 55 s: 0.09–0.11, 0.17–0.21, 0.49–0.60 nm⁻³ |
| Fig. 7 | 12 | One plasma run (5 % O2, 0.5 Pa, 250 V): x, Ar+ flux, Ar+ energy against radius | x = 1.72 (5 mm), 1.67 (20 mm), 1.46 (40 mm), 1.27 ± 0.02 (49.5 mm); Ar+ flux ≈ 1.2 × 10¹⁸ falling to ≈ 0.1 × 10¹⁸ m⁻² s⁻¹; energy ≈ 26 eV falling to ≈ 17 eV |
| Fig. 8a | 14 | MD densities of dangling bonds, NBO and VO against x and Ar+/Si flux ratio at 35 eV | nVO bands: x = 1.7, ratio ≈ 1: 0.60–0.73; x = 1.25, ratio ≈ 1: 0.73–0.89; x = 1.25, ratio 0.075: 0.48–0.59; x = 2.0, ratio 0.002: 0.05–0.06 nm⁻³ |
| Fig. 8b | 14 | Si-Si to Si-O bond ratio | Contours cross 0.9, 0.8 … 0.1 at x ≈ 1.04, 1.09, 1.14, 1.20, 1.28, 1.36, 1.45, 1.56, 1.69 (± 0.01) at low flux ratio |
| Fig. 8c | 14 | Mass density | Ratio ≈ 0.002: 2.20–2.22 (x = 1.7), 2.38–2.40 g cm⁻³ (x = 1.0). Density rises as x falls |
| Tables I, II | 22, 23 | SOM and KDE hyperparameters | η = 0.01 (search range [0.01, 10]); t = 10⁵ (range [10³, 10⁵]); bandwidth of rwafer 0.05, of the gas ratio 5.11 |
| Fig. 9 | 24 | Maximum yield change per process variable | rwafer ≈ 15 ± 8 %, tSiOx ≈ 6 ± 4, PSiOx ≈ 5.5 ± 4.5; all others ≤ 2 %. The bars are spread across clusters, not errors |
| Fig. 10 | 27 | Simulation domain | none |
| Fig. S1 | S2 | Enlarged U-matrix | none |
| Fig. S2 | S3 | Six wafer maps of regime | a) and c) have the same nominal setting (125 W, 50 s) and look different; measured octagon spans about ± 37.5 mm |
| Fig. S3 | S4 | Cu map calculated from Eq. (1) | called "technically redundant" by the paper |
| Fig. S4–S7, Table S1 | S5–S9 | Potential and electron density; heat pulse; MD renderings; stress map; thermal parameters | Table S1 mass density: a-SiO2 2200, SiO 2130 kg m⁻³ |

## 4. Methods as stated

- **Devices (p. 19–20).** "more than 50,000 devices designed as TiN/SiOx/Cu/SiOx/TiN stack and fabricated across 50 individual 4-inch wafers", accumulated "over three years of empirical process optimization". Area 100–2500 µm²; 100–200 W; O2 fraction 5–25 %; SiOx time 32–145 s; Cu at 40 W for 1.3–1.9 s.
- **How the sample is given elsewhere.** Abstract: "more than 50,000 experimentally characterized devices". Sec. II A (p. 6): "50,000 individual I–V characteristics". Sec. V B (p. 21): "more than 50,000 experimentally measured I–V characteristics obtained from 50 wafers".
- **Electrical (p. 20).** Semi-automated probe station, HP 4156A, sweeps to 1–1.8 V, 0.1–1 s per step, 3 days to 3 months after fabrication.
- **Clustering (p. 21–22).** Region |V| < 0.1 V dropped, log10|I|, each curve min-max normalised; MiniSom; 1156 neurons aggregated to seven regimes "guided by feature engineering". K-means, spectral clustering and HDBSCAN "failed to produce physically interpretable and functionally coherent cluster representations".
- **Yields (p. 23–25).** Ratio of KDEs over eight variables; cross-validated bandwidths; marginalised to three variables. Wafers re-centred by minimising the azimuthal variance of the cluster distribution (SI p. 2).
- **Device model (p. 25–26).** 1D CIC with VO drift, Schottky and Poole–Frenkel transport; details in ref. [32].
- **Plasma (p. 26–27).** 2D/3V PIC-MCC, one condition. The paper says it underestimates deposition "by approximately one order of magnitude" (p. 13).
- **MD (p. 28–30).** ReaxFF/ZBL, 3450 atoms, x = 1.0–2.0 in steps of 0.1, Ar at 35 eV, flux ratio 0–1, maps Gaussian-smoothed.

**Left unstated:** rules for aggregating 1156 neurons into seven regimes; how the CIC parameters were chosen for each regime and how unique they are; how the cross-validation folds were split (by device or by wafer); number of wafers behind each (power, time) setting; any uncertainty on the yields; what kind of average ⟨nVO⟩ is; the radial Si flux; which power the simulated 250 V corresponds to; working pressure of the devices; number of independent MD configurations; any measurement of film composition, thickness or Cu content.

## 5. Supplementary material

Supplied inside the PDF (pp. S1–S11). Every SI item the main text points to was found there.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request" (p. 30). No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | More than 50,000 characterised devices | Abstract; p. 19 | 1 |
| 2 | Clustering reveals a continuous functional state space | Abstract; Sec. II A | 2 |
| 3 | Behaviour is not set by deterministic process-to-performance mapping | Abstract; Sec. IV | 2 |
| 4 | Wafer position is the dominant source of systematic variability | Sec. IV | 2 |
| 5 | That dominance acts through plasma-induced gradients | Sec. IV | 2 |
| 6 | Inverse modelling identifies VO density as the latent descriptor | Abstract | 3 |
| 7 | The descriptor is strongly coupled to Cu redistribution | Abstract | 3 |
| 8 | The descriptor is strongly coupled to electrical response | Abstract | 2 |
| 9 | Atomistic simulation gives the physical origin of the defect landscape | Sec. IV | 3 |
| 10 | Ensemble integration explains large-area variability | Abstract | 3 |
| 11 | A framework connecting plasma conditions to functionality is established | Abstract | 3 |
| 12 | Behaviour emerges from a probabilistic cascade | Abstract | 3 |
| 13 | The framework serves understanding and control of variability | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 9–10): Were the seven (nVO, nCu) pairs inferred from the data or chosen, and are they unique?
- Q-2 (p. 10): What average is ⟨nVO⟩? Does Σ Y·nVO from Figs. 5 and 6a give Fig. 6b?
- Q-3 (p. 12–14): Following Fig. 7 through Fig. 8a, does MD predict the radial rise of Fig. 6b?
- Q-4 (p. 13): If the simulated Si flux is ten times too low, can the simulated x be right?
- Q-5 (p. 15): Does Fig. 8c show the density falling with oxygen deficiency, as the text says?
- Q-6 (p. 14): Is there a transition at x ≈ 1.7 in Fig. 8b, or a contour of a smooth curve?
- Q-7 (p. 17): Does averaging over many subdomains increase or reduce device-to-device variability?
- Q-8 (p. 20, 23): Why is Cu deposition time, which was varied, not among the eight process variables?
- Q-9 (SI p. 2): Does choosing the centre by minimum azimuthal variance inflate the radial dependence?
- Q-10 (p. 21): If three other clustering methods failed, how robust are the seven regimes?
- Q-11 (SI p. 3): The wafer maps look fully filled on a grid finer than about 1000 devices per wafer allows. Are they interpolated?
- Q-12 (p. 9): Is the "power induced inversion" visible in Fig. 5?
- Q-13 (p. 25): If the yield is insensitive to 5–25 % O2, how does composition control it?
- Q-14 (p. 9): Do the printed coefficients of Eq. (1) reproduce the capacitive point?
