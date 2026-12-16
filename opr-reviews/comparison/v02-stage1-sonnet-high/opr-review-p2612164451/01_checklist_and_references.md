# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: PLD growth; XRD (theta-2theta, rocking curve, phi, RSM), XRR, AFM, FESEM; XPS valence analysis (Ta 4f); four-terminal resistivity vs T with a Fermi-liquid fit; magnetoresistance; Hall effect with a single-band analysis and a three-carrier fit; weak antilocalization analysis with the Hikami-Larkin-Nagaoka (HLN) formula and extraction of l_phi, l_so and the Rashba parameter. Ad hoc items were written for the three that carry the headline: the HLN/WAL analysis, the multi-carrier Hall fit, and the attribution of transport to an interface rather than the film or substrate. No user concerns (standard review).

Core cards: all seven were applied. Dropped: C-CONTROLS item 2 (randomization and blinding of allocation, P-7 in the card order) does not apply to a materials growth and transport study with no allocation of subjects. Nothing else was dropped.

### From the core cards

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement, p. 11 |
| P-2 | Is the analysis described precisely enough to be rewritten (fit ranges, fixed parameters, free parameters, m, geometry, thickness used)? | C-AVAILABILITY 2 | Eqs. 1-4, pp. 6-10 |
| P-3 | Does each headline quantity (MR, mu_2DEG, n_2DEG, B_phi, B_so, l_phi, l_so, alpha_R, A, B, Ta4+ fraction) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Figs. 2d, 4, 5, 6 |
| P-4 | Are uncertainties carried from fits into l_phi, l_so and alpha_R, including the assumed mass and thickness? | C-UNCERTAINTY 2 | p. 8 |
| P-5 | Is the calibration (thickness by XRR, temperature, field, XPS binding energy, geometry factors) described? | C-UNCERTAINTY 3 | pp. 2, 4 |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. the same film on an insulating substrate; STO substrate alone; a different thickness regime)? | C-CONTROLS 1 | Hall, MR, WAL claims |
| P-8 | For each headline interpretation (interfacial hole-like 2DEG; interfacial Rashba SOC; film Ta4+ governs conduction) is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 5, 8-10 |
| P-9 | Is every step from raw data to plotted/quoted result described (symmetrisation, conversion to sigma_xx, thickness normalisation, background term DB^2, fit window)? | C-PROCESSING 1 | pp. 7-10 |
| P-10 | Are raw (unsymmetrised) R_xx and R_xy traces shown or available? | C-PROCESSING 2 | Figs. 4, 5, 6 |
| P-11 | Do the extracted B_phi, B_so, alpha_R survive reasonable changes in fit window and in the quadratic term? | C-PROCESSING 3 | Fig. 5 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Claims on 2DEG, alpha_R, platform |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract |
| P-14 | Does each concluding statement correspond to a specific result, no more strongly worded? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Does any value lie beyond an established limit or the best values of others (alpha_R ranking; mobility vs LAO/STO; MR vs prior STA/STO)? | C-EVIDENCE 4 | Abstract, Fig. 5d, p. 10 |
| P-16 | Is each quantity given the same value everywhere (thicknesses, A and B, pO2 range, c, orders of magnitude)? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed (strain, n, mu, l from B, alpha_R, RRR, sheet conductances)? | C-CONSISTENCY 2 | pp. 3, 8-10 |
| P-18 | Do figures show what the text says (e.g. n_2DEG constancy; "one of the largest" alpha_R)? | C-CONSISTENCY 3 | Figs. 5d, 6d, S4b |
| P-19 | Where panels are separate measurements, are they different data? | C-CONSISTENCY 4 | Figs. 4, 5, 6, S8 |
| P-20 | Is the number of independent samples per result stated? | C-STATISTICS 1 | all transport results |
| P-21 | Are effect sizes given with uncertainties and conclusions worded to match? | C-STATISTICS 2 | Figs. 5, 6 |
| P-22 | Are analysis choices (fixed parameters, fit window, which film/T for alpha_R, which films shown) disclosed? | C-STATISTICS 3 | pp. 8-10 |
| P-23 | Is the scatter consistent with the measurement (very smooth fitted curves, n_2DEG jumps)? | C-STATISTICS 4 | Figs. 5, 6 |

