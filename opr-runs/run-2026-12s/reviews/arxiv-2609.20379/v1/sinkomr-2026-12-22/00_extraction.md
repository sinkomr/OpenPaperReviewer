# Extraction

## 1. Header
"Predictive Structure-to-Thermal Conductivity Modeling Framework for BEOL Interconnect Stacks in Advanced Technology Nodes Enabled by Extensive Layer-Resolved Thermal Measurements". Zifeng Huang, Yiyang Sun, Tianyu Jia, Runsheng Wang, Zhe Cheng. arXiv:2609.20379v1 (cond-mat.mes-hall), submitted 17 Sep 2026; 4 pages. Public. Abstract page opened: no correction or withdrawal notice; no ancillary files listed.

## 2. Abstract (verbatim, paper)
"The increasing structural complexity of BEOL interconnect stacks in advanced integrated circuits demands a structure-aware thermal conductivity (κ) modeling framework. However, generalizable models derived from layer-resolved thermal measurements that quantitatively capture the dependence of κ on interconnect structures remain lacking, limiting predictive thermal analysis. Here, we establish an experimentally derived, structure-aware κ modeling framework enabled by time-domain thermoreflectance (TDTR) measurements with ~100 nm depth resolution. Statistical analysis of a compiled dataset comprising over 40 experimentally measured layer-resolved κ values across diverse BEOL layers reveals a generalizable empirical structure-to-κ relationship, enabling predictive modeling based on interconnect structure. An intra-layer three-dimensional κ distribution model based on effective medium theory and realistic layouts further resolves spatial κ variations within practical interconnect layers. Together, these models establish an experimentally derived, structure-aware κ modeling framework for predictive and generalizable thermal analysis of advanced interconnect stacks and 3D ICs."
The arXiv listing abstract is the same apart from markup.

## 3. Figures, tables, equations
- Fig. 1-4 (p.3): motivation, workflow, delayering, TDTR setup schematic.
- Fig. 5 (p.3): (a) SEM of M5 and binarized image; (b) TEM with h_metal, h_total (about 0.58 ratio read); (c) table: Cu fraction M1-M5 0.18, 0.16, 0.20, 0.22, 0.23; C_v 1.98, 1.95, 2.02, 2.05, 2.07 J/cm^3-K.
- Fig. 6 (p.3): (a,b) ratio data and fits, 5x and 20x; (c) κ (±0.1 reading): 5x M1-M5 1.63, 1.17, 1.10, 1.19, 1.01; 20x 1.36, 0.99, 1.09, 1.06, 0.73; error bars about ±25%; (d) M5 sensitivity: M5 κ 0.27 to 0.16, Al/M5 TBC about -0.03, other layers about 0.
- Fig. 7 (p.4): TEM, EDS (Cu, Ta, O, Si); 200 nm scale bar.
- Fig. 8 (p.4): (b) calculated Cu wire κ vs w with DFT [7]; (c) EMT best fit vs 5x values; fit M5 about 1.14; (d) κ_die M1 1.5, M2-M5 0.95; bar chart of TBR without numeric axis, "This work ~20" m^2-K/GW.
- Equation (p.2, unnumbered): κ_eff = [(1-f)κ_die + f κ_Cu w/(w+A)] / [1 + B (f/w) (1 + w/w0)^-1]; A = 39 nm; w0 about 120 nm; B, κ_Cu, κ_die values not printed.
- Fig. 9 (p.4): (a) model contours 0.3, 1, 3, 10, 30, 100, 300 and about 46 data markers coloured on a "×4 W/m-K" scale; (b) κ vs f for several w; (c) κ vs f for several B at w = 50 nm: plateaus about 3.1, 2.05, 1.23, 0.63, 0.32, 0.14 W/m-K.
- Fig. 10 (p.4): layout, Cu-fraction and predicted κ maps, M1-M5, 500 nm cell.
- Fig. 11 (p.4): TDTR maps, (a) 20x, 3 µm step; (b) 5x, 10 µm step; (c) M1 detail, stripes about 20 µm apart.
- Fig. 12 (p.4): κ maps at 0.5, 3, 10 µm; FEA heat sources; max temperature rise at 0.30 W about 145, 122, 85 K.
- Fig. 13 (p.4): table comparing with IEDM 2025 [8], 2025 [10], 2024 [11], [9], VLSI 2024 [12].

## 4. Methods as stated
22 nm commercial chip; M1-M5 exposed by plasma FIB; Al transducer; TDTR with Ti:sapphire (Fig. 4), 5x and 20x; C_v from SEM area fraction and TEM heights; EDS/BF-TEM; EMT fit with κ_die bounded at 1.5 W/m-K, identical κ_die for M2-M5; empirical fit of B and w0; layout pixel discretisation; COMSOL FEA.
Samples: one chip (implied); layers M1-M5 (p.2). Dataset of "more than 40 layer-resolved TDTR measurement results" (p.2): composition not stated. Fig. 9a shows markers; no table.
Unstated: modulation frequency, spot sizes, Al thickness, assumed C of dielectric and Al, fit free parameters, uncertainty budget, EMT equation and geometry, linewidth per data point, source of each data point, B, κ_die and κ_Cu in the empirical model, fit method and goodness of fit, mapping procedure, FEA geometry, boundary conditions, mesh, heat-source definition.

## 5. Supplementary material
None supplied, none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims (tier)
TDTR with ~100 nm depth resolution (A-02, 1); compiled >40 values (C-01, 2); generalizable empirical structure-to-κ relationship (C-02, 2); intra-layer κ distribution model resolves spatial variations (D-02, 2); predictive and generalizable framework (E-06, 2).

## 8. Open questions
Q-1 Where do the >40 data points come from, and at what w, f, node? (p.2)
Q-2 What are B, κ_die, κ_Cu of the empirical model? (p.2)
Q-3 Does the fitted model reproduce the plotted markers? (Fig. 9a)
Q-4 What modulation frequency gives ~100 nm depth? (abstract)
Q-5 What C was assumed for porous low-k, and why is it the same for M1? (Fig. 5c)
Q-6 How many EMT fit parameters against 5 data points? (Fig. 8)
Q-7 Why do 5x and 20x maps differ? (Fig. 11a,b)
Q-8 Do the predicted maps (Fig. 10) match the measured ones (Fig. 11) in value and contrast?
Q-9 Is the FEA resolution effect due to κ or to heat-source localisation? (Fig. 12)
Q-10 Does "consistent with single-interface measurements [8]" hold? Fig. 8d has no axis.
No text addressed to a reviewer or AI was found.
