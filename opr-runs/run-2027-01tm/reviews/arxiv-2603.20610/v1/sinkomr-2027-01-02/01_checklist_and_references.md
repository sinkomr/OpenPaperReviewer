# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: powder neutron diffraction with Rietveld refinement; Hall transport on a polycrystal with an AHE/THE decomposition; DFT + Wannier calculations of Weyl nodes and AHC. Ad hoc items were written for all three. Magnetometry is covered by the core cards.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and code behind the main results available? | C-AVAILABILITY | Secs. 5, 6 |
| P-2 | Do quoted quantities carry uncertainties, and are they carried into derived ones? | C-UNCERTAINTY | Tables 1, 2; Secs. 2.4, 3 |
| P-3 | Is there a control in which each claimed effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | THE, Weyl transition |
| P-4 | Are fits, subtraction and symmetrisation described with parameters, and robust to choices? | C-PROCESSING | Figs. 3, 8; Suppl. Fig. 5 |
| P-5 | Is each claim's evidence in proportion, with independent lines of support? | C-EVIDENCE | headline claims |
| P-6 | Do text, tables, figures and supplement agree, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Is the number of independent samples stated for each result? | C-STATISTICS | Sec. 4 |
| P-8 | Are magnetic models that powder data cannot separate identified? | ad hoc (neutron); no external benchmark, own derivation, so unverified judgement | Secs. 2.1, 2.2 |
| P-9 | Does the refined net moment agree with magnetometry on the same material? | ad hoc (neutron); logic | Sec. 2.4 |
| P-10 | Are heterogeneous or two-component AHE and other AHE terms excluded before a residual is called topological? | ad hoc (Hall); C-004, C-005 | Sec. 2.4, 3.2 |
| P-11 | Are AHC convergence (k mesh), Fermi-level sensitivity and comparison with earlier calculations reported? | ad hoc (DFT); C-001 for the comparison | Figs. 5, 6 |
| P-12 | Are Weyl nodes listed with position, energy, chirality and type, enough to support statements about their number and type? | ad hoc (DFT); C-002 as an example of such a table | Fig. 6 |

No core card was dropped. C-CONTROLS item 2 (blinding) does not apply to these measurements.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on identifiers the review supplied (the reference list gives none). No correction or retraction was reported on any record. Three identifiers first supplied by the review were wrong and were replaced after a title search; the paper's entries themselves matched.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [29] Zhang 2017 | comparison for DFT bands and AHC | pp. 6, 8, 12, 13 | matches | high |
| [25] Liu 2017 | prior AHE/THE in Mn3Ga; basis of the R0, S_A fit | pp. 3, 11 | matches | high |
| [23] Boeije 2017 | previous structure and magnetic model | pp. 3, 5, 7, 14 | matches | high |
| [24] Song 2021 | prior T_N2, THE, distortion | pp. 3, 7 | matches | medium |
| [22] Niida 1983 | prior orthorhombic distortion | pp. 3, 7 | matches | medium |
| [21] Kren 1970 | prior magnetic order, T_N1 | p. 3 | matches | medium |
| [40] Gerber 2018, [41] Kimbell 2022 | cited for THE "hallmark" | pp. 11, 13, 14 | matches | high |
| [37] Ali 2014, [38] Huang 2015, [36] Takiguchi 2020 | linear MR typical of Weyl semimetals | p. 10 | matches | medium |
| [7] Nakatsuji 2015 | AHE in Mn3Sn; SOC annihilation of Weyl nodes | pp. 3, 13 | matches | medium |
| [17] Yang 2017 | Weyl nodes in Mn3Sn/Ge | pp. 3, 15 | matches | medium |
| [15] Nayak 2016 | AHE in Mn3Ge | pp. 3, 13 | matches | medium |
| [45] Li 2023 | canting-induced Berry curvature | pp. 13, 14 | matches | medium |
| [48] Soluyanov 2015 | definition of type-II | p. 15 | matches | medium |
| [11] Lee 2021, [13] Du 2022 | examples of non-Weyl to Weyl transitions | p. 2 | matches | medium |

Background (low priority, not checked unless listed above): [1–6], [8–10], [12], [14], [16], [18–20], [26–28], [30–35], [39], [42–44], [46], [47], [49–74].

**Placeholder citations:** none found.

**Relevant uncited work:** none named.
