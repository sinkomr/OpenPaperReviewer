# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2 and 5 available? | C-AVAILABILITY | whole paper |
| P-2 | Can the extraction, fits and calculation be repeated from the description? | C-AVAILABILITY | Methods, Fig. 5 |
| P-3 | Are samples, values and names consistent everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Can quoted numbers (masses, energies, indices) be recomputed? | C-CONSISTENCY | Figs. 1, 5 |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY | Figs. 1-5, S1 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 2a, 5d-f |
| P-7 | Is there a control or null for each effect (pristine, decoupled layers)? | C-CONTROLS | Figs. 2, 4, 5 |
| P-8 | Are ordinary alternatives excluded by measurement or analysis? | C-CONTROLS | saddle, VHS, mechanism |
| P-9 | Is the evidence proportionate, with independent lines for each headline? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results in strength and scope? | C-EVIDENCE | Abstract, Summary |
| P-11 | Is each processing step between raw data and plot described, with raw data shown? | C-PROCESSING | Figs. 2a, 5 |
| P-12 | Do the features survive other reasonable processing choices (fit window, fit form)? | C-PROCESSING | Fig. 5 |
| P-13 | Are sample and spectrum numbers stated? | C-STATISTICS | STS, ARPES |
| P-14 | Do headline quantities carry uncertainties with a stated origin, and calibrations? | C-UNCERTAINTY | Fig. 5g, masses |
| P-15 | STS: does the claimed singularity appear as a dI/dV feature, and is the second-harmonic trace consistent with it? (2D van Hove singularities appear as dI/dV peaks [C-001]) | ad hoc | Fig. 5d-f |
| P-16 | ARPES: are EDC/MDC line cuts shown, and does one band pass through the saddle with zero slope along both directions? | ad hoc, unverified judgement (symmetry argument) | Fig. 5a-c |
| P-17 | ARPES: is the surface termination the same in ARPES and STS? | ad hoc, unverified judgement | STS vs ARPES |
| P-18 | XRD: do the Miller indices and tick marks match the observed peaks? | ad hoc, unverified judgement (Bragg's law) | Fig. 1b |
| P-19 | GW: are spin-orbit coupling, basis and k-mesh convergence addressed? (band extrema in Sb2Te3 depend strongly on such details [C-003]) | ad hoc | Methods |

Techniques with ad hoc items: STS, ARPES, powder XRD, scGW. No core card was dropped. Randomization and blinding (C-CONTROLS item 2) do not apply to these spectroscopies.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references for which a DOI or arXiv identifier was found.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 | Saddle point predicted in Sb2Te3 (with 11) | p. 1 | not checked (Materials Project entry, no identifier; entry ends "an optional note") | not checked | high |
| 11 | Predicted saddle point; Sb2Te3 gap | p. 1, Fig. 2 | matches | none found | high |
| 12 | Antimonene layering moves M valence band up | p. 1 | matches | none found | high |
| 13 | Earlier superlattice ARPES; gap closing; surface terminations | p. 1, Fig. 2, SI | matches | none found | high |
| 14 | Gap reduction with antimonene | p. 1 | matches | none found | medium |
| 15 | Homologous series structures | p. 1, 2 | matches | none found | medium |

Background, low priority, record matches: 1-9, 16, 18, 21, 34. Not checked (no identifier looked up): 17, 19, 20, 22-33, 35-38.

Incomplete citations: reference 10 carries "an optional note", which reads as leftover template text.

Relevant uncited work: a study showing how a two-dimensional van Hove singularity appears in tunneling spectra, Li et al. [C-001], would be a natural benchmark for Sec. VI.
