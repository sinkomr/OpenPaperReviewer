# Phase 5: Methods deep-dive

## Topic 1: Substrate contribution and controls

**What the paper does.** Grows films at 750 C in 3e-5 torr on STO, measures film plus substrate, and fits a three-channel model that includes an "oxygen-deficient STO substrate" (Sec. III.B, Fig. 6). No bare STO substrate taken through the same growth cycle, no STA film on an insulating substrate and no STO substrate with film removed are shown.

**What standard practice requires.** A bare substrate taken through the same heating, atmosphere and cooling (thin-film card item 7, P-36). The paper's closest prior work (C-001, full text) used STA on insulating GdScO3 as exactly this control and found that the high RRR vanishes there.

**Assessment.** Gap. Every low-temperature quantity here (RRR, nominal resistivity, MR, Hall nonlinearity, WAL) is a property of film plus substrate; without a control the film's own contribution cannot be separated.

**Claims affected.** B-03, B-04, B-05, D-01, D-09, E-05 to E-08, F-02.

**What would close it.** Same-cycle bare STO substrate, STA on an insulating substrate (for example GdScO3 or LSAT), and STA with a thin insulating spacer.

## Topic 2: Electrical contacts, geometry and the transport measurement

**What the paper does.** PPMS, 2-300 K, 9 T; Al wire bonded "directly to the film surface"; bar and van der Pauw samples "co-deposited"; MR symmetrised, Hall antisymmetrised; field perpendicular only (Sec. II, III.B). Excitation current, contact layout and I-V are not given.

**What standard practice requires.** Contact layout and linear I-V (transport card items 1, 6; P-24, P-29); thickness-normalised sheet resistance with the formula used (item 2; P-25); homogeneity of current for MR in high-mobility samples (item 5; P-28).

**Assessment.** Gap in reporting; the data themselves behave sensibly. The recomputed Hall density and mobility at 300 K agree with the resistivity (E-01), which supports the geometry and thickness used. Contacts that reach the substrate cannot be excluded.

**Claims affected.** A-07, C-01, E-01.

**What would close it.** I-V curves, a contact diagram, current-dependence checks, and a second voltage pair.

## Topic 3: Multi-carrier Hall analysis

**What the paper does.** Antisymmetrised Rxy only; single-band analysis at 100-300 K; three-carrier fit of Rxy at 2-20 K with six parameters, three fixed (n_STA and mu_STA at their 300 K values, mu_STO = 1000 cm^2/Vs), the sign of the interfacial channel imposed (Eq. 3-4).

**What standard practice requires.** Analysis of longitudinal and Hall data together with free and constrained parameters stated and uncertainties given (transport card item 4; model-fitting items 2, 6, 7: P-27, P-48, P-52, P-53). The fit's source [28] cautions that the analysis is only "semi-qualitative".

**Assessment.** Gap. The fixed STA values at 2 K contradict the film's own RRR (implied mu about 9e4 cm^2/Vs); the fitted channels give about 0.1 S against 32 S measured (E-05); the paper's own Hall angle at 9 T gives an effective mobility about 2e4 cm^2/Vs (E-06). The qualitative message, that several channels with different mobilities coexist, stands.

**Claims affected.** E-04 to E-08, E-10, E-11, F-02.

**What would close it.** A joint rho_xx(B)/rho_xy(B) fit with free parameters and uncertainties at several temperatures; a mobility-spectrum analysis; gated devices.

## Topic 4: Weak-antilocalization analysis and the Rashba parameter

**What the paper does.** Fits Delta sigma(B) = sigma(B) - sigma(0), with sigma = rho_xx/(rho_xx^2 + rho_yx^2), by HLN plus D B^2, free alpha (about 1e6), B_phi and B_SO (Eq. 2); l_phi and l_SO from the fields; alpha_R = hbar^2/(2 m l_SO) with unstated m.

**What standard practice requires.** The WAL formula's regime must be shown to apply; the prefactor should not be read as a channel count; classical background handled; free and fixed parameters listed with uncertainties (quantum-transport card item 4, P-30). The route followed in [59] (full text, C-002) tests D'yakonov-Perel scaling (tau_so against tau_p) and compares the fitted length with k_F and mobility.

**Assessment.** Gap, and the central one. The fitted correction is about 45% of the conductance (D-01) and alpha is a million times a single 2D layer's value (D-02); the interface carries about 0.05% of the conductance (D-09). The V-shaped cusp is not shown to be WAL rather than classical linear MR. The effective mass behind alpha_R is not given (D-08).

