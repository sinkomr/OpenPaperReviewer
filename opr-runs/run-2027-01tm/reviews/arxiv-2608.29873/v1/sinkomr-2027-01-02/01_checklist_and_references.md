# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: low-temperature transport phase mapping, quantum-oscillation fermiology and Lifshitz–Kosevich (LK) mass analysis, superconductivity identification (Rxx, dV/dI, hysteresis), reentrant quantum Hall transport, and a k·p plus linearized-gap-equation calculation. Ad hoc items are written for the first, second, third and fifth. Their benchmarks are unverified judgement unless a source is named.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p.14 |
| P-2 | Do headline quantities carry uncertainties and stated criteria? | C-UNCERTAINTY | Tc, Bc, m*, TcRQH |
| P-3 | Are n, D and temperature calibrations described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | Bc contrast, dV/dI, mass |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline interpretations |
| P-6 | Is every processing step described, and robust? | C-PROCESSING | FFT, LK background, symmetrization |
| P-7 | Does evidence match the size of each claim, and do conclusions match results? | C-EVIDENCE | abstract, discussion |
| P-8 | Do text, figures and captions agree on values and labels? | C-CONSISTENCY | all |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | maps, fans |
| P-10 | How many independent devices and points stand behind each result? | C-STATISTICS | all |
| P-11 | Is the choice of representative points and of excluded data disclosed? | C-STATISTICS | Fig. 3e,f |
| P-12 | Is the parent Fermi surface measured where (B, n, D) the superconductor lives? | ad hoc (unverified judgement) | Fig. 3a,b |
| P-13 | Is the LK mass checked for field window, background choice and Dingle assumptions? | ad hoc (unverified judgement) | ED Fig. 3 |
| P-14 | Is Tc defined by a stated criterion or BKT analysis, as in earlier work on this system? | ad hoc; benchmark Han et al. [31] [C-001] | Fig. 3e |
| P-15 | Is Bc taken by the same criterion for both states, and is vortex (orbital) depairing considered? | ad hoc (unverified judgement) | Fig. 3f |
| P-16 | Is the calculation run at the measured densities, with sensitivity to εr, gate distance and mesh? | ad hoc (unverified judgement) | ED Fig. 9 |
| P-17 | Is a topological statement backed by a computed invariant or full-gap check? | ad hoc; benchmark May-Mann et al. [54] [C-003] | discussion |

No core card was dropped.

## Part B: Reference triage

Record checks used the arXiv or DOI identifiers (year differences between a preprint's identifier and the journal year are not counted as mismatches).

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| [31] Han et al. | origin of chiral-SC signatures; Tc comparison | matches (arXiv:2408.15233) | none found | high |
| [44] Geier et al. | theory basis for pairing and annular topology | matches (arXiv:2409.13829; doi:10.1038/s41467-025-66902-6; no identifier printed) | none found | high |
| [54] May-Mann et al. | annular-topology statement | matches (arXiv:2503.05697) | none found | high |
| [48] Yang & Zhang | model parameters; finite-momentum pairing | matches (arXiv:2411.02503) | none found | high |
| [13] Zhou et al. | Wigner crystal | matches (arXiv:2607.15014) | none found | high |
| [12] Han et al. | metallic Wigner crystal | matches (arXiv:2604.00113) | none found | medium |
| [33] Dutta et al., [34] Sheekey et al. | magnetic imaging support | match | none found | medium |
| [35] Kalantre et al. | orbital-moment formula; related fermiology | matches | none found | medium |
| [36] Hua et al. | similar QM′ phase | matches | none found | medium |
| [37] Li et al. | "trash-can" dispersion | matches | none found | medium |
| [53] Deng et al. | conventional reentrant states | matches | none found | medium |

Background, low priority: [1] (record matches; the registry lists a publisher correction, doi:10.1038/s41586-021-04181-z, not relevant to any claim here), [11], [14], [22]–[30], [32], [38], [50]–[52], [55] (records match); [2]–[10], [15]–[21], [39]–[43], [45]–[47], [49] not checked (no identifier printed).

Incomplete or placeholder citations: none found.

Relevant work: all the sources that matter here are already in the list. Two are not used where a reader would expect them: Han et al. [31] already proposed a quarter-metal parent for one superconductor and an annular-metal parent for the other [C-001]; Zhou et al. [13] already reported field-induced reentrant quantum Hall states in pentalayer graphene that deviate from the Středa relation [C-004].
