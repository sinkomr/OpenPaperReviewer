# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: pulsed laser deposition growth; XRD (theta-2theta, rocking curve, phi-scan, RSM) and XRR; AFM/FESEM; XPS (Ta 4f valence); four-terminal resistivity vs temperature and Fermi-liquid fitting; magnetoresistance; weak-antilocalization (HLN) analysis; Hall effect with a three-carrier fit. Ad hoc items were written for the four that carry the headline claims (HLN analysis, multi-carrier Hall fitting, resistivity of a film on a conducting substrate, XPS valence) and for XRD/RSM strain, five techniques in all. PLD growth, XRR, AFM and FESEM carry no headline claim and got no ad hoc items.

Card items dropped as not applicable: C-CONTROLS item 2 (randomized allocation and blinding: the study is a physical measurement on grown films with no subject allocation). No user concerns were given (standard review), so no `user` items.

### From the core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier or a reason? | C-AVAILABILITY 1 | Data statement, p. 10 |
| P-2 | Is the analysis code available or the analysis described well enough to redo? | C-AVAILABILITY 2 | HLN, Hall fits, Fermi-liquid fit, pp. 6-10 |
| P-3 | Does each headline quantity carry an uncertainty with its derivation? | C-UNCERTAINTY 1 | alpha_R, mu_2DEG, n_2DEG, MR, RRR, Ta4+ fraction |
| P-4 | Are uncertainties carried into derived quantities (alpha_R from l_so, m; sheet to volume quantities)? | C-UNCERTAINTY 2 | alpha_R, Delta sigma, n and mu |
| P-5 | Is calibration of each instrument (thickness, thermometry, field, XPS energy scale) described? | C-UNCERTAINTY 3 | Methods, p. 2 |
| P-6 | Is there a control in which the effect should be absent and is it shown absent (e.g. bare substrate through the same growth, film on an insulating substrate)? | C-CONTROLS 1 | interface 2DEG, Rashba claims |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement, not only argued against? | C-CONTROLS 3 | H4, H5, H6, H9, H11, H12 |
| P-8 | Is every step from raw data to plotted result described (symmetrization, sheet-to-volume conversion, fit windows, parameter bounds)? | C-PROCESSING 1 | pp. 7-10 |
| P-9 | Are raw and processed data both shown for the key results (e.g. low-field MR before conversion to Delta sigma)? | C-PROCESSING 2 | Figs. 4-6 |
| P-10 | Do the features claims rest on survive reasonable changes of fit range, fixed parameters or model? | C-PROCESSING 3 | HLN and three-carrier fits |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H4, H6, H10 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Rashba, 2DEG |
| P-13 | Does each conclusion in abstract and conclusions trace to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-14 | Does any value lie beyond an established limit or far beyond best reported values, and is it accounted for? | C-EVIDENCE 4 | alpha ~ 10^6, rho(2 K), RRR, MR |
| P-15 | Does each quantity have the same value wherever it appears (abstract, text, figures, supplement)? | C-CONSISTENCY 1 | thicknesses, A and B, rho(2 K), n, "orders of magnitude" |
| P-16 | Can derived numbers be recomputed from the reported inputs? | C-CONSISTENCY 2 | l from B, alpha_R, sheet conductance, Hall angle |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 3, 4, 5e, 5d, 6d; S4b |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3c, 4, 5b, 5c, 6c |
| P-19 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | one film per thickness and condition |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | alpha_R, exponents, MR ratios |
| P-21 | Are analysis choices (films shown, fixed parameters, fit windows) fixed in advance or disclosed? | C-STATISTICS 3 | Fig. 4, 5, 6 selection of films |
| P-22 | Does the scatter fit the measurement (fits too good, or noise visible)? | C-STATISTICS 4 | Figs. 5a, 6a, 6c-d |

### Ad hoc items (technique-specific)

