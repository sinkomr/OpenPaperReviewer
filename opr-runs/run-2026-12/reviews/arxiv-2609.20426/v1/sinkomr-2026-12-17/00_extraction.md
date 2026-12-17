# Phase 0: Extraction

Page numbers are PDF pages of the arXiv file (23 pages: main text pp. 1-12, acknowledgements and references pp. 12-18, Supporting Information SI-1 to SI-5 pp. 19-23). Figures were viewed as rendered pages; values read off plots were read from panels cropped and enlarged at 300 dpi, with the reading uncertainty given.

## 1. Bibliographic header

- **Title:** Coplanar Lateral Gating MoS2 on SrTiO3: A Unified Platform for Classical and Quantum Devices
- **Authors (as printed):** Prasad Muragesh#, Manav Murali#, Venkatesha Modur Ramachandra, Madhu Thalakulam* (# equal contribution; * corresponding). Indian Institute of Science Education and Research Thiruvananthapuram.
- **Server and identifier:** arXiv:2609.20426 [cond-mat.mes-hall], doi:10.48550/arXiv.2609.20426
- **Version reviewed:** v1, submitted 17 Sep 2026 (the only version at the time of the review, 2026-12-17). The PDF contains the main text and the Supporting Information in one file.
- **Publicly available:** yes (arXiv).
- **Landing page check:** https://arxiv.org/abs/2609.20426v1 opened in this run. No correction, comment, expression of concern or withdrawal notice is shown; no journal reference or ancillary files are listed.
- **Text addressed to a reviewer or an AI system:** none found.

## 2. Abstract (verbatim)

"Atomically thin transition-metal dichalcogenides, such as MoS₂, offer a promising route to surpass the scaling limits of silicon owing to their excellent electrostatic control and resilience to short-channel effects. Realizing this potential depends critically on gate-stack engineering, where strong gate coupling must be achieved without compromising the pristine two-dimensional interface. Here, we demonstrate a coplanar lateral-gating architecture for MoS₂ field-effect transistors fabricated directly on single-crystal SrTiO₃. The exceptionally high permittivity of SrTiO₃ enhances gate–channel coupling. The coplanar geometry eliminates the need for a separate gate insulator, reducing interface disorder. Owing to the quantum paraelectric nature, the SrTiO₃ dielectric constant increases upon cooling, enhancing the gate coupling, leading to a decrease in threshold voltage and subthreshold swing an effect that contrasts with conventional FET architectures. The dielectric-free MoS₂ surface, combined with enhanced electrostatic control, makes this architecture a promising platform for low-power two-dimensional electronics and cryogenic quantum devices."

Numbering used later: Abstract 1 "Atomically thin...", 2 "Realizing this potential...", 3 "Here, we demonstrate...", 4 "The exceptionally high permittivity...", 5 "The coplanar geometry...", 6 "Owing to the quantum paraelectric nature...", 7 "The dielectric-free MoS₂ surface...".

## 3. Figures, tables and equations

**Fig. 1 (p. 4), device architecture.**
- (a) Schematic: MoS2 flake on a 500 µm thick (100) SrTiO3 (STO) substrate; Cr/Au source (S), drain (D), four side gates (SG1-4) and four contact gates (CG1-4) in the substrate plane; back gate (BG) of silver epoxy on the back of the STO. Text p. 4: HMDS spin-coated on the STO before the PDMS dry transfer of the exfoliated flake.
- (b) Optical image; highlighted region is the measured part. All lateral gates are "~1.5 µm away from the MoS2 channel" (text p. 5). Channel length L = 25.5 µm, width W = 15.36 µm (text p. 7).
- (c) AFM line profile across the flake edge: step from about -8 to about 35 nm, i.e. 42 ± 2 nm (read from the 300 dpi crop; text says "about 42 nm ... (~60 layers)"). 42 nm / 0.65 nm per layer = 65 layers, consistent with "~60".
- (d) Raman spectrum: E2g and A1g at 383.04 and 407.76 cm^-1, separation 24.72 cm^-1 (text p. 5; 407.76 - 383.04 = 24.72, consistent).