**Claims affected.** D-01 to D-12, F-02.

**What would close it.** Fit sheet conductance at weak field only, with the classical MR measured independently; tilted and in-plane field data; tau_so against tau_p; gate dependence.

## Topic 5: Growth and structural characterisation

**What the paper does.** PLD from a Sr2Ta2O7 target (phase purity by powder XRD, Fig. S1), TiO2-terminated substrates (Fig. S2), XRR thickness, theta-2theta, rocking curves, phi-scan, RSM, AFM (Figs. 1, S3-S5). Growth parameters are given in full.

**What standard practice requires.** Growth conditions sufficient to repeat; strain measured in-plane and out-of-plane; epitaxy shown beyond a symmetric scan (thin-film card items 1, 5; XRD card item 8: P-31, P-34, P-46).

**Assessment.** Sound for phase, orientation and surface quality: single-phase c-axis cube-on-cube films, rocking width 0.08 degrees, roughness under 1 nm (A-01, A-08). Gaps: one RSM, no interface imaging, the 80 nm critical thickness taken from [30] (unverified), strain from a calculated bulk lattice parameter, and a text/figure conflict on c versus Td (A-06).

**Claims affected.** A-01, A-02, A-06, A-08.

**What would close it.** RSMs for several thicknesses; cross-sectional STEM of the interface; a measured bulk lattice parameter.

## Topic 6: XPS and composition

**What the paper does.** Monochromatic Al K-alpha, C 1s referenced to 284.8 eV, Ta 4f doublets with fixed 4:3 area ratio and equal widths, Ta4+ about 10.7% at best (Fig. 2); survey, Sr 3d and O 1s in Fig. S6.

**What standard practice requires.** Charging, referencing, constrained fits shown with residuals, basis of assignment, information depth related to the claim (photoelectron card items 1-6: P-37 to P-42).

**Assessment.** Largely sound for a relative trend with growth pressure (Fig. 2d) and consistent with the Hall density (10.7% of 1.55e22 = 1.7e21 vs 2e21). No uncertainty, no reference compounds and the surface sensitivity are gaps; oxygen content itself is not measured.

**Claims affected.** A-03, A-04, A-05, E-02.

**What would close it.** Fit residuals and uncertainties, depth profiling or HAXPES, a second composition method.

## Topic 7: Uncertainties, statistics and replication

**What the paper does.** No uncertainties on Ta4+ fraction, mobility, carrier density, alpha_R, l_phi or l_SO; one film per thickness; no stated sample count; no fit uncertainty.

**What standard practice requires.** Uncertainties and their propagation (P-3, P-4), sample size and replication (P-12), fitted uncertainties (P-53).

**Assessment.** Gap, pervasive. The giant-MR observation survives it (a direct measurement); the derived quantities do not carry their uncertainty.

**Claims affected.** D-08, E-06, C-02, A-03.

**What would close it.** Replicate films and fit uncertainties.

## Topic 8: Internal consistency

**What the paper does.** Reports values in text, captions, figures and the supplement.

**What standard practice requires.** The same quantity with the same value everywhere (P-20 to P-22).

**Assessment.** Several departures: text versus Fig. S4b on c(Td) (A-06); "five" versus "four" orders (B-01); main-text A, B, rho0 versus Table S1 (B-06); n_2DEG versus Fig. 6d (E-09); tenfold MR versus the figure (C-02); 41.2 versus 44.6 nm films and 8.3 versus 8.6 nm; duplicate reference entries [28]/[37]. None changes a conclusion alone; together they lower confidence in the reporting.

**Claims affected.** A-06, B-01, B-06, E-09, C-02.

**What would close it.** A corrected version.

## Topic 9: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code; supplement included in the PDF.

**What standard practice requires.** A repository with an identifier, or a stated reason (P-1, P-2).

**Assessment.** Gap. The raw rho_xx(B), rho_xy(B) and fit inputs are needed to check the Hall and WAL analyses.

**Claims affected.** D-01 to D-08, E-05 to E-07.