### Ad hoc items (technique-specific)

Benchmark sources for these items: the two WAL papers on oxide interfaces and films that were opened in full text (C-006 Caviglia et al. 2010; C-007 Hurand et al. 2015; C-001 Okuma et al. 2024 on SrTaO3 films; C-003 Okuma et al. 2024 on SrNbO3), the HLN paper at abstract level (C-005), and the Hall-analysis source at abstract level (C-010). Their access levels are in `citations.json`.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-24 | WAL analysis: is the fitted magnetoconductance of the size set by the quantum correction (a few e^2/(pi h) per sheet, i.e. alpha of order 1 for a 2D channel), and is the fit confined to the low-field range where HLN/ILP applies? (benchmark C-005, C-006, C-007, C-001) | ad hoc | Eq. 2, Fig. 5a, S8 |
| P-25 | WAL analysis: does the paper state the effective mass, the film/temperature and the uncertainty behind alpha_R = hbar^2/(2 m l_so), and does the mass match the cited benchmarks? (benchmark C-001, C-003, C-007) | ad hoc | p. 8, Fig. 5d |
| P-26 | WAL analysis: is the l_phi exponent compared with the correct theory and the data (T^-1/2 for 2D e-e dephasing) and is l_phi greater than the thickness only where 2D theory applies? (benchmark C-011, unverified judgement where only the abstract was read) | ad hoc | Fig. 5e |
| P-27 | Multi-carrier Hall fit: is the number of free parameters smaller than the information in the data, are fixed inputs justified at the temperature of the fit, is the sign of each carrier established independently, and does the fit reproduce rho_xx(B=0) and MR as well as R_xy? (benchmark C-010 for mobility-spectrum analysis; C-002 as the authors' own precedent) | ad hoc | Eqs. 3-4, Fig. 6 |
| P-28 | Interface attribution: is conduction/WAL/Hall attributed to the interface by a measurement that separates it from film and substrate (thickness series on insulating substrate, gating, capping, ARPES/DFT), and is the share of the total conductance carried by the claimed channel stated? (benchmark C-002) | ad hoc | Abstract, pp. 5, 8-10 |
| P-29 | Fermi-liquid analysis: over what range is T^2 dominant, and is B really negligible compared with A in the paper's own table? (no external benchmark; judgement from Table S1) | ad hoc | Eq. 1, Table S1 |
| P-30 | XPS valence analysis: does the Ta4+ fraction (surface-sensitive, constrained fit) establish bulk valence, and is it consistent with the Hall carrier density? (benchmark: none opened; unverified judgement) | ad hoc | Fig. 2 |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` (Crossref) for every reference that has a DOI. Identifiers for [18], [27], [30], [33] and [62] are not printed in the paper's list as I used them; I located the correct DOIs by title in Crossref after my first guesses failed, so those five records were matched by title and author and are marked `matches` on that basis. Refs [37] and [28] are the same work.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Okuma et al., Large Rashba SOC in metallic SrTaO3 thin films, APEX 17, 093001 (2024) | comparison / benchmark; source of "critical thickness about 80 nm", "best rocking-curve values", the alpha_R relation, and (with [59]) of the value alpha_R = 1.0e-12 eV m called "SrNbO3" | pp. 2, 3, 8, 10 | matches (doi:10.35848/1882-0786/ad7932) | none found | high |
| [28]/[37] Zhang et al., Design and realization of ohmic and Schottky interfaces, Small Science 2 (2021) | basis of method (three-carrier Hall fit, parallel-channel argument); source of the 2DEG; theory basis of "ohmic junction" | pp. 2, 5, 9-10 | matches (doi:10.1002/smsc.202100087) | none found | high |
| [59] Okuma et al., Large Rashba parameter for SrNbO3 ultrathin films, PRMaterials 8 (2024) | comparison / benchmark for alpha_R | p. 8 | matches | none found | high |
| [45] Hikami, Larkin, Nagaoka, PTP 63, 707 (1980) | theoretical basis of the WAL analysis | p. 7 | matches | none found | high |
| [43] Zhang et al., Extremely large MR in SrNbO3/SrTiO3, PRB 104, L161404 (2021) | comparison: "consistent with values previously reported for high-purity STA and ... SrNbO3" | p. 7 | matches | none found | medium |
| [29] Zhang et al., SrTaO3/KTaO3 2DEG and WAL, PRB 108, 235114 (2023) | one of several supports for carrier density/mobility of STA/STO | pp. 2, 4, 9 | matches | none found | medium |
| [55] Hurand; [56] Caviglia; [57] Lin | comparison: LAO/STO ranges of B_so and B_phi | p. 8 | match | none found | medium |
| [62] Reagor and Butko, Nature Materials 4, 593 (2005); [63] Spinelli; [64] Santander-Syro | source of mu_STO = 1000 cm2/Vs and n_STO ranges | p. 10 | match (by title) | none found | medium |
| [60] Vurgaftman et al. (1998); [61] Dill et al. (2025) | basis of method (multi-carrier Hall fitting) | p. 9 | match | [61] has an erratum (doi:10.1063/5.0329983), not read | medium |
| [58] Lee and Ramakrishnan, RMP 57, 287 (1985) | theory basis for l_phi ~ T^-1/2 | p. 8 | matches | none found | medium |
| [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015) | source of the bulk lattice parameter 4.007 A (strain) | p. 3 | matches (doi:10.1016/j.matchemphys.2015.05.072) | none found | medium |
| [41] Oka et al.; [42] Coulter et al.; [35],[36] | comparison for Fermi-liquid coefficients and oxygen sensitivity | pp. 4-6 | match | none found | low |
| [65] Fujioka et al. | comparison: mobility in other 5d TMOs | p. 10 | matches | none found | low |

### Background references (low priority)

[1]-[27], [31], [32], [34]-[40], [44], [46]-[54]: background or benchmark data points for Fig. 5d. Records match for all that have a DOI. [39] (Abrikosov book), [40] (Landau 1956) and [44] (Kohler 1938) have no DOI in the paper's list; [44] exists in Crossref (doi:10.1002/andp.19384240124); [2] exists (physica status solidi (b) 233, 467). [31] (Ohtomo and Hwang) carries an erratum notice on its record (doi:10.1038/nature04773). None of these records carries a retraction or expression of concern. [18] was found under doi:10.1063/5.0151292 and [27] under doi:10.1088/1361-6633/aad6ab. [64] could not be fetched by the verification script at the first attempt (HTTP 429) and was matched by title in a second query.

### Citation form and placement

- Refs [28] and [37] are the same work, printed twice.
- p. 8: "[55-57]" is cited for the LAO/STO ranges "0.1 T < B_SO < 10 T and 0.05 T < B_phi < 2 T at 1.5 K"; the text gives no values from the individual papers.
- p. 10: "[14, 30, 31]" is cited for "an order of magnitude higher than ... LAO/STO"; none of the three is a mobility compilation for LAO/STO and none reports one.
- p. 8: "[30, 59]" is cited for "alpha_R = 1.0e-12 eV m reported for epitaxial films of the isostructural oxide SrNbO3": [30] is a SrTaO3 paper.
- p. 7: "[43]" is cited for MR values in "high-purity STA"; [43] concerns SrNbO3.
- No placeholder citations ("[ref]") and no citation without a list entry were found.

### Relevant work not cited

None named, other than the ones listed above as cited-but-misused; I did not search for further literature on STA/STO beyond what the paper cites.