**Fig. 2 (p. 6), room-temperature electrical characterization.**
- (a) I-V at back-gate voltage VBG = -30 to +30 V (lateral gates at 0 V). At VBG = 0, I at VSD = 0.5 V is about 0.7 µA; at +30 V about 1.4 µA; at -30 V about 0.55 µA (reading ±0.05 µA). Inset: transfer curve vs VBG, current 0.5 µA (-30 V) to 1.5 µA (+30 V) (reading ±0.05 µA). The text (p. 5) says the inset is for VSD = 10 mV; the inset currents match the VSD = 0.5 V traces of the main panel, not the 10 mV transfer curve of Fig. 2c (about 45 nA at the top).
- (b) I-V for all lateral gates at -1.5 to +1.5 V (VBG = 0): at VLG = 1.5 V, I(VSD = 0.5 V) is about 1.8 µA; at -1.5 V about 0.3 µA (reading ±0.05 µA). Inset: contact-gate voltages 1.5-3.5 V at side-gate voltage 2.5 V; traces nearly coincide.
- (c) Transfer curve vs VLG at VSD = 10 mV, log (left) and linear (right) scales. Current floor about 0.08 nA at VLG = -5 V; about 45 nA at +2 V (about 2.7 decades). Stated SS "~641 mV/dec", Vth "~ -3.39" V (ELR method; fit range not stated). A straight line through the upper, near-linear part of the linear trace (about -2.3 V to +2 V) extrapolates to I = 0 near -4.2 V (reading uncertainty about ±0.3 V).
- (d) Simulated potential maps. Top: BG configuration, colour scale 0-30 "V(a.u)", z from 0 to -500 µm. Bottom: LG configuration, scale 0-3 "V(a.u)". Text p. 8: for 3 V on the lateral gates and 30 V on the back gate, "the potential induced on the MoS2 channel from the back gate is significantly weaker (~ -0.031 V) compared to that produced by the lateral-gate (~0.056 V)". In the bottom map the region just below the channel is orange (roughly 0.5-1 on the 0-3 scale, reading uncertain), not 0.056 V.

**Fig. 3 (p. 9), temperature dependence (VBG = 0 throughout).**
- (a) I-V at VSG = 2.5 V from 300 K to 20 K: linear at 300-120 K; strongly non-linear (flat region within about ±0.1 V) at 40 and 20 K, current about ±25 µA at ±0.5 V at 20 K (reading ±2 µA).
- (b) Transfer curves vs VLG at VSD = 10 mV, log axis 1e-12 to 1e-7 A. "The traces between 300 K and 80 K is offset by 500 pA". Read at VLG = +2 V (axis allows about ±0.1 decade): RT about 5e-8 A, 200 K about 9e-8 A, 150 K about 1e-7 A, 80 K about 8e-8 A, 60 K about 7e-9 A, 40 K about 3e-9 A, 20 K peaks at about 5e-10 A near +0.5 V and falls to about 2e-10 A at +2 V. The 20 K and 30 K traces decrease with increasing VLG above about +1 V. Room-temperature trace reaches about 50 nA at +2 V (the 200 K and 150 K traces reach about 90-100 nA); Fig. 2c shows about 45 nA at +2 V, so the two agree.
- (c) Gate-channel capacitance vs T, "calculated" (blue) and "simulated" (red): calculated about 0.1 pF (300 K), 0.5 pF (100 K), 8.4 pF (10 K); simulated about 0.3 pF (300 K), 1 pF (100 K), 11 pF (10 K) (reading ±0.1 pF at the low end, ±0.5 pF at the high end). Insets: simulated potential maps at 150, 77 and 10 K.
- (d) SS (violet, left axis labelled "mV/dec" with ticks 0.0-0.6) and Vth (blue, right) vs T (x axis ticks 40, 80, 150, 250 unevenly spaced). SS read: 0.63 (300 K), 0.485 (250), 0.41 (200), 0.41 (150), 0.365 (110), 0.38 (80), 0.28 (60), 0.19 (40), 0.135 (20 K), each ±0.01 in the plotted unit; text: "641 mV/dec at 300 K to 135.3 mV/dec at 20 K", so the plotted unit is V/dec. Vth read (±0.15 V): -3.4 (300 K), -4.3 (250), -2.1 (200), -0.6 (150), -0.3 (110), +0.2 (80), +0.55 (60), +0.4 (40), +0.2 V (20 K). The text (p. 10) says Vth increases "from 300 K till 70 K"; the plot shows a decrease from 300 K to 250 K, then a rise to a maximum at about 60 K, then a fall of about 0.35 V to 20 K.
- (e) Field-effect mobility vs T: about 50 cm2/Vs at 295 K, maximum 71.44 at 150 K (text p. 11), about 60 at 90-120 K, 35 at 60 K, 10 at 50 K, 3.19 at 40 K (text). Fit labels "~T^-0.53" over about 200-250 K and "~T^1.73" over about 90-120 K; no fit uncertainties.

