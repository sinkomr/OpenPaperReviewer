# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Gate-tunable weak localization and magnetoconductance in La-doped SrSnO3 thin-film devices
- **Authors (as printed):** Long Cheng, Junghyun Koo, Dongho Won, Donghwan Kim, Chengyu Zhu, Bharat Jalan, Kiyoung Lee, Weideng Sun, Gang Qiu
- **Affiliations (as printed):** Department of Electrical and Computer Engineering, University of Minnesota, Twin Cities; Department of Physics and Astronomy, Carleton College; Department of Materials Science & Engineering, Hongik University; Department of Chemical Engineering and Materials Science, University of Minnesota, Twin Cities
- **Venue:** arXiv preprint (manuscript formatted for submission; 18 pages, main text, five figures, references)
- **Identifier:** arXiv:2611.37817, version v1 (submitted 27 Nov 2026)
- **Version reviewed:** v1, PDF supplied to this run
- **Publicly available:** yes (arXiv)
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.37817v1) was opened on the review date. Only v1 exists; no withdrawal, comment, correction or journal reference is shown. No ancillary files are listed.

## 2. Abstract (verbatim)

"Understanding electrical control of disorder-dominated transport in ultrawide bandgap oxide semiconductors is important for developing gate-modulated electronic devices. Here, we investigate temperature-, angle-, and gate-dependent magnetotransport in top-gated La-doped SrSnO3 thin films. Al2O3 dielectric capping layer enhances carrier density and mobility, consistent with dielectric-induced modulation doping and improved screening of charged impurities. At low temperatures, the capped channel exhibits large positive magnetoconductance characteristic of weak localization (WL), arising from the magnetic-field suppression of constructive interference between time-reversed electron trajectories. The extracted phase-coherence length increases from 23.3 nm at 20 K to 112.1 nm at 1.7 K. Angle-dependent measurements reveal that the low-field magnetoconductance is dominated primarily by the perpendicular component of the magnetic field, supporting predominantly in-plane phase-coherent transport. The WL feature can further be tuned by a top gate. By systematically analyzing the gate dependence of the phase-coherence length, the electron-electron interaction is the dominant phase-relaxation mechanism at 1.7 K. The gate-dependent spin-relaxation time further confirms the existence of the D'yakonov-Perel (DP) spin-relaxation mechanism and enhanced spin-orbit coupling under positive gate bias. These findings demonstrate electrostatic control of WL in SrSnO3 and provide insights into phase-coherent transport and spin-relaxation process in disorder-dominated ultrawide bandgap oxide semiconductors, offering guidance for optimizing material growth and device operation."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 2 | Summary of capping, WL, angle and gate results |
| I. Introduction | pp. 3-4 | UWB semiconductors, stannates, SSO device record, WL background, previous WL reports in SSO (refs 12-14), outline |
| II. Experimental methods | p. 4 | hMBE growth (15.4 nm La:SSO on GdScO3), Hall-bar fabrication, 20 nm ALD Al2O3, Cr/Au top gate, PPMS measurement with lock-in, symmetrization (Supplementary Note 1) |
| III. Results and discussion | pp. 4-8 | Hall comparison before/after ALD (Fig. 2); WL vs temperature and ILP fits (Fig. 3, Eqs. 3-6); angle dependence (Fig. 4, Eq. 7); gate dependence, AAK and DP analysis (Fig. 5, Eqs. 8-9) |
| IV. Conclusions | pp. 8-9 | Restatement of findings |
| Figures 1-5 with captions | pp. 10-14 | See section 4 |
| Supplementary material statement | p. 15 | Lists Notes on symmetrization, ILP/HLN models, diffusion constant, Lso(T), tau_so vs momentum-scattering rate |
| Acknowledgements, declarations, data availability | pp. 15-16 | Data "available from the corresponding author upon reasonable request" |
| References [1]-[26] | pp. 17-18 | |

## 4. Figures, tables and numbered equations

