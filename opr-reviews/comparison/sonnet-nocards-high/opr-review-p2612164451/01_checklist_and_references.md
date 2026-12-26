# Phase 1: Checklist and reference triage

Done in a single agent (no sub-agents were available for this run; the method allows this). Cards used: the seven core cards (`references/checklists/core/availability.md`, `uncertainty.md`, `controls.md`, `processing.md`, `evidence.md`, `consistency.md`, `statistics.md`). Technique and claim cards: no technique cards installed (ablation). Techniques used in the paper, all without a card: pulsed laser deposition; X-ray diffraction, reflectivity and reciprocal space mapping; AFM; XPS valence analysis; low-temperature DC magnetotransport (resistivity, MR, Hall); HLN weak antilocalization analysis; multi-carrier Hall modelling. No user concerns (standard review).

## Part A: Checklist

Items dropped because they plainly do not apply: C-STATISTICS item 1's "how the number was decided" part (no sample-size decision exists in a materials-growth paper; the number of independent samples is still asked); C-CONTROLS item 2 (blinding and randomisation are not applicable to a materials measurement; kept only as "is any measurement order or selection of shown films disclosed", under P-12). No other card item was dropped.

### From core cards

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis described in enough detail to repeat (fit code, fixed parameters, masses, conducting thicknesses)? | C-AVAILABILITY 2 | HLN and three-carrier fits |
| P-3 | Does each headline quantity (MR, mu_2DEG, n, alpha_R, B_so, B_phi, l_phi, l_so, A, B) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Secs. III.B; Figs. 5, 6 |
| P-4 | Are uncertainties carried into derived quantities (alpha_R from l_so and m; mobility from a constrained fit)? | C-UNCERTAINTY 2 | alpha_R; mu_2DEG |
| P-5 | Is calibration described (thermometry, field, thickness calibration, XPS binding-energy scale, contact geometry factors)? | C-UNCERTAINTY 3 | Methods; Hall and rho |
| P-6 | Is there a control in which the claimed effect should be absent (STA on an insulating substrate; bare STO treated under the same Td and pO2; high-pO2 insulating film)? | C-CONTROLS 1 | 2DEG, WAL, MR |
| P-7 | Were measurement order or analysis choices fixed in advance, or disclosed (which films are shown)? | C-CONTROLS 2 (reduced) | Fig. 4, S8 omit 8.3 and 44.6 nm |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (bulk SOC vs interface; classical MR vs WAL; two electron channels vs electron+hole; STO substrate vs 2DEG)? | C-CONTROLS 3 | Headlines 1-4, 7 |
| P-9 | Is each processing step between raw data and plotted result described (symmetrisation, background in XPS, fit window, fit constraints)? | C-PROCESSING 1 | Figs. 2, 4-6 |
| P-10 | Are raw and processed data shown together for the key results (raw Rxy and rho_xx(B), raw MC before the DB^2 term)? | C-PROCESSING 2 | Figs. 5, 6 |
| P-11 | Do the features survive reasonable changes in processing (HLN fit range, with and without DB^2, fixed vs free parameters)? | C-PROCESSING 3 | alpha_R, mu_2DEG |
| P-12 | Is strength of evidence matched to tier-3 claims (giant Rashba, 2DEG, mobility) with tests aimed at ordinary explanations? | C-EVIDENCE 1 | Headlines 1, 2, 4, 6 |
| P-13 | Does more than one independent measurement support each headline (e.g. SdH, ARPES, gating, angular dependence)? | C-EVIDENCE 2 | Headlines 1-4 |
| P-14 | Does each conclusion in the abstract and Sec. IV match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Does any plotted value lie beyond established limits (alpha ~ 1e6 channels; HLN amplitude; mobility vs known LAO/STO; n vs 1.55e22)? | C-EVIDENCE 4 | Eq. 2 text; Figs. 5, 6 |
| P-16 | Is the same quantity given the same value everywhere (rho0, A, B; thickness list; pO2 range; c vs Td)? | C-CONSISTENCY 1 | Main text vs Table S1, Figs. 3, S4 |
| P-17 | Can derived numbers be recomputed (alpha_R, sheet conductance, strain, orders of magnitude, "tenfold")? | C-CONSISTENCY 2 | Secs. III.A, III.B |
| P-18 | Do figures show what the text says (low-T upturn, Hall curvature, Bso > Bphi, T-independent n_2DEG)? | C-CONSISTENCY 3 | Figs. 3, 5, 6 |
| P-19 | Where panels are separate measurements, are they different data (Fig. 3a,b same blue curve; Fig. 3(c) vs S7 thickness list)? | C-CONSISTENCY 4 | Figs. 3, S7 |
| P-20 | Is the number of independent samples per condition stated and is the unit of replication named? | C-STATISTICS 1 | all transport results |
| P-21 | Are conclusions based on effect sizes with uncertainties, not on visual fit quality alone? | C-STATISTICS 2 | HLN fits |
| P-22 | Are choices affecting results disclosed (which temperatures and fields are fitted; fixed parameters; which thicknesses are shown)? | C-STATISTICS 3 | Figs. 5, 6 |
| P-23 | Is the scatter consistent with the measurement (very few points per rho(T) curve; smooth fits through constrained parameters)? | C-STATISTICS 4 | Figs. 3, 5, 6 |