**Equations and text values.**
- SS = dVG / dlog(ISD) (p. 7). Threshold voltage by extrapolation in the linear regime (ELR), refs 47, 48.
- Mobility: muFE = L / (W Cg VD) * (dID/dVG) (p. 7), with Cg "modelled and calculated using coplanar parallel strips", capacitance per unit length C' = eps0 eps_r K(k')/K(k) (p. 7); k, k' and the conversion from C' (per length) to the Cg used in the mobility formula are not defined.
- Room-temperature mobility "~50 cm2/Vs" (p. 7); "approaching 50" in the conclusion (p. 12).
- "a lateral gate voltage of only 1.5 V results in a channel current modulation of ~2 µA, whereas similar enhancement ... requires application of VBG in excess of 40 V" (p. 7); the measured VBG range is -30 to +30 V.
- STO permittivity: "approximately 300 at room temperature, which increases to about 25,000-30,000 below 4 K" (p. 3, refs 32-35); "Between 300 K and ~110 K, the dielectric constant of STO remains relatively unaffected" (p. 10); "Curie temperature Tc ~ 30" (p. 11).

**Supporting Information figures.**
- SI-1 (p. 19): room-temperature data for Device 2 (VSD = 1 V, VLG -4 to 10 V; turn-on near +2 V; current 1 µA at 10 V; I-V for VLG = 0-14 V) and Device 3 (VSD = 2 V, VLG -15 to 30 V; 36 µA at +30 V; non-linear I-V to +-5 V at VLG up to 30 V). No SS, Vth or mobility is given for them.
- SI-2 (p. 20): MoS2 with lateral gates on 300 nm SiO2 / doped Si. Side-gate sweeps of -5 to +10 V change ISD by less than about 3 % (flat lines at 0.07, 0.22, 0.37 µA for VBG = 0, 5, 10 V). Back-gate transfer SS "~4.255 V/dec". Flake thickness and gate-channel gap of this device are not stated.
- SI-3 (pp. 21-22): simulation description (FEniCSx, about 12 million hexahedral elements, nonlinear Poisson equation, Barrett formula for STO with C = 8.05e4 K, T1 = 84 K, T0 = 38.6 K, giving eps = 306 at 300 K, about 1754 at 77 K, about 23,000 at 4 K; donor density 1.2e13 cm^-2, donor level 0.46 eV, m* = 0.48 m0, 6 valleys; 100 µm thick STO substrate in the model; 507 coplanar-gate runs and 48 back-gate runs). Table of parameters with references S1-S9.
- SI-4 (p. 23): back-gate transfer curves of MoS2/STO from RT to 16 K, VBG -40 to +40 V; y axis labelled "I_SD (µA)" with ticks 1e-7 to 1e-11, x axis labelled "V_SD (V)". Turn-on near 0 V at RT; near +30 V at 120 K; near +12 V at 16 K (reading ±3 V), i.e. the back-gate threshold turns round near 110-120 K.
- SI-5 (p. 23): simulated potential maps at 300, 120, 77, 50, 30, 20 K (scale 0-3 "V(a.u)").

