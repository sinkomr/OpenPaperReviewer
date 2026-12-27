# Phase 1: Checklist and reference triage

## Part A: Checklist

Mode: standard review; no user concerns, so no `user` items.

### Core cards (all seven cards of `references/checklists/INDEX.md`)

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main result available and where? | C-AVAILABILITY 1 | whole paper; data from [15] |
| P-2 | Is the analysis described well enough to rewrite, or is code available? | C-AVAILABILITY 2 | simulation, acceptance rule, interpolation (p. 2 to 3, App. C) |
| P-3 | Does each headline quantity carry an uncertainty and a stated basis? | C-UNCERTAINTY 1 | region extents; 3 to 4 eÅ; sensor shift of 200 µV |
| P-4 | Are uncertainties, including model assumptions, carried through to the derived region? | C-UNCERTAINTY 2 | App. B; acceptance rule |
| P-5 | Is the calibration (α_P, lever arms) described and its role in the result clear? | C-UNCERTAINTY 3 | p. 3; [15] |
| P-6 | Is there a control or null in which the method should fail or give a known answer? | C-CONTROLS 1 | Fig. 3, 7 (synthetic); no real known-location test |
| P-7 | Was the analysis fixed before the results were seen (grid, tolerances, orientations)? | C-CONTROLS 2 | p. 2 to 3 |
| P-8 | Is each ordinary alternative for "TLF in the ALD oxide" and "charge trap excluded" tested? | C-CONTROLS 3 | Results p. 4; App. A |
| P-9 | Is each step from raw experimental data to the compared quantity described? | C-PROCESSING 1 | p. 3; [15] |
| P-10 | Is the unprocessed data shown or available for the headline observables? | C-PROCESSING 2 | [15] data statement |
| P-11 | Does the localization survive reasonable changes of the processing and acceptance choices (grid, interval rule)? | C-PROCESSING 3 | p. 3, Fig. 8 |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | 1 nm and 4 nm localization; material identification |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Is each abstract and conclusion sentence traceable to a result, no more strongly worded? | C-EVIDENCE 3 | abstract; conclusion |
| P-15 | Does any value lie beyond established limits or published ranges, and is it discussed? | C-EVIDENCE 4 | 3 to 4 eÅ dipole versus [18]; lever arm sizes |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | region extents, dipole sizes, occupations, labels |
| P-17 | Can the quoted numbers be recomputed from the stated inputs? | C-CONSISTENCY 2 | extents; 2.4 mV versus 200 µV; Δμ from α_P |
| P-18 | Does each figure show what the text says it shows, with readable axes? | C-CONSISTENCY 3 | Fig. 2 to 8 |
| P-19 | Is the sample size and unit of replication stated? | C-STATISTICS 1 | one TLF in one device |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | overlap rule; 20 µV threshold |
| P-21 | Are analysis choices disclosed (what was explored, how examples were chosen)? | C-STATISTICS 3 | synthetic fluctuators chosen for Fig. 3, 7 |

Dropped: C-CONSISTENCY 4 (separate measurements, separate data) because no experimental traces are shown in this paper; C-STATISTICS 4 (scatter that fits the measurement) because no scattered data are shown. P-7 is retained although blinding and randomization do not apply, because the pre-fixing of grid and acceptance rule does.

### Ad hoc items (techniques that matter to the headline)