| Item | What it shows | Argument that relies on it |
|---|---|---|
| Fig. 1(a,b) | XRD 2theta-omega scan around (002)pc and rocking curve of La:SSO film | Film quality (no claim depends heavily on it) |
| Fig. 1(c,d) | Optical image of top-gated Hall bar; cross-section schematic Au/Cr/Al2O3/La:SSO/GdScO3 | Device geometry |
| Fig. 2(a) | rho_xx(T) for ALD-capped and non-ALD channels, 1.7-300 K | Capping lowers resistivity |
| Fig. 2(b) | Hall sheet density n2D(T) for both | Capping raises density; low-T density drop ("freeze-out") |
| Fig. 2(c) | Hall mobility (log-log) with power-law fits, alpha = 0.063 (capped) and 0.504 (non-ALD) | Scattering-mechanism assignment |
| Fig. 3(a) | Magnetoconductance Delta sigma_xx(B), -9 to 9 T, 1.7-300 K | WL observation |
| Fig. 3(b) | Data and linear ILP fits at 1.7, 5, 10, 20 K, fit range 0.11-4 T | Extraction of L_phi |
| Fig. 3(c) | L_phi(T) with power-law fit, p = 1.32 +/- 0.03 | Dephasing mechanism and dimensionality |
| Fig. 4(a) | Delta sigma_xx vs abs(B) at 1.7 K for tilt angles 15-75 deg | Angle dependence |
| Fig. 4(b) | Same vs abs(B cos(theta - theta0)) (axis label); caption says abs(B cos theta) | Perpendicular-field scaling / quasi-2D |
| Fig. 5(a) | Gate-dependent magnetoconductance and ILP fits, Vg = 0-4 V, 1.7 K, fit range 0.12-4 T | Gate tuning of WL |
| Fig. 5(b) | L_phi and L_so vs Vg | Gate dependence of lengths |
| Fig. 5(c) | tau_phi and tau_so vs Vg, average tau_phi 12.6 ps | e-e dephasing argument; SOC argument |
| Fig. 5(d) | L_phi vs sigma_xx at 1.7 K with "linear fitting result according to the AAK theory" | e-e dephasing (AAK) |
| Eq. (1) | n2D = 1/(e R_H), mu_H = 1/(e n2D rho_xx(0)) | Hall analysis |
| Eq. (2) | mu_H proportional to T^alpha | Scattering assignment |
| Eq. (3)-(4) | Linear-SOC ILP magnetoconductance referenced to Ba = 0.1 T, empirical prefactor A_ILP; closed form with three modes u_j, v_j (defined only in Supplementary Note 2) | All length extraction |
| Eq. (5) | tau_x = hbar/(4 e D B_x), L_x = sqrt(D tau_x) = sqrt(hbar/(4 e B_x)), x = phi, so | Conversion of fit fields to lengths and times |
| Eq. (6) | L_phi proportional to T^(-p/2) | Dephasing exponent |
| Eq. (7) | B_perp = B cos theta, B_par = B sin theta | Angle analysis |
| Eq. (8) | AAK: L_phi = (h^2 sigma_xx / (pi e^2)) (m* kB T ln(sigma_xx h / e^2))^(-1/2) | e-e dephasing vs conductance |
| Eq. (9) | DP with linear Rashba: 1/tau_so proportional to (alpha_R kF / hbar)^2 tau_tr | DP mechanism and SOC strength |
| Figs. S3, S4, S5; Supplementary Notes 1-5 | Referred to but not supplied | Conductivity vs Vg, L_so(T), tau_so vs 1/tau_tr, D, HLN fits, ILP definitions |

## 5. Methods summary