Barrett-formula values recomputed from the SI-3 parameters (eps = C / ((T1/2) coth(T1/2T) - T0)): 306 (300 K), 490 (200 K), 698 (150 K), 1050 (110 K), 2033 (70 K), 5323 (40 K), 17,200 (20 K), 23,500 (10 K), 23,700 (4 K). Ratios to 300 K: 3.4 at 110 K, 17 at 40 K, 56 at 20 K, 77 at 10 K.

## 4. Methods

**Stated (with pages).**
- Substrate: commercial (100) STO, 500 µm thick (p. 4). HMDS spin-coated on the cleaned STO before transfer (p. 4).
- MoS2: micromechanical exfoliation from MoS2 single crystals, PDMS deterministic dry transfer (p. 4). One flake of about 42 nm (about 60 layers) presented in detail (p. 5).
- Electrodes: e-beam lithography, Cr/Au; back gate of silver epoxy (p. 4). Lateral gates about 1.5 µm from the channel (p. 5; SI-3 says about 1 µm air gaps).
- Devices: three devices "with similar architecture" (SI-1); all data in the main text from one device and one region (p. 5).
- Measurements: high vacuum, closed-cycle cryostat, "room-temperature and 10 K" (p. 5); lowest temperature shown in Fig. 3 is 20 K (16 K in SI-4). Transfer curves at VSD = 10 mV; I-V at lateral gates of 2.5 V; VBG = 0 in all temperature-dependent data (p. 8).
- Analysis: SS from the steepest region of the semi-log transfer curve; Vth by ELR; muFE from the formula above with calculated Cg; power-law fits of mobility (pp. 7, 11).
- Simulation: SI-3 as summarised above; potential maps and capacitance are the only simulated outputs shown.

**Not stated.**
- Number of sweeps, sweep direction and rate, hysteresis, integration time, instrument models, current-noise floor, whether two-terminal or four-terminal (the geometry is two-terminal source-drain; no four-probe or transfer-length data).
- Contact resistance and Schottky barrier height at any temperature; the fit range and method used for SS and Vth; how "500 pA offset" traces were treated in the SS and Vth extraction.
- How C' (per length) was converted into the Cg that enters muFE, the values of k, and the Cg(T) used at each temperature for the mobility.
- Whether the dielectric constant used in the simulation depends on electric field (the Barrett formula in SI-3 is field independent); the fields in the gaps (3 V over 1.5 µm = 20 kV/cm).
- Thermal cycling history, leakage current of the lateral and back gates through the STO, temperature sensor position and thermalisation, light exposure, vacuum level.
- Flake thickness, geometry and gap of the SiO2 comparison device (SI-2), and its channel dimensions.
- Uncertainties on any extracted value (SS, Vth, mobility, exponents, capacitance, simulated potentials).
- STO surface preparation (termination, anneal), crystal supplier and quality (oxygen vacancies, domain state below 105 K).

## 5. Supplementary material

- Supplied: the Supporting Information (SI-1 to SI-5) is appended to the arXiv PDF (pp. 19-23) and was read.
- Referred to in the main text but not supplied: none. The main text refers to SI-1 to SI-5 only. SI-3 lists references S1-S9 only for the model inputs; no code, mesh, GDSII file or simulation output data is supplied.
- Search for further material: the arXiv abstract page lists no ancillary files and no published version.

## 6. Data and code availability

"The data that support the findings of this study are available within the article and its supporting information." No repository, code or simulation files are named (p. 12).

## 7. Headline claims

