# Checklist and reference triage (Phase 1)

Paper: "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface" (arXiv:2612.16445v1). Ids of the form A-01 to G-05 are claim ids in `02_claims_registry.md`. Ids of the form C-0nn are citation ids in `citations.json`. Page numbers are PDF page numbers.

## Part A: Checklist

**Cards selected.** The seven core cards, all of which apply to an experimental paper: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY and C-STATISTICS. No technique cards installed (ablation).

**User concerns from intake.** None. The request asks for a standard review of the paper; no concern was stated, so no item is tagged `user`.

**Techniques used in the paper, all of them techniques with no card.** Pulsed laser deposition of oxide films; X-ray diffraction, reflectivity, rocking curves and reciprocal space mapping; atomic force microscopy and electron microscopy of the surface; X-ray photoelectron spectroscopy; four-terminal resistivity, magnetoresistance and Hall measurements in a 9 T cryostat; Fermi-liquid fitting of the resistivity; weak-antilocalization analysis with the Hikami-Larkin-Nagaoka (HLN) expression; multi-carrier Hall fitting; comparison of a Rashba parameter with values from the literature. Two of these carry the headline claims: the HLN analysis (E-02, F-02, F-06, F-07) and the multi-carrier Hall fit with the assignment of the conducting channels (D-09, F-07, G-04). Ad hoc items are written for those two only (P-23 to P-30). No ad hoc items are written for the other techniques, because no headline claim rests on them alone; the cards cover the points that matter for them.

