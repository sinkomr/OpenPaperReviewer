# Phase 0: Extraction

## 1. Bibliographic header

- Title: From Processing to Functionality: Engineering Accessible Material States in Cu-Embedded SiOx Memristive Devices
- Authors as printed: Tobias Gergs, Rouven Lamprecht, Sahitya Yarragolla, Ole Gronenberg, Luca Vialetto, Hermann Kohlstedt, Thomas Mussenbrock, Jan Trieschmann
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2609.30047v1, submitted 24 Sep 2026. Public.
- Notices: the abstract page (https://arxiv.org/abs/2609.30047v1) shows no comment, correction or withdrawal and no ancillary files; single version v1.
- The supplementary information is inside the same PDF (48 pages). Main text is dated 25 Sep 2026, supplement 24 Sep 2026.

## 2. Abstract (verbatim)

"Resistive switching in oxide-based devices is widely governed by stochastic defect processes, yet a predictive link between fabrication conditions and functional behavior remains elusive. Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems. By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations, we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence. Data-driven clustering reveals a continuous functional state space composed of operational switching types, while inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology. This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics. Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices. These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability in such oxide-based systems, such as memristive or resistive-switching devices."

The listing abstract agrees.

## 3. Figures, tables, equations

- Fig. 1-3 (p. 4-6): schematics of deposition, wafer variability, information flow.
- Fig. 4 (p. 7): SOM U-matrix (34x34), seven-class aggregation, per-class curves (gray data, black CIC, colored centroid), min-max normalized. Text: deviations 16.5 % (experiment-centroid), 17.1 % (simulation-centroid).
- Fig. 5 (p. 9): class yields vs r_wafer for 125 and 200 W at 50, 75, 100 s. Read from pixel colors (about ±2 points). Capacitive at r≈0 / r≈50: 125 W 50 s 28/6; 125 W 100 s 45/13; 200 W 50 s 51/7; 200 W 75 s 53/13; 200 W 100 s 52/21.
- Eq. (1) (p. 9): n_Cu = n_max[1-exp(-k(n_VO - n_min))], n_max 0.50 nm^-3, k 32.7 nm^3, n_min 0.02 nm^-3, "relative error of 2.53 %".
- Fig. 6a (p. 10): seven (n_VO, n_Cu) points: (0.03, 0.08), (0.05, 0.30), (0.08, 0.40), (0.3, 0.5), (0.8, 0.5), (3, 0.5), (6, 0.5) nm^-3. Fig. 6b: <n_VO> vs r and t; read from colors: 125 W 50 s about 0.13 at r=0 and 1.0 at r=50; 200 W 50 s about 0.11 and 0.55 (color bins are about ±15 %).
- Fig. 7 (p. 12): one plasma simulation (5 % O2, 0.5 Pa, V_rf 250 V): x 1.7 (r<20 mm) to 1.25 (r=50); Ar+ flux 1.2e18 m^-2 s^-1 to about 0.07e18; mean Ar+ energy 26-28.5 eV in the center, about 17 eV at the edge.
- Fig. 8 (p. 14): MD maps vs x (1-2) and Ar+/Si flux ratio (1e-3 to 1): DB, NBO, V_O densities; n_SiSi/n_SiO; mass density (2.20-2.45 g cm^-3, increasing toward x=1). Caption says x in [0,1].
- Fig. 9 (p. 24): sensitivity: r_wafer about 15 %, t about 6 %, P about 5.6 %, t_measure about 2 %, t_deg about 1.7 %, U_sweep about 1.5 %, area about 0.8 %, Ar/O2 about 0.
- Fig. 10 (p. 27): plasma simulation domain. Table I: SOM hyperparameters (1156 neurons). Table II: KDE bandwidths.
- S1 (enlarged U-matrix); S2 (six wafer maps, re-centered); S3 (<n_Cu> maps); S4 (electron density, potential); S5 (electron-impact heating, a-SiO2 and a-SiO1.3 at 0.1, 1, 10 ps); S6 (atom renderings); S7 (stress map, -480 to +80 MPa); Table S1 (thermal parameters: k 1.3 SiO2, 10 SiO W/m/K).

## 4. Methods

- Samples: TiN/SiOx/Cu/SiOx/TiN, "more than 50,000 devices" on 50 4-inch wafers over three years; area 100-2500 um^2; SiOx by RF sputtering 100-200 W, O2 fraction 5-25 %, 32-145 s; Cu 40 W, 1.3-1.9 s. The Results section says 50,000 I-V characteristics; the clustering section says more than 50,000 curves from 50 wafers. Figures show pooled, KDE-weighted data; no per-condition counts.
- Electrical: HP 4156A, 0.1-1 s per step, 1-1.8 V, degradation time 3 days to 3 months.
- Clustering: log current, |V|<0.1 V removed, each curve min-max normalized; MiniSom, 1156 neurons; aggregation into seven classes "guided by feature engineering".
- Yield: KDE in 8 parameters, class/total density ratio; off-center wafers re-centred by minimizing azimuthal variance of class distributions (SI S1.2).
- Device model: 1D cloud-in-a-cell from arXiv:2609.10799 [32].
- Plasma: 2D/3V PIC-MCC with ML sputter surrogate. MD: ReaxFF/ZBL, 1150 Si, Ar at about 35 eV, 1 ps + 1 ps per impact.
- Left unstated: per-condition sample counts and number of wafers per condition; uncertainties on yields; how the seven classes were cut from the SOM; how CIC parameters were chosen (given only in [32]); deposition rates used to set Ar+/Si; film thicknesses; wafer-centre offsets; definition of "mean percentage deviation".

## 5. Supplementary material

Supplied in the PDF. The text refers to target-stoichiometry information "see Supplementary Information" (shown only as an overlay in Fig. S4) and to a discussion of the hybrid MD setup (present in S2.1).

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. Framework connecting plasma conditions to device functionality (Abstract; IV), tier 2.
2. Behavior is a probabilistic cascade, not deterministic mapping (Abstract; III), tier 2.
3. Clustering reveals a continuous functional state space of switching types (Abstract; II A), tier 2.
4. Reconstructed V_O density is a latent descriptor of disorder and topology (Abstract; III), tier 2.
5. Descriptor strongly coupled to Cu redistribution and electrical response (Abstract; III), tier 2.
6. Ensemble integration explains variability of large-area devices (Abstract; III), tier 2.
7. Wafer position is the dominant variability source via plasma gradients (IV), tier 2.
8. Atomistic transition provides physical origin of the reconstructed defect landscape (IV), tier 2.
9. Framework for understanding and controlling variability (Abstract; IV), tier 2.

## 8. Open questions

- Q-1: Are the n_Cu values in Fig. 6a outputs of a fit or inputs chosen beforehand? (p. 9-10)
- Q-2: Is the "expected value" in Fig. 6b an arithmetic mean? (p. 10)
- Q-3: Does Eq. (1) with the printed coefficients reproduce Fig. 6a and the quoted 2.53 %? (p. 9)
- Q-4: Do the MD V_O densities at the simulated wafer conditions give the radial rise of Fig. 6b? (p. 12-14)
- Q-5: Does MD mass density fall with oxygen deficiency as the text says experiments do? (p. 15)
- Q-6: Is there a discontinuity at x = 1.7 in Fig. 8b? (p. 14)
- Q-7: Why 35 eV in MD when Fig. 7c stays below 29 eV? (p. 28)
- Q-8: Do thermalization times in the text match Fig. S5? (p. 13)
- Q-9: Does Fig. 5 support opposite time trends at 125 and 200 W? (p. 8-9)
- Q-10: How can averaging over many subdomains give large device-to-device variability with little area dependence? (p. 17-18)
- Q-11: Does the wafer re-centering procedure build radial symmetry into the radial trends? (SI p. 40)
- Q-12: Why no O2-fraction dependence if a plasma-set stoichiometry gradient drives the radial trend? (p. 25)