1. "Here, we demonstrate a coplanar lateral-gating architecture for MoS₂ field-effect transistors fabricated directly on single-crystal SrTiO₃." (Abstract 3; Figs. 1-2). Tier 2.
2. "The exceptionally high permittivity of SrTiO₃ enhances gate–channel coupling." (Abstract 4; Fig. 2, SI-2, SI-3). Tier 2.
3. "The coplanar geometry eliminates the need for a separate gate insulator, reducing interface disorder." (Abstract 5; p. 3). Tier 2.
4. "Owing to the quantum paraelectric nature, the SrTiO₃ dielectric constant increases upon cooling, enhancing the gate coupling, leading to a decrease in threshold voltage and subthreshold swing" (Abstract 6; Fig. 3b, 3d). Tier 3.
5. "an effect that contrasts with conventional FET architectures" (Abstract 6; p. 12). Tier 3.
6. "The dielectric-free MoS₂ surface, combined with enhanced electrostatic control, makes this architecture a promising platform for low-power two-dimensional electronics and cryogenic quantum devices." (Abstract 7; p. 12). Tier 2.
7. "device metrics that surpass most reported MoS₂ FETs on SiO₂ or STO, including a room-temperature subthreshold swing of 641 mV/dec and a field-effect mobility approaching 50 cm²/V·s" (p. 12). Tier 2.
8. "electrostatic control and switching performance that rival or exceed devices built with ultrahigh-κ or ferroelectric top gates" (p. 12). Tier 3.
9. "a direct, reproducible fingerprint of the STO dielectric anomaly, independently validated through temperature-dependent capacitance simulations" (p. 12). Tier 3.
10. "the same architecture demonstrated here for classical FET metrics is directly extensible to quantum device applications" (p. 12). Tier 3.
11. "preserving high carrier mobility across the entire temperature range studied" (Introduction, p. 3). Tier 2.
12. "Crucially, because the substrate itself is crystalline and no top-gate dielectric is required, the MoS₂ interface remains pristine and defect-free." (p. 3). Tier 2.

## 8. Open questions