Techniques the paper uses: (a) self-consistent Schrödinger-Poisson electrostatic device simulation as the forward model; (b) inverse localization by intersecting acceptance sets from six observables, with synthetic-data validation; (c) detuning lever arms from telegraph-noise lifetimes by detailed balance (taken from [15]); (d) charge sensing by a Coulomb-blockade sensor dot (taken from [15]). Items were written for (a), (b) and (c).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-22 | Is the forward model checked against a measured quantity of the same device (for example the simulated sensor plunger lever arm against the measured α_P = 0.053 eV/V) and is numerical convergence shown for the quantity actually used? Benchmark: Oberkampf and Trucano, Verification and validation in computational fluid dynamics, Prog. Aerosp. Sci. 38, 209 (2002), doi:10.1016/S0376-0421(02)00005-2 | ad hoc | Simulation Framework; App. B, C |
| P-23 | Do the uncertainties include model-form discrepancy (geometry, material parameters, the point-charge idealisation) and not only parameter and mesh error? Benchmark: Kennedy and O'Hagan, Bayesian calibration of computer models, J. R. Stat. Soc. B 63, 425 (2001), doi:10.1111/1467-9868.00294 | ad hoc | App. B |
| P-24 | Is the synthetic-data validation free of an "inverse crime" (data made with a different model or mesh than the one used to invert), and does it show the true location inside the returned region at the experimental noise level? Benchmark: Wirgin, The inverse crime, arXiv:math-ph/0401050 (2004) | ad hoc | Fig. 3, 7; App. D |
| P-25 | Is the acceptance region defined with a stated coverage (joint distribution or a multiple-comparison treatment), or only by interval overlap? Benchmark: JCGM 101:2008, Evaluation of measurement data, Supplement 1 to the GUM, doi:10.59161/JCGM101-2008 | ad hoc | p. 3 acceptance rule |
| P-26 | Are the detuning lever arms and their confidence intervals conditional on a thermal or heating model, and is that carried into the comparison? Benchmark: the source paper [15] (read in Phase 4) | ad hoc | p. 3; [15] |

Benchmarks for P-22 to P-25 are opened in Phase 7; any that cannot be opened stay on the list as unverified judgement.

## Part B: Reference triage

Record checks come from `scripts/verify_citations.py` run once on the DOI list (results below). Citation numbers are the paper's.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Ye et al., PRB 110, 235305 (2024) | source of every experimental input (six datasets); basis of the method; the device | Intro p. 2; Simulation p. 2 to 3; App. A | matches | none found | high |
| [18] Hung et al., PR Applied 17, 034025 (2022) | benchmark for the dipole range 1 to 10 Å | p. 2 | matches | none found | medium |
| [16] Kępa et al., APL 123, 034005 (2023) | basis of the monopole treatment; comparator for chemical-potential-based attempts | p. 2 | matches (DOI 10.1063/5.0151029; article number 034005 confirmed on Crossref) | none found | medium |
| [17] Sarabi et al., PRL 116, 167002 (2016) | basis of the monopole treatment | p. 2 | matches | none found | medium |
| [3] Rojas-Arias et al., PRL 136, 027001 (2026) | comparison: noise-correlation localization depends on assumptions | Intro p. 1 to 2 | matches (DOI 10.1103/glp5-bb5b) | none found | medium |
| [14] Asaad et al., Nature 579, 205 (2020) | comparison: electrostatic triangulation of donors | p. 1 | matches | none found | medium |
| [2] Connors et al., PRB 100, 165305 (2019) | one of several supports: noise versus gate dielectric thickness, and TLF dominance | p. 1, p. 3 | matches | an Erratum exists (PRB 102, 039902 (2020)), found on Crossref | medium |

Background, low priority: [1], [4] to [13], matched on one line: [1], [4], [5], [6], [7], [8], [10], [11], [13] match their DOI records; [9] matches but has an Author Correction (doi:10.1038/s41467-023-37548-z); [6] has an Erratum (PRB 92, 239905); [12] (IEDM 2003 proceedings, no DOI) not checked. [8] and [9] and [2] were also opened in Phase 3 for the statements they support.

References [19] to [36] are listed but not cited in the text; no record check was made (see below).

Incomplete or placeholder citations: none in the text. Bibliography problem: references [19] to [36] have no citation anywhere in the provided text (the text cites only [1] to [18]); this may point to text missing from the PDF, for example a discussion of oxide TLS, uncertainty guidance (JCGM [35], Kacker [36]) or Stopa [34] (the simulation basis).

Relevant uncited work: none named with enough confidence to list.

Reading list for Phase 4 is fixed at the end of Phase 2.