**Card item dropped as not applicable.** C-CONTROLS, protection against expectation (randomised allocation or ordering, blinding): every result is an instrument reading on a physical sample and no human judgement enters the data. Whether analysis choices were fixed before the data were seen is still asked, under P-21. C-EVIDENCE item 1 is kept in a reduced form (P-11), because no claim in this paper is tier 3.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (resistivity, magnetoresistance and Hall curves, XRD, XPS) available, and does the paper say where and in what form? | C-AVAILABILITY (data) | Data availability statement, p. 10 |
| P-2 | Is the analysis code available, or are the fits (Fermi-liquid, HLN, three-carrier Hall, XPS deconvolution) described well enough to write them again: equations, free and fixed parameters, fit ranges, start values? | C-AVAILABILITY (code and analysis detail) | Eqs. (1) to (4); Sec. III.B |
| P-3 | Does each headline quantity (lattice parameters, Ta4+ fraction, resistivity and RRR, magnetoresistance, n and mu, B_phi, B_SO, l_phi, l_SO, alpha_R) carry an uncertainty, and does the paper say how it was obtained? | C-UNCERTAINTY (uncertainty stated) | All numerical results; Figs. 1 to 6, S4, S8, S9, Table S1 |
| P-4 | Are the fit uncertainties carried into derived quantities: l_phi and l_SO from B_phi and B_SO, alpha_R from l_SO and a mass, n and mu of the 2DEG from a fit with fixed parameters? | C-UNCERTAINTY (carried through) | Fig. 5(b), (c), (e), (f); alpha_R; Fig. 6 |
| P-5 | Is the calibration of the instruments described: thickness calibration of the deposition rate by XRR, temperature and field of the cryostat, current and voltage sources, contact geometry and geometry factors, XPS energy scale? | C-UNCERTAINTY (calibration) | Sec. II, p. 2; Sec. III.A, B |
| P-6 | Is there a control in which the claimed effect should be absent: a bare SrTiO3 substrate with the same thermal history, a film on an insulating substrate, or a film too thin or too thick for the interface? | C-CONTROLS (control comparison) | D-09, F-07, B-06; Secs. III.B, IV |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against: conduction in the substrate or in the film rather than at the interface; classical or other quantum corrections to the low-field magnetoresistance; other spin-relaxation mechanisms; electron-phonon scattering for the T-squared term? | C-CONTROLS (alternatives tested) | Sec. III.B, Figs. 4 to 6 |
| P-8 | Is each step from raw data to the plotted or quoted result described: peak fitting and widths in XRD, XRR simulation, XPS background and doublet constraints, resistivity from sheet resistance and thickness, symmetrisation and antisymmetrisation of R_xx and R_xy, HLN fit window, Hall fit? | C-PROCESSING (every step described) | Secs. II, III.A, III.B |
| P-9 | For the headline results, is the unprocessed data shown or available next to the processed version: raw R_xx(B) and R_xy(B), raw XRD scans, raw XPS spectra? | C-PROCESSING (unprocessed data) | Figs. 1, 2, 4, 5, 6 |
| P-10 | Do the fitted parameters survive reasonable changes of the processing: fit window of the HLN and Fermi-liquid fits (2 to 200 K in the text, 2 to 250 K in Sec. S5), start values, and the fixed parameters of the Hall fit? | C-PROCESSING (robustness) | Eq. (1); Eq. (2); Eqs. (3), (4) |
| P-11 | No claim in the registry is tier 3, so the card's own condition is not met. In reduced form: is the evidence for the strongly worded headline claims ("giant", "ultra-high mobility", "exceptionally strong", "ranking among the highest") stronger than a routine result would need? | C-EVIDENCE (strength against size of claim) | Title; abstract; conclusions; A-11, D-09, E-02, F-06, G-03, G-04 |
| P-12 | Does more than one independent kind of measurement support each headline claim (for the 2DEG: the Hall fit and a direct probe; for the Rashba splitting: weak antilocalization and a spin-sensitive or gate-dependent probe)? | C-EVIDENCE (independent lines) | D-09, E-02, F-06, F-07, G-04 |
| P-13 | Does each sentence of the abstract and of the conclusions correspond to a specific result in the body, stated no more strongly than that result ("observation of giant Rashba spin splitting"; "a promising platform for efficient spin-charge interconversion")? | C-EVIDENCE (conclusions matched) | Abstract; Sec. IV |
| P-14 | Does any quoted or plotted value lie beyond an established limit or far beyond the best values of others, and does the paper say so: an HLN prefactor near 1e6, a mobility implied by rho(2 K) near 1e-8 ohm cm, a mobility above LAO/STO, a Rashba parameter said to be among the largest? | C-EVIDENCE (values beyond limits) | Figs. 3, 5, 6; Sec. III.B |
| P-15 | Does each quantity have one value wherever it appears: c against growth temperature in text and Fig. S4(b), thickness range in text and supplement, Fermi-liquid parameters in text and Table S1, the statement that no film has an upturn and Fig. 3(a), the l_phi exponent? | C-CONSISTENCY (same quantity, same value) | Text, figures, captions, Sec. S1 to S7 |
| P-16 | Can the numbers be recomputed from the stated inputs: the strain from 4.007 and 3.905 angstrom, XPS fractions against carrier density, alpha_R from l_SO and a mass, the five-order and tenfold ratios, sheet resistance against thickness, the conductance of the fitted channels? | C-CONSISTENCY (recomputable) | Secs. III.A, III.B; Figs. 2, 3, 5, 6 |
| P-17 | Does each figure show what the text says, with axes, units and legends that allow the reader to check (Fig. 1(a) peak widths, Fig. 3 curves, Fig. 4, Fig. 5(d) in eV nm, Fig. 6)? | C-CONSISTENCY (figures show what the text says) | Figs. 1 to 6, S3 to S9 |
| P-18 | Where panels are presented as different films or temperatures, do they show different data? Checked at the resolution of the page images. | C-CONSISTENCY (separate measurements, separate data) | Figs. 3, 4, 5, 6, S8, S9 |
| P-19 | Is the number of independent samples behind each result stated, and what counts as one: films per thickness, growths per pressure? | C-STATISTICS (sample size) | Every result; Fig. 3 to Fig. 6 |
| P-20 | Are conclusions based on effect sizes with uncertainties ("pronounced", "giant") and not on adjectives or thresholds? | C-STATISTICS (effect sizes) | Abstract; Sec. III.B |
| P-21 | Were the analysis choices that affect the result disclosed: which films and temperatures are shown or fitted (the 8.3 and 56.8 nm films are missing from the magnetoresistance), fit windows, fixed parameters, whether they were fixed before the data were seen? | C-STATISTICS (analysis choices disclosed) | Figs. 4 to 6, S8 |
| P-22 | Is the scatter in the data and in the fitted parameters what the measurement should give, and are fitted curves marked as such (smooth fitted B_phi and B_SO, residuals not shown)? | C-STATISTICS (scatter fits measurement) | Fig. 5(a) to (c), (e); Fig. 6(a), (c), (d) |