- Q-1: Abstract and conclusion say the dielectric rise leads to "a decrease in threshold voltage"; Fig. 3d shows Vth rising from about -3.4 V (300 K) to +0.55 V (60 K) and falling only about 0.35 V from 60 K to 20 K. What is the claim, and what is the uncertainty on a 0.35 V change? (p. 1, p. 9)
- Q-2: Vth falls from 300 K to 250 K in Fig. 3d (-3.4 to -4.3 V) while the text says it increases on cooling from 300 K to 70 K. (p. 9, p. 10)
- Q-3: SS/(ln10 kT/q) is 10.8 at 300 K and 34 at 20 K from the paper's own values; is the fall of SS from 641 to 135 mV/dec more than the trivial temperature scaling of SS? (p. 11, Fig. 3d)
- Q-4: Calculated gate capacitance rises about 80-fold (0.1 to 8.4 pF) between 300 K and 10 K, yet the on-current at fixed VLG = +2 V falls by about 250-fold (about 5e-8 to 2e-10 A; 500-fold from the 150 K value of 1e-7 A). How is "enhanced gate coupling" seen in the transfer data other than through Vth? (Fig. 3b, 3c)
- Q-5: Transfer curves at 20-40 K are taken at VSD = 10 mV, inside the flat region of the non-linear I-V (Fig. 3a inset). Do SS and Vth then describe the Schottky contact rather than the channel? Were contact gates used independently? (p. 8-10)
- Q-6: Mobility falls from 71 cm2/Vs (150 K) to 3.19 cm2/Vs (40 K), against "preserving high carrier mobility across the entire temperature range studied". Which Cg(T) was used, and is the fall partly the 80-fold growth of Cg(T) in the denominator? (p. 3, p. 11, Fig. 3e)
- Q-7: How does the two-terminal field-effect mobility handle contact resistance and gate-dependent contact barriers, and how was the printed formula (with Cg in pF) converted to an areal capacitance? (p. 7)
- Q-8: "Superior to MoS2 FETs [44-46]" for SS = 641 mV/dec: what SS values do refs 44, 45 and 46 report (ref 46 is a photodetector paper)? Refs 49, 61 and 62 in the same list report much lower SS. (p. 7, p. 12)
- Q-9: Is the SiO2/Si comparison (SI-2) a test of permittivity, or of screening by the doped-Si plane 300 nm below the channel? The device geometry and gap are not stated. (p. 8, SI-2)
- Q-10: Devices 2 and 3 need lateral-gate voltages of 10-30 V at room temperature (SI-1), against 1.5 V for Device 1; no SS or temperature data are given for them. Is the main device representative? (p. 5, SI-1)
- Q-11: The "reproducible" Vth turnaround rests on one lateral-gate device plus a back-gate curve whose turnaround is near 110-120 K (SI-4), not 70 K. Is this the same device? (p. 10, SI-4)
- Q-12: Fig. 2a inset current (0.5-1.5 µA) is stated for VSD = 10 mV but matches the 0.5 V traces. Which bias was used? (p. 5, Fig. 2a)
- Q-13: The stated "~ -0.031 V" (BG) and "~0.056 V" (LG) channel potentials: what exactly is plotted (map units "a.u."), and why does the BG value have the opposite sign? The BG potential at 30 V is 0.1 % of the applied voltage and the LG 1.9 %. (p. 8, Fig. 2d)
- Q-14: "Excellent agreement" between calculated and simulated capacitance (Fig. 3c): the two differ by a factor of about 2-3 at 300 K (0.1 vs 0.3 pF) and 1.3 at 10 K; both use the same Barrett eps(T) as input, so is this a check of the measurement? (p. 10)
- Q-15: STO permittivity is field dependent (the authors' own ref 34 uses a field-dependent LGD model); 3 V over 1.5 µm is 20 kV/cm. Is the field-independent Barrett formula adequate at low T? (SI-3, p. 8)
- Q-16: Text says STO permittivity is "relatively unaffected" between 300 and 110 K, while the SI-3 formula gives a 3.4-fold rise; text gives "Tc ~ 30" (p. 11) and SI-3 gives T0 = 38.6 K; intro gives 25,000-30,000 below 4 K (p. 3) against about 23,000 in SI-3. (p. 3, p. 10-11, SI-3)
- Q-17: SI-3 models a 100 µm thick STO substrate and 1 µm air gaps; the experiment has 500 µm STO and 1.5 µm gaps. (SI-3, p. 5)
- Q-18: The Fig. 3b traces between 300 and 80 K are offset by 500 pA on a log axis; was this offset applied before the SS and Vth were extracted? (p. 9)
- Q-19: (withdrawn in Phase 7) the RT transfer curve reaches about 50 nA at VLG = 2 V in Fig. 3b and about 45 nA in Fig. 2c, which agree; an earlier reading of about 85 nA was taken from the 200 K trace.
- Q-20: The ELR Vth of -3.39 V (Fig. 2c) versus about -4.2 V from a line through the linear trace; fit range not stated. (p. 6-7)
- Q-21: A 42 nm (about 60 layer) flake is used while the abstract and introduction argue from atomically thin channels; is the STO-interface argument ("pristine 2D interface") meaningful for a flake in which most of the conducting volume is away from the interface? HMDS lies between STO and MoS2. (p. 1, p. 3-5)
- Q-22: Ref 3 (cited for "monolayer MOSFETs ... on MoS2") is a WSi2N4 calculation; ref 9 (Shubnikov-de Haas in MoS2) is Bi2Se3; refs 15-17 (conductance quantization, "MoS2") are bilayer graphene and WSe2; ref 53 is an incomplete duplicate of ref 36; ref 10 is a web page. (pp. 2, 13-17)
- Q-23: Supporting-information axis labels: SS in "mV/dec" for values 0.1-0.6 (Fig. 3d); "V_SD" for the back-gate voltage and "µA" for 1e-7 to 1e-11 (SI-4). (p. 9, p. 23)
- Q-24: Lowest temperature stated as 10 K (p. 5), data shown to 20 K (Fig. 3), 16 K (SI-4). (p. 5, p. 9)
