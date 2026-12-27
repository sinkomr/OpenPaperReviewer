# Checklist and reference triage

Techniques: flux crystal growth and transport/magnetisation (supporting only); laser ARPES with hemispherical and time-of-flight analysers and sample bias; EDC second-derivative analysis. Ad hoc items written for ARPES and second-derivative processing.

Dropped core items: randomisation and blinding (C-CONTROLS 2), not applicable to ARPES; effect-size thresholds (C-STATISTICS 2), no significance tests.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do samples, values and conditions agree across abstract, text, captions? | C-CONSISTENCY 1 | whole paper |
| P-3 | Can derived numbers (masses, momentum range, ratios) be recomputed? | C-CONSISTENCY 2 | pp. 4–6 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–6 |
| P-5 | Is each temperature or condition comparison made with everything else held fixed? | C-CONTROLS 1 | Figs. 3, 4 |
| P-6 | Are ordinary alternatives (bulk band, matrix elements, resolution, instrument change) tested? | C-CONTROLS 3 | Figs. 4–6 |
| P-7 | Is each conclusion no stronger than a result shown? | C-EVIDENCE 3 | abstract, summary |
| P-8 | Is there a second line of evidence for headline claims? | C-EVIDENCE 2 | headline claims |
| P-9 | Are all processing steps (smoothing, derivative, normalisation) described with parameters? | C-PROCESSING 1 | Figs. 4–6 |
| P-10 | Do processed features appear in unprocessed data? | C-PROCESSING 2, 3 | Figs. 5, 6 |
| P-11 | Are number of cleaves/crystals and reproducibility stated? | C-STATISTICS 1 | p. 4 |
| P-12 | Are choices of shown cuts and geometries disclosed? | C-STATISTICS 3 | Figs. 5, 6 |
| P-13 | Do quoted values carry uncertainties, with the extraction method? | C-UNCERTAINTY 1, 2 | pp. 6–8 |
| P-14 | Is energy and momentum calibration (EF, resolution at bias) shown? | C-UNCERTAINTY 3 | p. 4 |
| P-15 | Are EDC widths and intensities interpreted with resolution and the Fermi–Dirac cut-off taken into account? | ad hoc: Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003) | Figs. 3, 4 |
| P-16 | Is surface or two-dimensional character shown by photon-energy (kz) dependence or taken from work that does? | ad hoc: Damascelli et al. 2003 | p. 5 |
| P-17 | Is a non-dispersive or second-derivative feature checked in raw EDCs and under more than one polarisation? | ad hoc: Zhang et al., Rev. Sci. Instrum. 82, 043712 (2011) (abstract only) | Figs. 5, 6 |

## Reference triage

Records looked up with verify_citations.py or Crossref where an identifier was available; the paper prints no DOIs.

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Xu et al. 2020 | comparison; basis for α, γ, surface character | pp. 3, 5, 7 | matches (doi:10.1073/pnas.2002361117) | none seen | high |
| [25] Chikina et al. 2020 | surface states; no full calculation; FB1 comparison | pp. 3, 7, 8 | matches (doi:10.1103/PhysRevResearch.2.023190) | none seen | high |
| [24] Eaton et al. 2024 | surface conduction; coherence | pp. 3, 7 | matches (arXiv:2403.04550) | none seen | medium |
| [14] Pickem et al. 2021 | coherence interpretation | pp. 3, 7 | matches (doi:10.1038/s42005-021-00723-z) | none seen | medium |
| [17] Homes et al. 2018 | no full calculation | p. 8 | matches (doi:10.1038/s41598-018-29909-2) | none seen | medium |
| [23] Eo et al. 2023 | surface conduction; plateau | pp. 3, 4 | matches (doi:10.1063/5.0148249) | none seen | low |
| [26] Horn et al. 2026 | surface-state nature unresolved | p. 3 | matches (doi:10.1103/5jfb-8p78) | none seen | low |

Background, low priority: [1, 3, 5, 6, 8, 10, 11, 15, 20, 27] records match; [2, 4, 7, 9, 12, 13, 16, 19, 21, 22, 28–32] not checked (no identifier given; not looked up or lookup unavailable).

Incomplete citations: none found.

Relevant work not cited: Iwagaki et al., arXiv:2608.05887 (August 2026), which reports slab calculations of FeSb2 surface states (for a (101) surface, not (010)) and predates this preprint by about a month. A reader of the statement about calculations would expect it; it is recent enough that omission is understandable.

Later work (November 2026, after this preprint), for context only: Xu et al., arXiv:2611.19804, reports anisotropic surface-state splitting and its temperature dependence on FeSb2 (010).
