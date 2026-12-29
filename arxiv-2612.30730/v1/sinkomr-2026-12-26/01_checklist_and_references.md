# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped). Techniques: magnetometry, STM/STS, Raman, time-resolved reflectivity, DFT, homogeneous CDW-SC competition model. Ad hoc items written for magnetometry, time-resolved reflectivity and STM.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to redo? | C-AVAILABILITY | Data statement, SI |
| P-2 | Do headline values carry uncertainties and calibrations, carried through to derived values? | C-UNCERTAINTY | Tc, x, gaps, frequencies, T* |
| P-3 | Is there a control (pristine crystal) in which the effect is absent? | C-CONTROLS | Secs. 2.1-2.5 |
| P-4 | Were expectations guarded against (blind or pre-set choices)? | C-CONTROLS | STM defect selection, fits |
| P-5 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS | Sec. 2.7 |
| P-6 | Is every processing step described? | C-PROCESSING | Figs. 2c, 4, 5 |
| P-7 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 2, 4, 5 |
| P-8 | Do features survive processing choices? | C-PROCESSING | Fig. 2c, Fig. 4, Fig. 5 |
| P-9 | Is the evidence proportionate, with independent lines, and are conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. 3 |
| P-10 | Does any value exceed an established limit without account? | C-EVIDENCE | 4πχ beyond -1 |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | All sections |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | BCS Tc, ratios, Eq. (1) |
| P-13 | Do figures show what the text says, as separate data where separate? | C-CONSISTENCY | Figs. 1, 5 |
| P-14 | Are independent sample numbers stated, and effect sizes with uncertainties? | C-STATISTICS | All measurements |
| P-15 | Is scatter consistent with stated errors, and are analysis choices disclosed? | C-STATISTICS | Figs. 4, 5 |
| P-16 | Is the diamagnetic signal corrected for demagnetization before it is compared with perfect screening? Benchmark: Prozorov and Kogan 2018 [C-020] | ad hoc (magnetometry) | Fig. 1e |
| P-17 | Are pump-probe comparisons between samples made with matched probe polarization, fluence and analysis? Benchmark: Yue et al. 2023, which reports polarization-dependent amplitude-mode response [C-002] | ad hoc (time-resolved) | Fig. 5d |
| P-18 | Is amplitude-mode temperature dependence analysed with frequency and damping together over the CDW transition? Benchmark: Demsar et al. 1999 [C-021] | ad hoc (time-resolved) | Fig. 5 |
| P-19 | Is the spatial resolution of the filtered CDW map fine enough for the question asked of it (defect spacing)? Unverified judgement (sampling logic) | ad hoc (STM) | Sec. 2.3 |

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py and record services) in this run.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Zhu 2016 | phase diagram, parent and series Tc, TCDW, γ; theoretical inputs | throughout | matches | none found | high |
| [13] Yue 2023 | parent amplitude-mode data for the softening comparison | Secs. 2.5, 2.7 | matches | none found | high |
| [34] Nomura 2021 | pristine crystals filamentary; Hc2 anisotropy | Secs. 1, 2.1, 2.7 | matches | none found | high |
| [38] Zhang 2025 | CDW gaps, TCDW = 55 K, x = 0.015 resistive Tc | Secs. 2.2, 2.5, 2.7 | matches | none found | high |
| [32] Yamaya 2012 | parent bulk Tc 1.17 K, γ | Secs. 2.1, 2.7 | matches | none found | high |
| [1] Bilbro-McMillan | basis of Eq. (1) | Sec. 2.7 | matches | none found | high |
| [12] Hu 2015 | mode labels, phonon narrowing | Sec. 2.4 | matches | none found | medium |
| [49] Yadav 2012 | polycrystal diamagnetism | Sec. 2.1 | matches | none found | medium |
| [35] Hoesch 2019, [36] Chinotti 2018, [37] Yue 2020 | CDW order in Se series and parent | Secs. 1, 2.5 | matches | none found | medium |
| [9] Cho 2018, [10] Leroux 2019 | analogies | Secs. 1, 2.7 | matches | none found | medium |
| [39] [40] [42] [43] [57] [45] | other modifications, nodeless gap, vacancies | Secs. 2.3, 2.7 | matches where checked | none found | medium |

Background, low priority (no identifier printed; records not checked): [2], [4]-[8], [11], [14]-[31], [33], [41], [44], [46]-[48], [50]-[56], [58]-[71] (68 has a Zenodo DOI, for which the lookup returned no record: not found in the registry queried).

Incomplete or placeholder citations in the text: none seen.

Relevant work not cited: The paper "Disorder-induced bulk superconductivity in ZrTe3 single crystals via growth control", Phys. Rev. B 87, 024508 (2013) [C-003]. It reports bulk superconductivity up to 4 K in Se-free ZrTe3 single crystals grown at high temperature, which bears directly on the paper's comparison with "pristine single crystals".