**Ad hoc items for the HLN weak-antilocalization analysis** (a technique with no card, on which E-02 and F-02 rest). Each names its benchmark; every benchmark is a citation in `citations.json` and goes through Phase 7.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | Is the HLN expression applicable: is B much smaller than the characteristic field of elastic scattering B_e = hbar/(4 e l_e^2), and how does l_phi compare with the film thickness and with l_e? | ad hoc | [57] (C-008): the diffusion limit holds when B is much smaller than B_e, about 100 T in that system; [56] (C-007): "the diffusive regime holds for fields up to 4 T" | Sec. III.B, Fig. 5; E-02, E-03, E-04, E-11, F-02 |
| P-24 | Is the fitted prefactor alpha of order one when the correction is written in units of e^2/(pi h), and if it is not, is the departure explained? | ad hoc | [56] (C-007), [55] (C-006): fits written in units of e^2/(pi h) | Fig. 5(a), Eq. (2); E-02, E-03, E-05, F-02 |
| P-25 | Is the spin-relaxation mechanism identified (Dyakonov-Perel against Elliott-Yafet) by a test, such as the dependence of the spin-orbit relaxation rate on the scattering time, before l_SO is turned into a Rashba parameter? | ad hoc | [59] (C-003): the Dyakonov-Perel test with the scattering time; [56] (C-007) | Fig. 5(f); F-01, F-02 |
| P-26 | Are the effective mass, the temperature and the film behind alpha_R = hbar^2/(2 m l_SO) stated and sourced, and is the relation the one the cited sources use? | ad hoc | [59] (C-003), [55] (C-006) | p. 8; F-01, F-02 |
| P-27 | Is the dimensionality and the location of the weak-antilocalization channel shown, for example by the dependence of the low-field magnetoresistance on the field angle and by the thickness scaling of the fit parameters? | ad hoc | [29] (C-014): STA on KTaO3 with a 2D to 3D crossover, with anisotropic magnetoresistance and planar Hall effect (abstract only; unverified judgement for the details of the method) | Fig. 4, Fig. 5, Fig. S8; E-02, F-07 |

**Ad hoc items for the multi-carrier Hall fit and the separation of the channels** (a technique with no card, on which D-09 and F-07 rest).

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-28 | Is the multi-carrier fit well posed: are the free parameters fewer than the independent features of R_xx(B) and R_xy(B), are both curves fitted together, and are parameter uncertainties given? | ad hoc | [61] (C-011): four free parameters need four or more polynomial features | Eqs. (3), (4); Fig. 6; D-06, D-07, D-09 |
| P-29 | Do the fitted channels reproduce the measured zero-field conductance and the measured magnetoresistance, and not only the shape of R_xy(B)? | ad hoc | [28] (C-001): a three-carrier model whose parameters are constrained by independent data | Fig. 6, Fig. 3(d), Fig. 4; D-06, D-09 |
| P-30 | Are the contributions of substrate, film and interface separated by a control: a film on an insulating substrate, a bare substrate with the same thermal history, or a thickness series down to the interface scale? | ad hoc | [30] (C-002): the films were grown on an insulating substrate "to exclude interface conduction"; [41] (C-009): substrates "might have become conductive under reductive growth conditions" | Secs. III.B, IV; D-09, F-07 |