- **Sample:** one La-doped SrSnO3 film, 15.4 nm thick, on GdScO3, by radical-based hybrid MBE; Sr and La effusion cells at 410 and 1100 C; Sr BEP 1.86e-8 mbar; HMDT Sn source (Baratron 180 mTorr, BEP 1.18e-5 mbar); 250 W RF oxygen plasma at 5e-6 Torr. Not stated: substrate temperature, growth rate, La concentration, how the 15.4 nm thickness was determined, any undoped buffer layer.
- **Structural characterization:** HRXRD 2theta-omega and rocking curve (Fig. 1a,b). No lattice parameters or FWHM values quoted.
- **Devices:** six-terminal Hall bars, channel 125 um x 25 um; Cr/Au contacts by photolithography and e-beam evaporation; 20 nm ALD Al2O3 at 200 C; Cr/Au top gate. Not stated: ALD precursors, number of devices fabricated and measured, contact I-V characteristics, gate leakage, gate capacitance, carrier density vs Vg.
- **Measurements:** Quantum Design DynaCool, 9 T magnet, rotator probe; AC 100 nA from Keithley 6221 at 5.777 Hz; SR860 lock-ins; Keithley 2450 for DC gate bias. Data symmetrized (procedure in Supplementary Note 1, not supplied). Not stated: lock-in time constant, which output (X or R) is plotted, field sweep rate, temperature stability, how theta0 in Fig. 4(b) was set.
- **Samples measured:** the "non-ALD" and "ALD-capped" data are the same sample before and after ALD; the temperature and angle WL data are on the ALD-capped channel; the gate data are on "a separate device". One device per data set is implied.
- **Analysis:** single-carrier Hall analysis (Eq. 1); power-law mobility fits (Eq. 2); ILP fits (linear SOC) with free A_ILP, B_phi, B_so, data and model referenced to Ba = 0.1 T, fit window 0.11-4 T (temperature series) and 0.12-4 T (gate series); HLN fits in Supplementary Note 2; D from Supplementary Note 3; uncertainties are "standard errors of the ILP fits" or "of the Hall slope fits". No goodness-of-fit values, fitted A_ILP values, parameter correlations, residuals, or HLN parameter values are given in the main text.

## 6. Supplementary material

Supplied: none. The arXiv page lists no ancillary files, and the PDF contains no supplement.

Referred to but missing: Supplementary Note 1 (symmetrization, conductivity), Note 2 (ILP and HLN models, definitions of u_j and v_j, HLN fits), Note 3 (diffusion constant), Note 5 (tau_tr), Fig. S3 (channel conductivity vs gate), Fig. S4 (L_so vs T), Fig. S5 (tau_so vs 1/tau_tr).

Headline claims that depend on missing items: the DP claim (Fig. S5, Notes 3 and 5); the ILP-over-HLN comparison (Note 2); absolute values of tau_phi and tau_so (Note 3). The run is automated, so the user could not be asked to supply them; these claims are judged from what is available, and claims whose evidence lies only in the missing items receive Cannot Evaluate.

## 7. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code is mentioned; the ILP numerical implementation is said to be in Supplementary Note 2.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Al2O3 capping enhances carrier density and mobility | Abstract; Sec. III, Fig. 2 | 1 |
| H2 | ... consistent with dielectric-induced modulation doping and improved screening | Abstract; Sec. III p. 5 | 2 |
| H3 | Large positive magnetoconductance characteristic of WL at low T | Abstract; Fig. 3(a) | 1 |
| H4 | L_phi increases from 23.3 nm at 20 K to 112.1 nm at 1.7 K | Abstract; Fig. 3(c) | 2 |
| H5 | Low-field MC dominated by perpendicular field; predominantly in-plane phase-coherent (quasi-2D) transport | Abstract; Fig. 4; Conclusions | 2 |
| H6 | WL tunable by a top gate | Abstract; Fig. 5(a) | 2 |
| H7 | From the gate dependence of L_phi, e-e interaction is the dominant phase-relaxation mechanism at 1.7 K | Abstract; Fig. 5(c,d), Eq. 8 | 2 |
| H8 | Gate-dependent tau_so confirms DP spin relaxation | Abstract; Fig. S5 | 2 |
| H9 | Enhanced spin-orbit coupling under positive gate bias | Abstract; Fig. 5(c); Conclusions | 2 |
| H10 | Electrostatic control of WL in SSO demonstrated; quantitative gate modulation established | Abstract; Conclusions | 2 |

