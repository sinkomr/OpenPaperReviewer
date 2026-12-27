# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards are cited by card id. Blinding (C-CONTROLS 2) has little bearing on a diffraction refinement and is folded into P-3. Ad hoc items were written for three techniques: X-ray charge-density analysis, polarized-neutron flipping-ratio refinement, and local-orbital/Wannier modelling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and the SI available for the main results? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | VED, fit, multipoles |
| P-3 | Is there a null or control in which the anisotropy should be absent or unchanged (above TN, isostructural, simulated spherical-atom data)? | C-CONTROLS | Figs. 3–5 |
| P-4 | Are processing steps (merging, cores, phases, radial scaling, isosurface level) described and the results robust to them? | C-PROCESSING | Figs. 2–4 |
| P-5 | Is the strength of evidence matched to the claim, with independent lines for each headline? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree between sections, figures and equations, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | Are sample numbers and fit statistics (N reflections, parameters, chi-square) stated? | C-STATISTICS | XRD, neutrons |
| P-8 | Is the noise of the density map quantified (error map or residual density), and extinction/absorption handled? Benchmark: charge-density analysis practice, Koritsanszky and Coppens 2001 (C-008; not opened, so unverified judgement). | ad hoc | XRD |
| P-9 | Are fitted orbital-model parameters identifiable from the data (parameter correlations, rank)? Unverified judgement (first-principles linear algebra). | ad hoc | Fig. 3g,h |
| P-10 | Is the domain population determined independently of the moment size, or refined with its uncertainty? Benchmark: field-cooled domain control and refined domain population in a comparable flipping-ratio study, C-004. | ad hoc | neutrons |
| P-11 | Are model-derived quantities (DFT/Wannier) kept distinct from quantities extracted from data? Unverified judgement. | ad hoc | Fig. 4, abstract |

## Part B: Reference triage

Record lookups were run with `verify_citations.py` on references with a DOI or arXiv id that the reviewer supplied; the list prints few identifiers. No correction or retraction was reported for any record that matched.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [11] Verbeek 2024 | theory: hexadecapole plus dipole gives ferroic triakontadipole; TR breaking | pp. 3, 7 | matches | high |
| [19] Yang 2025 | splitting magnitude, CrSb | pp. 3, 4 | matches | medium |
| [21] Ding 2024 | splitting, CrSb | p. 4 | matches | medium |
| [25], [26] Kitou 2017, 2020 | basis of the CDFS method | pp. 4, 21, 22 | matches | high |
| [30] Roig 2024 | minimal g-wave model | pp. 8, 28 | matches | medium |
| [44] Singh 2025 | collinear order in CrSb | p. 24 | matches | medium |
| [48] Amin 2024 | imaging of phases in MnTe | p. 25 | matches | medium |
| [8], [17], [18] | framework | pp. 3, 8 | matches | medium |

Background, low priority: [3]–[7], [12], [13], [20], [22], [24], [41]–[43], [47] matched their records. [28] (no record under the DOI the reviewer supplied; not checked further, not reported as nonexistent). [1], [2], [9], [10], [14]–[16], [23], [27], [29], [31]–[40], [45], [46], [49]–[56] not checked (no identifier printed).

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** Kibalin et al., arXiv:2608.29089 (29 August 2026), real-space polarized-neutron reconstruction of the rank-5 multipole in MnF2 (C-004). It appeared four days before v1, so its absence is understandable; it bears on the novelty sentence (A-02).
