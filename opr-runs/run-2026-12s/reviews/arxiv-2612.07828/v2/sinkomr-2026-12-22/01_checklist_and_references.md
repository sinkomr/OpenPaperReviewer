# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) transverse thermoelectric (Nernst) transport with in-plane field or magnetization; (ii) SQUID magnetometry; (iii) XRD orientation; (iv) symmetry analysis. Ad hoc items are written for (i) and (iv).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | SI II |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | 4.5 nV/K, 0.017 µV/K |
| P-4 | Are uncertainties (geometry, ∇T, fit model) propagated? | C-UNCERTAINTY 2 | S values |
| P-5 | Are thermometry and geometry calibration described? | C-UNCERTAINTY 3 | p. 2 |
| P-6 | Is there a comparison where the effect should be absent, shown absent? | C-CONTROLS 1 | Co S1; LCMO |
| P-7 | Are blinding or pre-set analysis choices stated? | C-CONTROLS 2 | analysis |
| P-8 | Is each ordinary alternative excluded by a measurement? | C-CONTROLS 3 | SI III, IV |
| P-9 | Is every processing step described? | C-PROCESSING 1 | SI II |
| P-10 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2–4 |
| P-11 | Do results survive reasonable processing choices (fit window, model)? | C-PROCESSING 3 | SI II |
| P-12 | Is evidence proportionate to the claims? | C-EVIDENCE 1 | abstract |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | both platforms |
| P-14 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Is any value beyond established limits without comment? | C-EVIDENCE 4 | magnitudes |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | S6 estimate, ratios |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4, S |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. S4–S6 |
| P-20 | Are sample numbers stated? | C-STATISTICS 1 | films, crystals |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | S values |
| P-22 | Are data selection and fit choices disclosed? | C-STATISTICS 3 | fit window |
| P-23 | Does scatter match the quoted uncertainties? | C-STATISTICS 4 | Figs. 2d, S5c |
| P-24 | Is a field-even background separated by antisymmetrization, and is the same processing applied to signal and null samples? | ad hoc; unverified judgement | Fig. 4c vs 4f |
| P-25 | Is the out-of-plane temperature gradient ruled out as a source (it gives a conventional ANE from in-plane M)? | ad hoc; Kikkawa et al., PRB 88, 214403 (2013) | SI III, IV |
| P-26 | Is the ordinary (field-linear or nonlinear) Nernst background separated from the magnetization-linear part by a test, not by assumption? | ad hoc; unverified judgement | SI II |
| P-27 | Is the film's crystal symmetry (domains, orientation) established for the measured conversion plane? | ad hoc; Neumann's principle as in Kurumaji, Phys. Rev. Research 5, 023138 (2023) | LCMO |
| P-28 | Do the stated symmetry conditions give both necessary and sufficient conditions, including all point groups claimed? | ad hoc; same benchmark as P-27 | End Matter |

No core-card item was dropped; P-7 (blinding) is of little weight for transport measurements.

## Part B: Reference triage

Record checks were run with the verification script on the references that could be given a DOI or arXiv identifier (results in Phase 7 citations table).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [17] Grimmer 1993, [18] Kurumaji 2023 | theoretical basis of in-plane transverse effects | p. 1 | medium |
| [23] Peng et al. (octupole IPAHE) | comparison | p. 1, p. 5 | low |
| [29]–[32] skew-scattering and altermagnet papers | cited for anisotropy tensor mechanisms | p. 1 | medium |
| [34] Chen et al. APL 2013 | cited after "cutting plane"; SI: hard-axis saturation field | p. 2, SI II | medium |
| [40] Dai et al. (arXiv 2026) | sole support that out-of-plane is a hard axis | p. 3, SI II | high |
| [47] Szmaja 2000 | basis for no remanence in bulk Co | p. 3 | medium |
| [48] Liu et al. PRX 2025 | theoretical basis of antisymmetric part and octupole | p. 5 | medium |
| [49] Yoneda et al. arXiv:2608.14060 | related observation, novelty | p. 5 | high |
| [S5] Weischenberg et al. 2013 | source of Q values for the estimate | SI V | high |
| [41], [42] | ∇T_z artefact | p. 3 | medium |
| [44]–[46] | Mott relation | p. 3 | low |

Background, low priority, record not individually noted: [1]–[16], [19]–[22], [24]–[28], [33], [35]–[39], [43].

**Incomplete citations.** [23] "arXiv (2024)", [40] and [S4] "arXiv (2026)" have no identifier; [33], [20], [19], [24], [18] lack article or page numbers. [35], [36] lack years.

**Relevant work not cited.** Checked by search in Phases 3 and 4 (claim F-01).