**What would close it.** Deposit raw field sweeps and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | on request only; Topic 9 |
| P-2 | Analysis detail for repeat | departs | D-08, E-05; Topic 3, 4 |
| P-3 | Uncertainties stated | departs | none given for Ta4+, alpha_R, mu; A-03, D-08 |
| P-4 | Uncertainty propagation | departs | D-08, E-06 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 7 |
| P-6 | Control where effect absent | departs | no bare or insulating substrate; B-03, E-07; Topic 1 |
| P-7 | Protection against expectation | not applicable | no blinding relevant; fit choices noted in E-05 |
| P-8 | Alternatives tested | departs | D-01, D-09, E-07; Topics 3, 4 |
| P-9 | Processing steps described | complies | symmetrisation, sigma conversion described; D-01 |
| P-10 | Raw data shown | departs | raw rho_xy, rho_xx not shown; Topic 3 |
| P-11 | Robustness to fit choices | departs | D-03, E-05; Topic 3 |
| P-12 | Sample count and replication | departs | one film per condition; C-02 |
| P-13 | Effect sizes with uncertainty | departs | D-08, E-06 |
| P-14 | Analysis choices disclosed | departs | fixed parameters disclosed (E-05); fit range not |
| P-15 | Scatter versus measurement | not enough detail to tell | Fig. 5, 6 |
| P-16 | Tier-3 evidence strength | departs | D-08 to D-11, E-06, E-07, F-02 |
| P-17 | Independent evidence lines | departs | D-09, D-10, E-07 |
| P-18 | Conclusions matched to results | departs | F-02, D-11, E-11 |
| P-19 | Values beyond limits | departs | alpha 1e6 (D-02); Delta sigma/sigma0 45% (D-01) |
| P-20 | Same value everywhere | departs | A-06, B-01, B-06; Topic 8 |
| P-21 | Derived numbers recomputed | departs | B-06, E-02, D-08 (m*); Phase 7 numbers table |
| P-22 | Figures match text | departs | A-06, B-01, E-09, C-02, D-11 |
| P-23 | Separate data for separate measurements | complies | Fig. 5a/S8 differ by film; nothing duplicated seen |
| P-24 | Contacts and I-V | departs | A-07 |
| P-25 | Geometry and thickness factors | not enough detail to tell | B-04; bar vs van der Pauw not matched to data |
| P-26 | Hall offsets, raw transverse | departs | antisymmetrised only; E-01 |
| P-27 | Hall model and tests | departs | E-04, E-05 |
| P-28 | Current homogeneity | not enough detail to tell | C-01 |
| P-29 | Excitation and heating | not enough detail to tell | no current stated; Sec. II |
| P-30 | WAL regime and prefactor | departs | D-01, D-02, D-09 |
| P-31 | Growth conditions | complies | Sec. II (substrate temperature measurement not stated) |
| P-32 | Thickness on reported films | complies | XRR shown for one film, calibrated to pulses; A-01 |
| P-33 | Composition measured | departs | XPS only at the surface; oxygen content not measured; A-03, A-05 |
| P-34 | Strain state | departs | one RSM; A-02 |
| P-35 | Interface abruptness | departs | no interface imaging; D-09, E-07 |
| P-36 | Substrate contribution | departs | no bare substrate; B-03, E-07, E-08 |
| P-37 | XPS charging | not enough detail to tell | metallic films; not stated |
| P-38 | XPS energy calibration | complies | C 1s at 284.8 eV (adventitious); A-03 |
| P-39 | XPS peak fits | departs | no residuals; widths equal across components; A-03 |
| P-40 | Ta4+ assignment basis | not enough detail to tell | no reference compounds; A-03 |
| P-41 | XPS quantification | not enough detail to tell | A-03 |
| P-42 | XPS information depth | departs | surface-sensitive versus 8-57 nm films; A-03 |
| P-43 | Sample history and damage | not enough detail to tell | air exposure and sputtering not stated |
| P-44 | XRD phases and purity | complies | Fig. 1a, S3; A-01 |
| P-45 | XRD angular calibration | not enough detail to tell | A-06 |
| P-46 | Epitaxy beyond symmetric scan | complies | phi scan, RSM; A-01 (one film) |
| P-47 | Model form justified | departs | D-02, E-05 |
| P-48 | Parameter correlations | departs | D-03, E-05 |
| P-49 | Weighting and error model | departs | not stated; D-03 |
| P-50 | Residuals shown | departs | D-03 |
| P-51 | Model comparison | departs | HLN vs ILP and 2- vs 3-carrier not tested; D-03, E-05 |
| P-52 | Fixed parameters and sensitivity | departs | E-05 |
| P-53 | Fitted uncertainties | departs | D-03, E-06 |
## Effect on verdicts

No verdict changed. (The scrutiny files in `03_scrutiny/` were written with these checks in hand; no verdict was revised after Phase 5.)
