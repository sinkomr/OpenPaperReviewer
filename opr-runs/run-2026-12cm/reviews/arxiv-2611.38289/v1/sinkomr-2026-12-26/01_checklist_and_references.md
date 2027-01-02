# Checklist and reference triage

## Part A: checklist

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY 1 | whole |
| P-2 | Is analysis code available or fully described? | C-AVAILABILITY 2 | p. 3-4 |
| P-3 | Do values and samples agree across the paper? | C-CONSISTENCY 1 | whole |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | p. 2-7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-7 |
| P-6 | Are panels presented as separate independent data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-7 | Is there a control in which the core stream should be absent? | C-CONTROLS 1 | IV.A |
| P-8 | Was classification blinded or repeated? | C-CONTROLS 2 | III.A |
| P-9 | Are ordinary alternatives tested? | C-CONTROLS 3 | IV.A-B |
| P-10 | Is every processing step described? | C-PROCESSING 1 | III.A |
| P-11 | Is unprocessed data shown? | C-PROCESSING 2 | Fig. 2 |
| P-12 | Do features survive other processing choices? | C-PROCESSING 3 | Fig. 2 |
| P-13 | Are uncertainties stated and propagated? | C-UNCERTAINTY 1, 2 | whole |
| P-14 | Are field, length and induction calibrations described? | C-UNCERTAINTY 3 | III.A |
| P-15 | Is the unit of replication stated? | C-STATISTICS 1 | III.B |
| P-16 | Are effect sizes given, not only thresholds? | C-STATISTICS 2 | IV.B |
| P-17 | Are selection and exclusion rules disclosed? | C-STATISTICS 3 | III.A |
| P-18 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 4, 7 |
| P-19 | Is evidence proportionate, from independent methods? | C-EVIDENCE 1-3 | abstract |
| P-20 | Do any values exceed established limits? | C-EVIDENCE 4 | Fig. 4d |
| P-21 | Is Fresnel/SITIE contrast forward-modelled from candidate magnetizations, including stray field and defocus? Benchmark: Loudon et al. [25] | ad hoc (LTEM) | Figs. 2-3 |
| P-22 | Is defocus small enough for the single-image TIE at the feature size? Benchmark: Chess et al. [22] | ad hoc (LTEM) | III.A |
| P-23 | Are simulation material parameters stated and matched to the sample? Benchmark: Montoya et al. [5] | ad hoc (micromagnetics) | III.C |
| P-24 | Are outcomes robust to damping, mesh, temperature and seed? Benchmark: Je et al. on Bloch-point energetics | ad hoc (micromagnetics) | III.C |

Techniques with ad hoc items: LTEM/SITIE and micromagnetics. No core card dropped.

## Part B: reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [5] Montoya 2017 | source of simulation parameters; basis of Fe/Gd textures | p. 1, 3 | matches | high |
| [25] Loudon 2019 | theoretical basis for reading projected B | p. 3, 6, 10 | matches | high |
| [12] Titze 2025 | support for differing outcomes of similar events | p. 2 | matches (registry lookup of the guessed DOI failed; DOI is 10.1103/wgrf-cw1t) | medium |
| [17] Parker 2025 | hybrid structure confirmed | p. 2 | matches (10.1103/zlzp-chdg) | medium |
| [18] Wang 2022 | Type-III predicted | p. 2 | matches (10.1038/s41535-022-00486-y) | medium |
| [19] Kong 2023 | Type-III observed elsewhere | p. 2 | matches | medium |
| [22] Chess 2017 | SITIE method | p. 2-3 | matches | medium |
| [21] Chess 2017 | SITIE, chirality mapping | p. 2-3 | matches (10.1063/1.4977500) | low |

Background, low priority, records match by identifier lookup: [2], [3], [4], [6]-[11], [14]-[16], [20], [26], [31]. [1] record matches by DOI lookup. Not checked (no DOI or arXiv identifier looked up): [13], [23], [24], [27]-[30], [32]. No retraction or correction notice was reported by the lookup.

Incomplete citations: none; [23] and [32] are software repositories without a version or commit.

Relevant work not cited:

- H.-S. Han, S. A. Montoya, E. E. Fullerton et al., "Manipulation of the magnetic monopole injection for topological transition", NPG Asia Materials 16, 9 (2024), doi:10.1038/s41427-024-00529-9: stripe-to-skyrmion transition in Fe/Gd through monopole (Bloch-point) injection controlled by an in-plane field.
- S.-G. Je et al., ACS Nano 14, 3251 (2020), doi:10.1021/acsnano.9b08699: in Fe/Gd, the history of the in-plane field selects bubbles or skyrmions from stripe collapse.
