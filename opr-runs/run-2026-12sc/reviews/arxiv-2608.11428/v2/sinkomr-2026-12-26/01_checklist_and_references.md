# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: four-probe transport (steady and pulsed field), RF transmission susceptibility, DAC synthesis with XRD phase identification, and DFT / SSCHA / Migdal-Eliashberg / SCDFT calculations. Ad hoc items were written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described well enough to repeat? | C-AVAILABILITY | data statement, theory |
| P-2 | Do Tc, widths, Bc2 and fit values carry uncertainties and stated criteria? | C-UNCERTAINTY | Figs. 1, 2; Table 2 |
| P-3 | Are pressure and thermometry calibrations stated and carried into the values? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which the effect should be absent (empty-cell or normal-metal RF run, Y sample without Pd/Al)? | C-CONTROLS | Sections II, III |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Sections II, III, V |
| P-6 | Are processing steps (phase correction, criteria, fits) described and robust? | C-PROCESSING | Figs. 1, S4 |
| P-7 | Is the evidence proportionate, with independent lines, and conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do samples, values and units agree across abstract, text, figures, tables, SI and listing? | C-CONSISTENCY | whole paper |
| P-9 | Can the quoted derived numbers be recomputed from the paper's inputs? | C-CONSISTENCY | pp. 5, 10, 12 |
| P-10 | Do the figures show what the text says they show? | C-CONSISTENCY | all figures |
| P-11 | How many independent loadings support each result, and how were shown data chosen? | C-STATISTICS | DACs Y1-Y7 |
| P-12 | Is the phase of each measured sample identified by diffraction, not by Tc alone? Benchmark: Kong et al. 2021 [3], who identify YH9 and YH6 by XRD. | ad hoc (DAC synthesis) | Y1, Y2, Y4, Y5, Y7 |
| P-13 | Is Bc2(T) reported with a stated criterion and compared with prior Bc2 data for the same phase, and is WHH orbital Bc2(0) consistent with the slope? Benchmark: Troyan et al. 2021 [4], which reports dBc2/dT and Bc2(0) for YH6. | ad hoc (magnetotransport) | Fig. 1 |
| P-14 | Does the RF/AC signal distinguish screening by a superconductor from a change of normal-state conductivity or a background step? Benchmark: unverified judgement (a skin-depth estimate). | ad hoc (RF susceptibility) | Fig. 2, S14, S15 |
| P-15 | Is each change in predicted Tc separated into its causes (anharmonicity, μ*, bandwidth), and is the method's accuracy checked on the measured phases? Benchmark: Ding et al. 2025 [61] on the Coulomb pseudopotential for YH6 and YH9. | ad hoc (ab initio Tc) | Table 2 |

No core card was dropped.

## Part B: Reference triage

Record check: `verify_citations.py` was run on the 72 main-list references that carry a DOI or arXiv identifier; all 72 records match. Not checked (no identifier): [17] (printed as blank "Semenok, D. V. et al. (2025)", as is SI reference [11]), [16] thesis, [23], [31], [42], [67].

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Kong 2021 | prior Tc of YH9/YH6, benchmark | intro, p. 5 | matches | none found | high |
| [4] Troyan 2021 | prior YH6 Tc and Bc2; source of Table 1 context | intro | matches | none found | high |
| [13] Semenok 2021 (La,Y)H10 | support for Section V | p. 12 | matches | none found | medium |
| [16] thesis | sole source of Eqs. 3a, 4a prefactors | p. 5 | not checked | - | high |
| [1] Liu 2017, [2] Heil 2019 | predicted YH10 Tc that the paper revises; "anharmonic effects modest" | intro, p. 9 | matches | none found | high |
| [32] Sadakov 2023 | Gi = (3-7)·10⁻³ | p. 4 | matches | none found | medium |
| [49] Snider 2021 | claim contradicted by Pd experiments | p. 7 | matches | retracted (the paper says so) | medium |
| [52] Semenok 2025 | λ limit 3.69; ξ criterion | p. 9, S5 | matches | none found | high |
| [55] Chen 2023 La-Al-H | Al suppression | p. 9 | matches | none found | high |
| [61] Ding 2025 | anharmonicity and μ* in YH6/YH9 | p. 9 | matches | none found | medium |
| [76] Yang 2026 (Y,Ce)H10 | numbers for the YH10 consistency estimate | p. 12 | matches | none found | high |

Background, low priority (records match): [5]-[10], [12], [14], [15], [18]-[22], [24]-[30], [33]-[41], [43]-[48], [50], [51], [53], [54], [56]-[60], [62]-[66], [68]-[75], [77]-[79]. Records with notices: [36] has corrections and an addendum, [43] a correction; no claim leans on the corrected content. [5] and [6] are the preprint and journal versions of one work.

### Incomplete citations
- [17] and SI reference [11] are blank entries; [17] is cited for the RF method in La-Ce-H (p. 6).
- [16] is a thesis with no link; [42] and [67] lack identifiers or venue.

### Relevant work not used
None named beyond the above. Troyan et al. [4] is cited, but its measured YH6 slope (about -1 T/K) is not set against the new one.