Weak-antilocalization (HLN) analysis. Benchmarks: the original HLN paper [45] (abstract only, opened in Phase 7; its full text was not read, so these items rest on the two opened papers below where they rely on a prefactor scale), and two papers that apply the 2D theory to the same material family and were opened in this run (Okuma et al., Appl. Phys. Express 17, 093001 (2024), `doi:10.35848/1882-0786/ad7932`; Caviglia et al., Phys. Rev. Lett. 104, 126803 (2010), `doi:10.1103/physrevlett.104.126803`).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-23 | Is the fitted prefactor alpha of order one per 2D channel, so that the size of Delta sigma is of order e^2/(pi h) per sheet? Is a value far beyond that scale explained? | ad hoc; HLN [45]; opened: Okuma 2024 (fits sheet conductance in units of e^2/pi h) | Eq. 2, Fig. 5a, p. 8 |
| P-24 | Is the fitting field range confined to the field scale of the quantum correction, and is the low-field magnetoresistance shown on its own scale? | ad hoc; Caviglia 2010; Okuma 2024 | Figs. 4, 5a |
| P-25 | Is the film in the 2D limit (l_phi larger than the thickness, or the correct 3D form used) for every thickness analysed? | ad hoc; Okuma 2024 (shades the 2D regime where l_in > t) | Fig. 5e, 32.5 and 41.2 nm films |
| P-26 | Is a Rashba (Dyakonov-Perel) origin of the spin-orbit scattering distinguished from Elliott-Yafet or bulk spin-orbit scattering (tau_so against tau_p, gate or field dependence)? | ad hoc; Caviglia 2010; Okuma SNO (PRM 8, 015001) | Rashba claim |
| P-27 | Are the effective mass, the film and the temperature used to get alpha_R stated, with the uncertainty carried? | ad hoc; Okuma 2024 (assumes m = 2.8 m0, stated) | p. 8 |

Multi-carrier Hall fitting. Benchmark: Zhang et al., Small Sci. 2, 2100087 (2021) (`doi:10.1002/smsc.202100087`, opened) and Vurgaftman et al., J. Appl. Phys. 84, 4966 (1998) (abstract only, C-012).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-28 | Do the fitted channel conductances sum to the measured zero-field conductance, and does the same parameter set reproduce the measured rho_xx(B)? | ad hoc; Zhang 2021 (writes G_total as the sum of channels and matches rho) | Fig. 6, Eqs. 3-4 |
| P-29 | Are parameters held fixed consistent with independent data at the temperatures of the fit (here the room-temperature bulk values at 2-20 K)? | ad hoc; unverified judgement | p. 10, Fig. S9 |
| P-30 | Is the sign (electron or hole) of the minor channel determined by the fit, and are alternatives (all-electron multiband, bulk Fermi-surface curvature) fitted and compared, with parameter uncertainties and degeneracy given? | ad hoc; Zhang 2021 (itself lists Fermi-surface curvature as an alternative); Vurgaftman 1998 (abstract only, C-012) | Fig. 6 |
| P-31 | Is the location (interface or bulk) of the channel tested by thickness, gating or a control substrate? | ad hoc; Zhang 2021 (insulating-substrate control); Okuma 2024 (LSAT) | Fig. 6c-d |

Resistivity of a film on a conducting substrate.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-32 | Is the measured low-temperature resistivity attributed to the film, when parallel substrate or interface channels are said to conduct (and has a control on an insulating substrate been used to separate them)? | ad hoc; Zhang 2021 (RRR ~1 on insulating GdScO3, ~10^4 on STO) | Figs. 3, S7; Eq. 1; RRR as defect metric |
| P-33 | Is T^2 (Fermi-liquid) behaviour fitted over a range where it dominates, with a physically reasonable second term? | ad hoc; unverified judgement | Eq. 1, Table S1 |

XPS valence analysis.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-34 | Is the Ta4+ fraction (surface-sensitive, air-exposed film) shown to track bulk carrier density and resistivity quantitatively, with fit constraints and energy referencing described? | ad hoc; unverified judgement (no source opened) | Fig. 2, S6 |

XRD and reciprocal-space mapping of strain.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-35 | Is the in-plane lattice parameter of each film measured (RSM) and the strain stated relative to an experimental bulk value? | ad hoc; Okuma 2024 (reports a and c for every film) | Fig. 1e, S4 |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 47 references with an identifier (the DOIs for [29], [30], [31], [45], [58] and [8] are not printed in the paper; they were found by title and first author through Crossref in this run). All 47 records exist and match the first author, year and title as cited; the "title not found" lines for some entries come from markup in the registry's titles and were compared by hand. Notices found on records: [31] has an erratum (doi:10.1038/nature04773; its reason was not read in this run); [61] has a correction (doi:10.1063/5.0329983; its reason was not read). No retraction or expression of concern was found. Ref. [37] is the same paper as ref. [28] (duplicate entry); refs. [1], [2], [4]-[6], [9], [18], [21], [27], [33]-[34], [39]-[40], [44], [46], [50], [62] either carry no identifier in the paper or were not looked up (marked not checked, background).