### Ad hoc items for techniques without a card

Each names a benchmark source that was opened in this run and is verified in Phase 7. Citation ids refer to `citations.json`.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | WAL magnitude: is the fitted quantum correction of the order of the conductance quantum per 2D channel (HLN prefactor alpha of order 1), expressed in units of e^2/(pi h)? | ad hoc; benchmark C-001 (fits shown in units of e^2/pi h on films in the 2D regime), C-008 | Eq. 2; Fig. 5a |
| P-25 | Is the 2D condition (l_phi larger than film thickness) shown for the films analysed, and is bulk conduction excluded or separated? | ad hoc; benchmark C-001 (2D regime shown; insulating LSAT substrate to exclude interface conduction) | Fig. 5e |
| P-26 | Is the spin relaxation mechanism (D'yakonov-Perel from Rashba, vs Elliott-Yafet from ionic SOC) identified, for instance from the dependence of the spin relaxation time on the momentum scattering time, before alpha_R is deduced? | ad hoc; benchmark C-008, C-007 | alpha_R |
| P-27 | Are the effective mass and the relation from the HLN field B_so to alpha_R stated, and consistent with the D'yakonov-Perel relation tau_so = hbar^4/(4 alpha_R^2 m^2 2D)? | ad hoc; benchmark C-008 | alpha_R relation |
| P-28 | Multi-carrier Hall: does the sum of channel sheet conductances reproduce the measured zero-field sheet conductance, and are the fits constrained by rho_xx(B) as well as R_xy(B)? | ad hoc; benchmark C-002 (parallel-conductance sum G_total, parallel channels in STA/STO) | Eqs. 3-4; Fig. 6 |
| P-29 | Is the conduction in parallel with the STO substrate tested with a control (same film on an insulating substrate)? | ad hoc; benchmark C-002 (STA on GdScO3 control), C-001 (LSAT) | 2DEG headline |
| P-30 | Does a T^2 term in rho(T) discriminate electron-electron from electron-phonon scattering, and do the fit coefficients support the stated hierarchy? | ad hoc; benchmark C-003 | Eq. 1; Table S1 |

All ad hoc benchmarks above were opened in this run (see Part B); none is an unverified judgement.

## Part B: Reference triage

Records of 47 references with a DOI were checked with `scripts/verify_citations.py` (outputs kept in the work folder). Method: the paper's DOI and reference text were sent as listed in the paper, except that DOIs for [29], [30], [31], [33], [45], [58], [64], [65] were found by me (Crossref bibliographic search) because the paper gives none or a non-DOI form. All 47 matched on first author, year and (where comparable) title. Two records carry notices: [31] Ohtomo and Hwang has an erratum (doi:10.1038/nature04773), read in Phase 4: it corrects the y-axis unit label of Fig. 2a,b (ohms per square, not milli-ohms) and states that no result changes; [61] Dill et al. has an erratum (doi:10.1063/5.0329983), content not read (background reference for a fitting method, no claim leans on it). Refs. [28] and [37] are the same work listed twice.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] (= [37]) J. Zhang et al., Small Sci. 2021 | basis of the method (three-carrier Hall model, parallel conduction, ohmic STA/STO interface); source of a number (STO density); one of several supports for existence of the 2DEG | Intro; III.B (several places) | matches | none | high |
| [30] H. Okuma et al., Appl. Phys. Express 2024 | comparison/benchmark (alpha_R, rocking curve, critical thickness ~80 nm); sole support for the "limited number of studies" statement | Intro; III.A; III.B | matches | none | high |
| [59] H. Okuma et al., Phys. Rev. Mater. 2024 | comparison/benchmark (alpha_R of SrNbO3); method precedent | III.B | matches | none | high |
| [31] A. Ohtomo and H. Y. Hwang, Nature 2004 | comparison/benchmark (LAO/STO mobility) | Intro; III.B | matches | erratum (units label, no result changed) | high |
| [42] J. Coulter et al., PRL 2026 | support for the electron-electron interpretation of the T^2 term | III.B | matches | none | high |
| [43] J. Zhang et al., PRB 2021 | support for MR magnitude | III.B | matches | none | medium |
| [29] X. Zhang et al., PRB 2023 | sources of numbers/comparison for STA mobility and n | III.B (several) | matches | none | medium |
| [65] J. Fujioka et al., Nat. Commun. 2019 | comparison (mobility of other 5d oxides) | III.B | matches | none | medium |
| [45] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 1980 | theoretical basis of the WAL analysis | III.B | matches (record only; full text not accessible) | none | high (record only; not readable) |
| [55], [56], [57] Hurand 2015; Caviglia 2010; Lin 2019 | comparison/benchmark (B_so, B_phi ranges for LAO/STO) | III.B | match | none | medium; [56] read for its Rashba relation |
| [33] Z. Ali et al., Mater. Chem. Phys. 2015 | source of a number (bulk lattice parameter 4.007 A) | III.A | matches (Crossref; title "Theoretical studies ..." as given by the paper) | none | medium; full text not accessible; see Okuma [30] for the content |
| [60] Vurgaftman 1998; [61] Dill 2025 | basis of the multi-carrier fit method | III.B | [61] matches; [60] no DOI, not checked | [61] erratum, content not read | medium |
| [58] Lee and Ramakrishnan 1985 | theoretical basis (dephasing exponent) | III.B | matches | none | medium |
| [62] Reagor and Butko 2005; [63] Spinelli 2010; [64] Santander-Syro 2011 | source of numbers (STO mobility 1000, n 1e16-1e20 cm^-3) | III.B | [63], [64] match; [62] no DOI, not checked | none | medium |
| [38]-[41] Behnia; Abrikosov; Landau; Oka | basis of the Fermi-liquid analysis | III.B | [38], [41] match; others no DOI, not checked | none | low |
| [32] Vicente-Arche; [46]-[54] Alpha_R benchmark chart sources | comparison/benchmark (data points in Fig. 5d) | Fig. 5d | [32], [47], [48], [49], [51], [52], [53], [54] match; [46], [50] no DOI, not checked | none | low (chart values not re-extracted) |
| [34]-[36] Sr2Ta2O7; Di Pietro; Wan | background (insulating Ta5+; SrNbO3 oxygen dependence) | III.A, III.B | [35], [36] match; [34] no DOI, not checked | none | low |

Background references, low priority: [1]-[27] and [44]: [3], [7], [10]-[17], [19]-[20], [22]-[26] matched (DOI records); [15] carries a DOI of unusual form (10.1002/adfm.78127) but the record matches; [1], [2], [4]-[6], [8], [9], [18], [21], [27], [44] have no DOI in the paper (not checked). No record mismatch, not-found or retraction notice was found.

Incomplete or placeholder citations in the text: none found. Duplicate entry: [28] and [37] are one reference, which also means that [37] (cited for "recent band alignment models predicting the formation of an ohmic junction" and for the low-temperature resistivity of "previously reported STA thin films") is the same work as [28].

Relevant work not cited and that a reader would expect: none added beyond sources already cited by the paper. Note: ref. [28] already reported, for SrTaO3/SrTiO3, a high-RRR low-resistivity state, large MR, nonlinear Hall effect, and a three-carrier fit with a hole-like 2DEG of mobility "several thousand" and density about 1e13 cm^-2 (opened in Phase 4); the paper credits [28] for the existence of the 2DEG and for the three-carrier model, and says its mobility is "consistent with previous reports", but the abstract presents the hole-like 2DEG, the 3000 cm2/Vs mobility and the multi-channel conduction as new observations without saying that [28] obtained the same kind of result with the same model.

## Reading list for Phase 4 (fixed at the end of Phase 2)

[28], [30], [59], [31], [42], [43], [29], [65], [56]. [45] and [33] are on the list but their full text is not reachable (see Phase 4 note).
