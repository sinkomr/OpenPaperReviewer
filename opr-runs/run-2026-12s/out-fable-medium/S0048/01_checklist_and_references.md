# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: chemical-vapour-transport growth, XRD, HAADF-STEM and EDS, SQUID magnetometry, temperature-dependent Raman spectroscopy with anharmonic and spin-phonon fits, four-probe resistance, two-probe photoconductivity, photoluminescence with a Huang-Rhys analysis, Cr L-edge XAS, and Raman spectroscopy of an exfoliated heterostructure. Ad hoc items were written for the four that carry the headline: temperature-dependent Raman fitting, Curie-Weiss analysis, the Huang-Rhys analysis of PL, and the heterostructure comparison. One further item covers transport.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 [C-011] | whole paper |
| P-2 | Is the analysis (fits, peak decomposition) described well enough to repeat? | C-AVAILABILITY 2 [C-012] | Eqs. 1-3; Figs. 2, 3, 5, 7, 8, S6 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 [C-010] | Table 1; T*; TN; S; 29 meV; peak shifts on p. 12 |
| P-4 | Are uncertainties carried into derived quantities (Δω, λ, S)? | C-UNCERTAINTY 2 [C-010] | Table 1; Fig. S6; Fig. 5f |
| P-5 | Is the calibration of each instrument described (Raman wavenumber axis during temperature runs, thermometry, magnetometer mass normalisation)? | C-UNCERTAINTY 3 [C-010] | Sec. 2; Figs. 1f, 2, 7 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | isolated In2Se3 (Figs. 7, 8); PS4 modes (Fig. 2) |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | Secs. 3B-3D, 4B, 5 |
| P-8 | Is each processing step between raw spectra and plotted values described (background, fitting model, number of peaks)? | C-PROCESSING 1 [C-010] | Raman and PL fits |
| P-9 | Are unprocessed data shown beside the processed values for the headline results? | C-PROCESSING 2 | Figs. S4, S10, S11 |
| P-10 | Do the features survive reasonable changes of processing, here of the baseline model and its fit range? | C-PROCESSING 3 | Figs. 2, 3, 7, 8, 5f |
| P-11 | For the tier-3 claims, does the evidence exclude ordinary explanations? | C-EVIDENCE 1 [C-013] | heterostructure claims |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-13 | Is each conclusion in the abstract and conclusion stated no more strongly than the result behind it? | C-EVIDENCE 3 | abstract; Sec. 6 |
| P-14 | Does any plotted or quoted value lie beyond an established limit without comment? | C-EVIDENCE 4 [C-013] | χ scale (Fig. 1f); linewidths against resolution; R(T) |
| P-15 | Are the same samples, values and temperatures given everywhere (TN, T*, mode frequencies)? | C-CONSISTENCY 1 | abstract; Figs. 1, 2, 4, 5, 8; Table S1 |
| P-16 | Can the derived numbers be recomputed from the values given (29 meV to cm⁻¹; λS² against Δω; OFF − ON)? | C-CONSISTENCY 2 | Table 1; Figs. S6, S7, 4b; p. 15 |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2, 3, S5, 7, 8 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 7, 8 (isolated against heterostructure) |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all measurements |
| P-20 | Are the analysis choices (fit range, which modes are shown as "selected", which temperatures) disclosed? | C-STATISTICS 3 | Figs. 2, 3; Table 1; Fig. S6 |
| P-21 | Is the scatter of the data in keeping with the stated error bars and resolution? | C-STATISTICS 4 [C-010] | Figs. 2a, 3, 8 |
| P-22 | Raman anharmonic baseline: is the Klemens-Balkanski form applied with the decay channel fixed by the mode frequency, are the fitted parameters and fit window reported, and is the baseline fixed before the anomaly is read off it? | ad hoc; benchmark [C-001], record confirmed but text not opened: unverified judgement | Eqs. 1, 2; Figs. 2, 3, 7, 8 |
| P-23 | Raman linewidths: are widths well above the instrumental resolution, or deconvolved from it, before their temperature dependence is interpreted? | ad hoc; benchmark [C-010] for stating instrument contributions; otherwise unverified judgement | Figs. 3, 8 |
| P-24 | Spin-phonon coupling above TN: is the spin origin of a phonon anomaly separated from a lattice (quasi-harmonic) origin, for example by lattice-parameter data, magnetic field or comparison with a spin correlation function? | ad hoc; benchmark [C-009], record confirmed but text not opened: unverified judgement; [C-004] abstract | Sec. 3B; Sec. 5 |
| P-25 | Curie-Weiss analysis: are the fit range, Curie constant, Weiss temperature and effective moment reported, and is the moment that of the ion? | ad hoc; unverified judgement (standard magnetometry practice; [C-002] abstract gives S = 3/2 for Cr³⁺ in CrPS4) | Fig. 1f; Fig. S3 |
| P-26 | Huang-Rhys factor: is S taken from a progression whose zero-phonon line and replicas are resolved and identified at every temperature, with one fitting model throughout? | ad hoc; benchmark [C-008], abstract read | Fig. 5; p. 10; p. 15 |
| P-27 | Transport: are sample geometry, contact configuration, resistivity and the instrument limits given, and is the temperature dependence that of the bulk material? | ad hoc; benchmark [C-002] | Fig. 4a; Fig. S7 |
| P-28 | Proximity effect: is the same In2Se3 flake compared on and off the magnet under the same conditions, with a non-magnetic control underlayer, and is the reference data set treated with the same baseline model? | ad hoc; unverified judgement | Sec. 4; Figs. 6-8 |