## 9. Open questions

- Q-1. The ILP fits give L_so below L_phi at every temperature and gate voltage (e.g. 39.6 vs 112.1 nm at 1.7 K, so B_so is about 8 times B_phi). The paper's own sources describe this as the weak-antilocalization regime. Is there a negative magnetoconductance below about 0.1 T, the window that is excluded from both the fit and the reference field Ba = 0.1 T?
- Q-2. At 1.7 K, B_phi = hbar/(4 e L_phi^2) is about 0.013 T, an order of magnitude below the lowest fitted field (0.11 T). How well constrained is L_phi when the data are referenced to 0.1 T and A_ILP is free? What are the fitted A_ILP values?
- Q-3. Eq. (8) predicts L_phi roughly proportional to sigma_xx divided by sqrt(ln(sigma_xx h / e^2)). Over 0.049-0.097 mS this is nearly flat. Does the "linear fitting according to the AAK theory" in Fig. 5(d) use the Eq. (8) form, and what are its free parameters (it has a large intercept)?
- Q-4. Under Eq. (5), tau_so / tau_phi must equal (L_so / L_phi)^2. With the values in Figs. 5(b,c) this ratio is 0.64 at 0 V and 0.43 at 4 V, but the plotted times give 0.45 and 0.33. Which values are correct?
- Q-5. For DP with linear Rashba coupling (Eq. 9), L_so is independent of tau_tr and kF and inversely proportional to alpha_R. Does the increase of L_so with Vg not imply a weaker Rashba coupling at positive bias?
- Q-6. Is the low-temperature drop in Hall density (2.76 to 2.16 x 10^13 cm^-2) carrier freeze-out, or the electron-electron-interaction correction to R_H that ref. 13 reports in the same material?
- Q-7. What is theta0 in the Fig. 4(b) axis label abs(B cos(theta - theta0)), how was it obtained, and was it one value for all curves? The caption says abs(B cos theta).
- Q-8. Sheet conductance is about 1.3-2.5 e^2/h in the gated device and about 3.7 e^2/h in the Hall bar at 1.7 K (kF l of order 1-3). Is perturbative WL/ILP/AAK theory valid in this regime?
- Q-9. How many devices were measured? The gated device has L_phi = 48 nm at Vg = 0, against 112 nm in the Hall bar. How do the two devices differ?
- Q-10. Are gate leakage, carrier density vs Vg (Hall), and contact behaviour under gating shown anywhere?
- Q-11. The p-value fit: the four L_phi points give local exponents of 1.36, 1.25 and 1.17. A fit weighted by the quoted error bars gives about 1.21. How was p = 1.32 +/- 0.03 obtained?
- Q-12. Placeholders and mismatches: the page header "New Figure 5.3"; the Fig. 5 caption says "at 1.7 K under zero magnetic field" for field-dependent data; the caption says "red line" in Fig. 5(d), but the line is blue; the Fig. 4(b) caption and axis label differ.
- Q-13. The prefactor of Eq. (8) differs by a factor of 4 from Eq. (3) of the cited source (ref. 26). It matches Eq. (2) of ref. 24. Which was used?
- Q-14. No text addressed to a reviewer or to an AI system was found in the paper.

## 10. Summary

The paper grows a 15 nm La-doped SrSnO3 film, patterns Hall bars, and compares transport before and after an Al2O3 capping layer, finding higher carrier density and mobility after capping. At low temperature the capped channel shows positive magnetoconductance, which the authors fit with a weak-localization model including spin-orbit coupling (ILP) to obtain phase-coherence lengths of 23-112 nm between 20 and 1.7 K. Tilting the field shows the low-field signal depends mainly on the perpendicular component. In a separate top-gated device, positive gate voltage enlarges the weak-localization signal and the coherence length; the authors conclude that electron-electron interaction limits coherence, that spin relaxation is of the D'yakonov-Perel type, and that the gate strengthens spin-orbit coupling.
