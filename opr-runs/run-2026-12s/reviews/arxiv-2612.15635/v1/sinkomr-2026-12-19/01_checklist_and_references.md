# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven in `references/checklists/INDEX.md` apply (the paper reports measured and derived quantities and shows processed data). No user concerns (standard review, automated run).

Techniques the paper uses: (1) dual-gate transport and n–D conversion; (2) differential-resistance I–V measurement with current bias and lock-in; (3) Ambegaokar–Halperin (AH) fitting of I–V curves to extract I_c, R_N and an effective temperature; (4) Josephson interferometry (Fraunhofer patterns, lobe merging, 0–π transitions); (5) Dynes–Fulton inversion of an interference pattern to a current density; (6) quasiclassical (Eilenberger) Josephson model with isospin self-energy; (7) self-consistent Hartree–Fock for BLG order parameters. Ad hoc items were written for (3), (4), (5), (6) and (7), because the headline claims rest on them. (1) and (2) are routine and are covered by the core uncertainty and processing cards.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–4 and S2–S7 available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 7 |
| P-2 | Is the analysis (AH fit, lobe-sign assignment, Dynes–Fulton inversion, SCHF) described precisely enough, or is code available? | C-AVAILABILITY 2 | Main p. 2, 6; SI pp. 10, 12–15 |
| P-3 | Does each reported quantity (I_c, R_N, T_eff, n, D, Q, J(y)) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Figs. 1e–f, 2, 4c; SI p. 10 |
| P-4 | Are uncertainties carried into derived quantities (T_eff from fits, I_c from R, J(y) from I_c, n and D from capacitances)? | C-UNCERTAINTY 2 | SI pp. 9–10, 12–13 |
| P-5 | Is the calibration of the n, D axes, the thermometry and the current/lock-in scale described? | C-UNCERTAINTY 3 | SI pp. 9–10 |
| P-6 | Is there a comparison in which the claimed effect should be absent (second device, symmetric phase, different D, B-field sweep direction), and does it show the effect absent? | C-CONTROLS 1 | Figs. 2, 4; SI Figs. S3–S6 |
| P-7 | For each interpretation (π phase, TRSB, valley content, edge currents), is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | pp. 4–6; SI p. 12 |
| P-8 | Is each step between raw data and plotted result described (AH extraction, median subtraction and normalization, lobe signs, inversion)? | C-PROCESSING 1 | Figs. 1e–f, 4a, 4c; SI pp. 10, 12 |
| P-9 | Is the unprocessed data shown next to the processed version for the headline results? | C-PROCESSING 2 | Figs. 4a vs 4d; S7 |
| P-10 | Do the features claimed survive reasonable changes in the processing (sign placement, normalization, field window)? | C-PROCESSING 3 | Fig. 4a,c; S7 |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude the ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim was registered; applied to the tier-2 headline claims H-3 to H-9 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | pp. 4–6 |
| P-13 | Does each conclusion in the abstract and the last section correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 6 |
| P-14 | Does any plotted or quoted value lie beyond an established limit (e.g. I_cR_N against Δ/e or E_T/e)? | C-EVIDENCE 4 | Figs. 1, 2; SI p. 13 |
| P-15 | Are the same samples, geometry and numbers used in every section (W, W′, L, temperature, phase labels)? | C-CONSISTENCY 1 | pp. 1–4, 13–14; SI p. 10 |
| P-16 | Can the numbers be recomputed (flux period against geometry, QW at the transition, I_cR_N, E_J/k_BT)? | C-CONSISTENCY 2 | Figs. 2, 4; SI pp. 10, 13–14 |
| P-17 | Does each figure show what the text says, with labelled axes, units and ranges? | C-CONSISTENCY 3 | Figs. 1e, 2c, 4a,d |
| P-18 | Are panels presented as separate measurements different data (Fig. 4d against Fig. 4a; S3, S4 patterns against Figs. 2d–f, 4b)? | C-CONSISTENCY 4 | Figs. 2, 4, S3–S7 |
| P-19 | Is the number of independent devices, cooldowns and sweeps stated, and does the unit of replication support the claim? | C-STATISTICS 1 | whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties (lobe positions, π window width, peak positions in J(y)) and not only on visual features? | C-STATISTICS 2 | Figs. 2c, 4a,c |
| P-21 | Are the choices of which patterns and densities to show disclosed? | C-STATISTICS 3 | Figs. 2d–f, 4b; S3–S7 |
| P-22 | Is the scatter what the stated lock-in noise should give (Figs. 4a,d, S2 fits)? | C-STATISTICS 4 | Figs. 4a,d; S2 |

Dropped as not applicable: C-CONTROLS 2 (randomization and blinding), which does not apply to a single-device transport measurement; C-STATISTICS 3's "stopping rule" part. The rest of C-STATISTICS 3 is kept as P-21.

### Ad hoc items