### Priority table

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] (= [37]) Zhang et al., Small Sci. 2021 | basis of the three-carrier method; source for "high-mobility 2DEG via charge transfer", n_STO, mu_STO; benchmark for rho, RRR | pp. 2, 5, 10 | matches | none found | high |
| [30] Okuma et al., APEX 2024 | comparison and benchmark: alpha_R, rocking-curve FWHM, critical thickness ~80 nm, "SrNbO3 1.0e-12"; Fig. 5d | pp. 1, 3, 8, 10 | matches | none found | high |
| [59] Okuma et al., PRM 2024 | source of the 1.0e-12 eV m benchmark and the alpha_R relation | p. 8 | matches | none found | high |
| [45] Hikami, Larkin, Nagaoka 1980 | theoretical basis of the HLN fit | p. 7 | matches | none found | high |
| [43] Zhang et al., PRB 104, L161404 | comparison for MR magnitude (sole cited support for "consistent with values previously reported") | p. 7 | matches | none found | high (alternative explanation of the MR shape) |
| [56] Caviglia et al. 2010 | benchmark for B_so, alpha_R of LAO/STO | p. 8 | matches | none found | medium |
| [55] Hurand et al. 2015; [57] Lin et al. 2019 | benchmark for B_so, B_phi ranges | p. 8 | matches | none found | medium |
| [29] Zhang et al., PRB 108, 235114 | comparison (STA/KTO WAL; 2D to 3D crossover) | pp. 2, 10 | matches | none found | medium |
| [58] Lee and Ramakrishnan 1985 | theoretical basis of l_phi ~ T^-p | p. 8 | matches | none found | medium |
| [60] Vurgaftman 1998; [61] Dill 2025 | basis of the Hall-fitting method | p. 9 | matches | [61] correction | medium |
| [63] Spinelli 2010; [62] Reagor and Butko 2005 | source of n_STO range and mu_STO = 1000 | p. 10 | [63] matches; [62] not checked | none | medium |
| [31] Ohtomo and Hwang 2004; [32] Vicente-Arche 2021; [46]-[54] | comparison values: LAO/STO mobility (p. 10), Fig. 5d alpha_R points | pp. 2, 8, 10 | match | [31] erratum | medium |
| [33] Ali et al. 2015 | source of a_bulk = 4.007 A (theory) and the -2.5% strain | p. 3 | not checked (no identifier) | | medium |
| [64] Santander-Syro 2011 | n range of STO | p. 10 | matches | none | low |
| [38], [41], [42] | Fermi-liquid comparison; A and B values | p. 6 | match | none | low |
| [65] Fujioka 2019 | mobility comparison "5d TMOs" | p. 10 | matches | none | low |
| [14] Ok 2021 | cited for the mobility comparison with LAO/STO ("SrNbO3") | p. 10 | matches | none | low |
| [35], [36], [34], [18], [19], [20] | resistivity comparisons, background | pp. 4-5 | match | none | low |
| All other references ([3], [7]-[13], [15]-[17], [21]-[27]) | background | pp. 1-2 | match | none found | low |

### Reading list for Phase 4 (fixed after the registry; see 02)

[28], [30], [59], [43], [56], [29], [45]. Refs. [58] and [60] are background for methods and were not deep-dived.

### Incomplete or placeholder citations

- Refs. [28] and [37] are the same paper listed twice; text uses both numbers (pp. 2, 5, 10).
- Ref. [25] lists "P. K. Muduli" twice as author.
- Refs. [14], [30], [31] are cited together for the claim that the 2DEG mobility is an order of magnitude above LAO/STO (p. 10); [14] and [30] do not concern LAO/STO mobilities.
- Ref. [30] is cited with [59] for "SrNbO3 ... 1.0e-12 eV m" (p. 8), but [30] is the SrTaO3 paper.
- Ref. [62], [1], [2], [9], [27], [33], [34] etc. carry no DOI; not a placeholder, only less checkable.
- No "[ref]" placeholder or citation without a list entry was found.

### Relevant work not cited

- Okuma et al., Appl. Phys. Express 17, 093001 (2024) is cited, but its central finding (STA on an insulating LSAT substrate with alpha_R of the same size) is not used in the interface argument. No other specific uncited work is named here.