No ad hoc benchmark is left unverified apart from the detail noted under P-27, where only the abstract of [29] was read.

## Part B: Reference triage

Priority follows only how much the argument leans on the reference and the state of its record. The authorship of a reference plays no part.

### References that a claim, a number, a method or the theory leans on

| Reference | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] and [37], the same record listed twice (J. Zhang et al., Small Sci. 2 (2021)) | Sole support for the interfacial 2DEG at STA/STO; basis of the three-carrier method (with [60], [61]); source of the numbers n_theory, mu_STO and n_STO (with [29], [62] to [64]); basis of the ohmic-junction picture; benchmark for the low-temperature resistivity and the RRR (C-001) | pp. 1, 2, 4 to 5, 8 to 10 | matches (listed as two entries) | none found | high |
| [30] (H. Okuma et al., Appl. Phys. Express 17 (2024)) | Source of numbers and comparison: the critical thickness of about 80 nm, the best rocking-curve widths, the Rashba values compared in Fig. 5(d) (C-002) | pp. 1 to 3, 8 to 10 | matches | none found | high |
| [59] (H. Okuma et al., Phys. Rev. Mater. 8 (2024)) | Source of the SrNbO3 Rashba value used for comparison (cited as [30, 59]); the conversion relation from l_SO to alpha_R (C-003) | p. 8 | matches (title compared by hand) | none found | high |
| [31] (A. Ohtomo, H. Y. Hwang, Nature 427 (2004)) | Comparison or benchmark: the LAO/STO mobility and the capped-interface picture (C-004) | pp. 2, 10 | matches | corrigendum, Nature 441, 120 (2006), read (C-005): the axis units of Fig. 2a and b, no result changes | high |
| [45] (S. Hikami, A. I. Larkin, Y. Nagaoka, Prog. Theor. Phys. 63 (1980)) | Theoretical basis of the weak-antilocalization analysis, Eq. (2) (C-019) | p. 7 | matches | none found | high |
| [61] (J. E. Dill et al., J. Appl. Phys. 137 (2025)) | Basis of the multi-carrier Hall method (with [28], [60]) (C-011) | p. 9 | matches | correction (erratum), J. Appl. Phys. 139 (2026), doi:10.1063/5.0329983; the page refused the request, so it was not read (C-012) | high |
| [41] (D. Oka et al., Phys. Rev. B 92 (2015)) | Comparison for the Fermi-liquid coefficients ("consistent with prior findings"); also comments on conducting SrTiO3 substrates (C-009) | p. 6 | matches (title compared by hand) | none found | medium |
| [42] (J. Coulter et al., Phys. Rev. Lett. 136 (2026)) | Sole support for the statement that the T-squared term reflects established electron-electron behaviour (C-010) | p. 6 | matches | none found | medium |
| [43] (J. Zhang et al., Phys. Rev. B 104 (2021)) | Comparison for the magnetoresistance: "consistent with values previously reported" (C-013) | p. 7 | matches (title compared by hand) | none found | medium |
| [49] (D. Kwon et al., Sci. Rep. 13 (2023)) | Comparison: the CaZrO3/SrTiO3 Rashba value among the benchmarks of Fig. 5(d) (C-015) | p. 9 | matches | none found | medium |
| [32] (L. M. Vicente-Arche et al., Adv. Mater. 33 (2021)) | Comparison: the Al/KTaO3 point of Fig. 5(d); the capped-interface statement (cited with [31]) (C-023) | pp. 2, 9 | matches (title compared by hand) | none found | medium |
| [29] (X. Zhang et al., Phys. Rev. B 108 (2023)) | Comparison: STA on KTaO3, for the oxygen-rich resistivity, n_theory and the mobility; one of the three prior STA studies (C-014) | pp. 1, 4, 8, 10 | matches (title compared by hand) | none found | medium |
| [33] (Z. Ali et al., Mater. Chem. Phys. 162 (2015)) | Source of a number: the bulk lattice parameter 4.007 angstrom behind the strain of -2.5 % (C-024) | p. 3 | matches | none found | medium |
| [55] (S. Hurand et al., Sci. Rep. 5 (2015)); [56] (A. D. Caviglia et al., Phys. Rev. Lett. 104 (2010)); [57] (W. Lin et al., Nat. Commun. 10 (2019)) | Comparison or benchmark: the LAO/STO ranges of B_SO and B_phi ("[55-57]") and the temperature independence of B_SO ([55]) (C-006, C-007, C-008) | p. 8 | match | none found | medium |
| [60] (I. Vurgaftman et al., J. Appl. Phys. 84 (1998)) | One of three method sources of the multi-carrier fit (C-022) | p. 9 | matches | none found | medium |
| [62] (D. W. Reagor, V. Y. Butko, Nat. Mater. 4 (2005)); [63] (A. Spinelli et al., Phys. Rev. B 81 (2010)); [64] (A. F. Santander-Syro et al., Nature 469 (2011)) | Sources of two numbers fixed or compared in the Hall fit: the substrate mobility of about 1000 ([28, 62]) and the substrate density range 1e16 to 1e20 ([28, 63, 64]) (C-025, C-016, C-026) | p. 10 | match (title of [63] compared by hand) | none found | medium |
| [65] (J. Fujioka et al., Nat. Commun. 10 (2019)); [14] (J. M. Ok et al., Sci. Adv. 7 (2021)) | Comparison: mobilities of CaIrO3 and SrNbO3 against which the interfacial mobility is set (C-017, C-018) | pp. 1, 2, 10 | match | none found | medium |
| [38] (K. Behnia, Ann. Phys. 534 (2022)) | Theoretical basis of the Fermi-liquid form of Eq. (1) (cited as [38-40]) (C-020) | p. 6 | matches | none found | medium |
| [58] (P. A. Lee, T. V. Ramakrishnan, Rev. Mod. Phys. 57 (1985)) | Theoretical basis of the dephasing exponent: electron-electron scattering (C-021) | p. 8 | matches | none found | low |

