# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: Hall-effect scaling decomposition; Nernst/Seebeck thermoelectric transport; magnetometry; single-crystal XRD and EDX; DFT band topology. Ad hoc items were written for all five.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, with a statement of where? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | pp. 3, 5–6 |
| P-3 | Do σA,int, SA, αA, TC and composition carry uncertainties, propagated from geometry and fits? | C-UNCERTAINTY | Figs. 3–6 |
| P-4 | Are thermometry and instrument calibration described? | C-UNCERTAINTY | p. 3 |
| P-5 | Is there a comparison in which the claimed Lifshitz signature should be absent? | C-CONTROLS | Figs. 4, 5 |
| P-6 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | pp. 5–7 |
| P-7 | Are processing steps (antisymmetrization, R0 fit, anomalous-part extraction, two-line fit) described? | C-PROCESSING | pp. 3, 5, 6 |
| P-8 | Does each claimed feature survive other reasonable fit ranges or forms? | C-PROCESSING | Fig. 4d–f |
| P-9 | Is evidence for tier-3 claims (Lifshitz transition, Weyl topology tuning) in proportion? | C-EVIDENCE | abstract, conclusion |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | abstract |
| P-11 | Do conclusions go no further than results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Are values consistent between text, figures and equations, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-13 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 3–6 |
| P-14 | Is the number of crystals stated, and is the result reproduced on another? | C-STATISTICS | p. 3 |
| P-15 | Is the scatter consistent with the measurement, and is the model's parameter count justified? | C-STATISTICS | Fig. 4d |
| P-16 | Hall scaling: does the form account for residual-resistivity skew scattering, and is the implied split of the measured σxy physically reasonable? | ad hoc; benchmark Tian, Ye, Jin 2009 (C-001) | Eq. 2, Fig. 4 |
| P-17 | Can single-sample temperature sweeps separate intrinsic from extrinsic terms without assuming b ∝ M? | ad hoc; benchmark Zeng et al. 2006 (C-002) | Eq. 2 |
| P-18 | Is the conductivity regime placed against the published boundaries? | ad hoc; benchmark Nagaosa et al. 2010 (C-003) | p. 5 |
| P-19 | Nernst: is ∇T measured, and do SA, αA and Eq. 3 close numerically? | ad hoc; unverified judgement (closure is arithmetic) | Fig. 5 |
| P-20 | Magnetometry: are moment, TC criterion and field direction consistent between panels? | ad hoc; unverified judgement | Figs. 3, 4a |
| P-21 | Structure: is a refinement reported, and is the dopant level enough for the lattice change? | ad hoc; unverified judgement | p. 4 |
| P-22 | DFT topology: are nodes located off high-symmetry assumptions, chirality computed by a stated method, and partners related by a symmetry the state has? | ad hoc; unverified judgement (symmetry argument) | Fig. 7, p. 7 |
| P-23 | DFT: are U, moments, lattice and composition stated, and are AHC/ANC computed if said to be supported by calculation? | ad hoc; unverified judgement | pp. 3, 7 |

No core-card item is dropped except C-CONSISTENCY item 4 (no panels are presented as separate measurements of the same thing) and C-CONTROLS item 2 (blinding is not applicable to these transport measurements).

## Part B: Reference triage

Records were checked by DOI or arXiv id where one was looked up; the paper's list gives no DOIs.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Wang 2018 | Precedent for moment-driven Weyl shift and σint ∝ M | pp. 2, 6, 7 | matches | Publisher correction (doi:10.1038/s41467-018-06643-x): an omitted affiliation only | high |
| [54] Zeng 2006 | Basis for M scaling of the intrinsic AHC | p. 5 | matches | none found | high |
| [56] Onoda 2006 | Regime and side-jump estimate | p. 6 | matches | none found | high |
| [61]–[64] | Basis for "likely Weyl states" | p. 7 | [62], [64] match; [61], [63] not checked | none found on those checked | high ([64] carries YCo3) |
| [5] Noguchi 2024 | Comparison: bipolar ANE by doping | pp. 1–2, 6 | matches | none found | medium |
| [12] Guin 2019 | Benchmark ANE of Co3Sn2S2 | p. 6 | matches | none found | medium |
| [40] Neznakhin 2021 | Literature lattice constants and TC | pp. 2, 4 | matches | none found | medium (closed access) |
| [41] Karplus–Luttinger 1954 | Theoretical basis | p. 6 | not checked | — | medium |
| [47] Villars PAULINGFILE | Parent TC 328/294 K | p. 4 | not checked | — | medium (database, not opened) |
| [55] Nozières–Lewiner | Eq. 2 background | p. 5 | not checked | — | low |

Background, low priority, records not checked (no identifier given in the paper): [1]–[4], [6]–[9], [11], [13]–[39], [42]–[46], [48]–[53], [57]–[61], [63].

- **Incomplete citations:** [37] title "Magnetic Phase Relations of RCo" and [61] "Topological Quantum ," are truncated in the list.
- **Relevant work not cited:** Tian, Ye and Jin, Phys. Rev. Lett. 103, 087206 (2009) (C-001): the standard scaling that separates skew scattering by residual resistivity, which matters here because residual resistivity is most of ρxx. Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) (C-003): regime boundaries.