| Item | Technique | Question | Benchmark source | Where it applies |
|---|---|---|---|---|
| P-23 | AH fitting | Is the AH model valid in the regime used (small I_c ≈ E_J of order k_BT, finite ac excitation, environment), and are I_c and T_eff separately determined? | Ambegaokar and Halperin, PRL 22, 1364 (1969) [ref 56] | pp. 2; SI p. 10; Fig. S2 |
| P-24 | Interferometry | Is a 0–π assignment made from a phase-sensitive measurement, or from node structure alone, and is the pattern compared with the device geometry (period, lobe widths, flux focusing)? | Golubov, Kupriyanov and Il'ichev, Rev. Mod. Phys. 76, 411 (2004) [ref 62] (unverified judgement if its content cannot be opened) | pp. 3–5; Figs. 2, 4 |
| P-25 | Interferometry | Is the missing-centre-lobe signature separated from non-uniform current, domains or edge transport that give the same pattern? | Hart et al., Nat. Phys. 10, 638 (2014) [ref 37]; Baxevanis et al., PRB 91, 041409 (2015) [ref 64] | pp. 4–6; SI p. 12 |
| P-26 | Dynes–Fulton inversion | Are its assumptions (real symmetric J(y), sign alternation, 1D normal trajectories, resolution set by the field window) stated and tested on the data? | Dynes and Fulton, PRB 3, 3015 (1971) [ref 65]; Hart et al. 2014 [ref 37] | Fig. 4c; SI pp. 12–13 |
| P-27 | Quasiclassical model | Does the model's Q (from the Fermi-surface mismatch) predict the density at which the 0–π transition occurs and the width of the π window, with the device's W? | Hart et al., Nat. Phys. 13, 87 (2017) [ref 36] | Fig. 2b; SI pp. 13–14 |
| P-28 | Hartree–Fock | Are the candidate orders compared by energy and Fermi-surface geometry at the experimental (n, D), and is the exclusion of other orders (e.g. other IVC or spin-canted states) made in the model? | Koh et al., PRB 110, 245118 (2024) [ref 55] | p. 5; Fig. 3; SI pp. 14–15 |

## Part B: Reference triage

Record checks: for 71 of the 73 main-text references that have a journal record, the journal, volume, page and year were looked up in Crossref with the first author (Phase 1 lookup; details in `07_verification.md`). Two are books or have no DOI-bearing record (Ref. 10 Vollhardt, a book; Ref. 30 Buzdin et al., JETP Lett. 35, 178 (1982)). Titles are not given in the paper's reference list, so title comparison is not possible. Crossref returned a record that matched author, journal, volume and page for every other reference after two wrong first matches (Refs. 54 and 66) were replaced by a title search. For arXiv-listed works, arXiv records were checked where the work was opened (Phase 4).

### High priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [45] Zhou et al., Science 375, 774 (2022) | basis of the phase labels and Fermi-surface structure (IF, PIP1, PIP2); source of "PIP2 is spin-polarized"; one of two sources for "subtle transitions previously observed" | pp. 1–2, 4, 6; SI p. 11 | matches (doi:10.1126/science.abm8386) | none found | high |
| [55] Koh et al., PRB 110, 245118 (2024) | source of the SP-IVC candidate for PIP1 and of the SCHF method | p. 2; SI pp. 14, 15 | matches (doi:10.1103/physrevb.110.245118; arXiv:2407.09612) | none found | high |
| [36] Hart et al., Nat. Phys. 13, 87 (2017) | basis of the interference-pattern calculation ("as was done for the case of a single-valley ferromagnet in Ref. 36") | p. 4 | matches (doi:10.1038/nphys3877; arXiv:1509.02940) | none found | high |
| [56] Ambegaokar and Halperin, PRL 22, 1364 (1969) | basis of the I_c, R_N and T_eff extraction | pp. 2; SI p. 10 | matches | none found | high |
| [65] Dynes and Fulton, PRB 3, 3015 (1971) | basis of the J(y) reconstruction | p. 6; SI p. 12 | matches | none found | high |
| [37] Hart et al., Nat. Phys. 10, 638 (2014); [64] Baxevanis et al., PRB 91, 041409 (2015); [66] Allen et al., Nat. Phys. 12, 128 (2016) | cited with [65] for edge transport and the inversion | p. 6 | match (Ref. 66 by title search: doi:10.1038/nphys3534) | none found | high for [37] (sole support for the edge-transport reading along with [64]); medium for [64], [66] |
| [72] Xie et al., PRL 131, 146601 (2023) | theoretical basis of the topological-junction claim | p. 6 | matches | none found | high |
| [63] Zhang et al., Nature 613, 268 (2023) | one of two sources for "subtle transitions … previously observed in transport studies" | p. 6 | matches (doi:10.1038/s41586-022-05446-x) | none found | medium |

### Medium priority

[46] de la Barrera et al. (BLG phase transitions; supports the phase structure; matches), [62] Golubov et al. (0–π and current–phase relation; matches), [28] Buzdin RMP and [30–35] (SFS 0–π transitions; match, Ref. 30 not checked), [44] Anderson (disorder and pairing; matches, doi:10.1016/0022-3697(59)90036-8), [73] Thomson et al. and [47, 67, 68] (graphene platform and topological context; match).

### Background, low priority (record only)

[1–9, 11–27, 29, 31–35, 38–43, 48–54, 57–61, 69–71]: records match as cited (author, journal, volume, page, year). [10] is a book and [30] is a 1982 Russian-journal article; both not checked. No reference carries a correction or retraction notice in its Crossref record (the record lookup in Phase 7 re-checks this). Ref. 54 (Díez-Mérida et al., Nat. Commun. 14, 2396) was first matched to a wrong record by the page-number search and then to the right one by title (doi:10.1038/s41467-023-38005-7).

### Incomplete or placeholder citations

- SI Ref. [7]: "N. R. Poniatowski, Z. Yan, N. Auerbach, Y. Zhang, and A. Yacoby, (unpublished), arXiv:XXX.XXXX" (SI p. 15). The theory "fully developed in Ref. 7" (SI p. 13) is not available. This is a placeholder.
- SI p. 12 refers to "Fig. 3c of the main text" for the Dynes–Fulton result; the figure is Fig. 4c.
- SI p. 13 writes "S-IVC" for the state the main text calls SP-IVC.
- Main-text reference numbers [1]–[73] all have an entry; SI numbering restarts at [1].

### Relevant work not cited

None that I can name and verify in this run. The review does not add uncited sources.

Reading list for Phase 4 is fixed in `02_claims_registry.md`.