### Other references (background, low priority)

[1] to [13], [15] to [27], [34] to [36] (an insulating Sr2Ta2O7 and the oxygen-pressure sensitivity of SrNbO3), [44] (Kohler's rule, p. 7) and [46] to [48], [50] to [54] (comparison points of Fig. 5(d), p. 9): the record matches in each case and none carries a notice. Exceptions and limits:

- [39] (Abrikosov, a book) and [40] (Landau, 1956) have no DOI or arXiv identifier: record not checked.
- [2] could not be looked up by its DOI, which contains characters the lookup cannot handle; the record found by a bibliographic search matches the reference as cited.
- [15], [16], [26], [34], [48], [50], [51], [52]: the record's title contains markup, so the title was compared by hand; it matches.
- The comparison points of Fig. 5(d) from [46] to [48] and [50] to [54] were not checked against the values plotted; the verdict on F-05 rests on the plot itself (Appendix C of the synthesis).

### Incomplete or placeholder citations

None. Every one of the 65 entries is cited in the text and no citation points to an entry that does not exist. Three small defects: [28] and [37] are the same record; the caption of Fig. 5(d) lists its sources as "[30, 32, 46-54]" and omits [59], although the figure carries a SrNbO3/STO point whose value comes from [59]; two typographical slips, "Structral properties" for the heading of Sec. III.A and "ALO/KTO" for AlOx/KTaO3 (p. 2).

### Relevant work the paper does not cite

None named. No uncited source that a reader would expect was identified that could also be checked in this run.
