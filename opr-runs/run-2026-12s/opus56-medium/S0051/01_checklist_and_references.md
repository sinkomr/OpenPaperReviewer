# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: low-temperature magnetotransport of superconducting nanopillars; Tc of proximity multilayers; SQUID magnetometry; AFM; SEM. Ad hoc items were written for the first two, which carry the headline.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available, and where? | C-AVAILABILITY 1 | p. 6 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | ΔR(H), saturation fields |
| P-3 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | layer thicknesses, device lists |
| P-4 | Can the derived numbers be recomputed? | C-CONSISTENCY 2 | enhancement factor, ΔR, RMS roughness |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3, 4, S1, S2 |
| P-7 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | smooth devices; no-Pt, no-Ni devices |
| P-8 | Any protection against expectation in choosing devices? | C-CONTROLS 2 | device selection |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | origin of ΔR |
| P-10 | Does the evidence match the size of the tier-3 claims? | C-EVIDENCE 1 | triplet moment |
| P-11 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | triplet moment |
| P-12 | Do the conclusions match the results in scope? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Does any value exceed an established or physical limit? | C-EVIDENCE 4 | ΔR against barrier resistance; RMS |
| P-14 | Is every processing step described? | C-PROCESSING 1 | ΔR subtraction |
| P-15 | Are the unprocessed data shown? | C-PROCESSING 2 | R(H) behind each ΔR |
| P-16 | Do the features survive other processing choices? | C-PROCESSING 3 | ΔR against R(H) |
| P-17 | Is the number of independent devices stated? | C-STATISTICS 1 | all devices |
| P-18 | Are conclusions based on effect sizes? | C-STATISTICS 2 | ΔR, Tc |
| P-19 | Are selection choices disclosed? | C-STATISTICS 3 | "representative devices" |
| P-20 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 3, 4, S1 |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, RMS, fields, ΔR |
| P-22 | Is the uncertainty carried through? | C-UNCERTAINTY 2 | enhancement factor |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | thickness, thermometry, AFM |
| P-24 | Are the bias current and I-V curves given, so that a resistance change can be told from a critical-current change? | ad hoc; benchmark C-001 | Fig. 4, S2 |
| P-25 | Is nonreciprocal critical current in the electrodes, driven by stray field from the ferromagnet, excluded (for example with an insulating spacer)? | ad hoc; benchmark C-001 | Fig. 4 |
| P-26 | Is the in-plane field aligned well enough, and is its direction to the current given? | ad hoc; benchmark C-001 | Fig. 4 |
| P-27 | Is the role of spin-orbit coupling tested by replacing Pt with a light metal such as Cu? | ad hoc; benchmark C-005 | Figs. 1, 4 |
| P-28 | Is triplet-driven Tc suppression tested by changing the magnetic state within one sample? | ad hoc; benchmark C-007, C-008 | Fig. 1 |

No core-card item was dropped.

## Part B: Reference triage

Records were looked up by DOI or arXiv identifier (Crossref, DataCite, arXiv). No correction, expression of concern or retraction was reported on any of them.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Mal'shukov & Chu 2008 | theoretical basis of the current-induced moment | pp. 1, 2 | matches | high |
| [27] Bergeret & Tokatly 2014 | theoretical basis of triplet generation | pp. 1, 2, 5 | matches | high |
| [28] Satchell et al. 2019 | condition for pure Rashba coupling; null comparison | pp. 1, 5 | matches | high |
| [34] Nayak et al. 2026 | source of the 1 mΩ comparison value and of the current-direction rule | pp. 2, 5 | matches (arXiv preprint) | high |
| [30] Flokstra et al. 2023 | triplets at Nb/Pt | p. 2 | matches | high |
| [42] Banerjee et al. 2018 | drainage of singlets | p. 5 | matches | medium |
| [35] Flokstra et al. 2015, [36] Singh et al. 2015 | Tc suppression as a triplet signature | p. 2 | match | medium |
| [31] Jeon et al. 2018, [32] De Vasconcellos Neto et al. 2026, [33] Paschoa et al. 2024 | further support for triplets at Nb/Pt | p. 2 | match | medium |
| [25] Bergeret & Tokatly 2013 | short form of [27] | pp. 1, 2 | matches | medium |
| [29] Gor'kov & Rashba 2001 | mixed singlet-triplet state | p. 2 | matches | medium |
| [38] Rao et al. 2024, [39] Stoeffler & Gautier 1991, [40] Basumatary et al. 2023, [41] Zhao et al. 1999 | roughness against pressure and magnetism | p. 3 | match | medium |

Background, low priority: [1]-[17], [19]-[24], [26], [37], [43]. All records match.

**Incomplete or placeholder citations:** none.

**Relevant work not cited:**

- Y. Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, Phys. Rev. Lett. 131, 027001 (2023) [C-001]. It reports a current-polarity-dependent, hysteretic critical current in Nb and V films next to a ferromagnet, reversed by reversing the magnetization and surviving an insulating spacer. A reader would expect it because the signal here has the same symmetries.
- N. Satchell et al., Supercurrent diode effect in thin film Nb tracks, J. Appl. Phys. 133, 203901 (2023) [C-011]. It reports nonreciprocal critical current in plain sputtered Nb tracks, attributed to fabrication.