**Core-card items dropped.** C-CONTROLS 2 (randomisation and blinding) and C-STATISTICS 2 (effect sizes against significance thresholds): the paper has no group comparisons or significance tests to which they would apply; the related question of analysis choices is kept as P-20.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references for which a DOI or arXiv identifier could be established (the paper's list gives identifiers only for [59] and [60]).

| Ref | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [59] Baral et al., arXiv:2605.16541 | Main outside support for short-range magnetic correlations above TN | p. 15 | matches | none found | high |
| [29] Fąs et al., Adv. Opt. Mater. 13 (2025) | Source of the b-axis anomaly near 130 K that the structural interpretation rests on; lattice parameters | pp. 2, 4, 14 | matches (doi:10.1002/adom.202402948) | none found | high |
| [31] Kim et al., ACS Nano 16, 16385 (2022) | Assignment of the PL bands; fluorescence above 130 K | pp. 2, 10 | matches (doi:10.1021/acsnano.2c05600) | none found | high |
| [45] Balkanski et al., PRB 28, 1928 (1983) | Basis of the anharmonic fit | p. 5 | matches (doi:10.1103/PhysRevB.28.1928) | none found | high |
| [30] Budniak et al., Small 16, 1905924 (2020) | Band-gap slope change at 120-140 K; "similar enhancement of S" | pp. 2, 15 | matches (doi:10.1002/smll.201905924) | none found | medium |
| [28] Pandey et al., ACS Appl. Mater. Interfaces 18, 19797 (2026) | Mode assignments (Table S1); spin-phonon coupling at TN | pp. 2, 5, 19 | matches (doi:10.1021/acsami.5c25896) | none found | medium |
| [52] Pei et al., J. Appl. Phys. 119, 043902 (2016) | Semiconducting resistance | p. 9 | matches (doi:10.1063/1.4940948) | none found | medium |
| [57] Zhang, J. Semicond. 40, 091102 (2019) | Franck-Condon relation for S | p. 10 | matches (doi:10.1088/1674-4926/40/9/091102) | none found | medium |
| [47]-[51] (Ghosh 2021; Granado 1999; Lockwood 1988; Hung 2010; Araújo 2020) | Spin-phonon model, Eq. 3 | pp. 5-6 | [48] matches (doi:10.1103/PhysRevB.60.11879); others not checked | none found for [48] | medium |
| [24] Peng et al., Adv. Mater. 32, 2001200 (2020) | TN and magnetic structure | pp. 2, 5 | not checked (no identifier in the list) | — | low |
| [60] Buccoliero et al., arXiv:2602.16083 | XAS line-shape mechanisms | p. 15 | mismatch: title cited as "Ligand-mediated magnetoelectronic coupling across metamagnetic transitions in CrPS₄"; the arXiv record (v2) is titled "Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4" | none found | low |
| [58] Jangra et al., ACS Appl. Mater. Interfaces 17, 22903 (2025) | In2Se3 mode assignment | p. 11 | not checked | — | low |

Background, low priority: [1]-[23], [25]-[27], [32]-[44], [46], [53]-[56], [61], [62]. [41] was checked and matches (doi:10.1021/acs.jpcc.0c09938) [C-015]; the others carry no DOI or arXiv identifier in the list and were not checked.

**Incomplete or placeholder citations.**

- p. 5: the sentence "…are presented in Figures 2 and 3, respectively. [45,46] and the remaining Raman mode frequencies…" leaves "[45,46]" detached from any statement.
- p. 6: "[50]" follows the definition of φ(T) as a bare tag.
- Several entries lack page or article numbers ([3], [14], [16], [17], [19], [21], [25], [26], [29], [32]-[35], [45]-[48], [51], [55], [57]); [44] has no title.
- Reference numbers are missing from most entries of the printed list (only 1, 27 and 53 are numbered), so the mapping of citation numbers to entries was made by counting.

**Relevant work not cited.** None is named: no specific uncited source was opened in this run.
