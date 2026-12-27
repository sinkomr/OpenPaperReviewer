# 01 Checklist and reference triage

## Part A: Checklist

Techniques in the paper: wafer-scale I–V measurement, SOM clustering, KDE yield estimation, 1D CIC device simulation, PIC-MCC plasma simulation, reactive MD. Ad hoc items were written for clustering and yields (P-15, P-16), device-model inversion (P-17, P-18), plasma simulation (P-19) and MD (P-20). The items without a benchmark source are marked as unverified judgement.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | p. 30 |
| P-2 | Is the code available, or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Sec. V |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | abstract, Secs. II, V; Table S1 |
| P-4 | Can the derived numbers be recomputed? | C-CONSISTENCY 2 | Eq. (1), Fig. 6b, SOM size, MD cell |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 4–9 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 5, S2 |
| P-7 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | forward against reverse chain |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | film thickness, Cu amount, run drift |
| P-9 | Is the evidence in proportion to the claim, with independent lines? | C-EVIDENCE 1, 2 | latent descriptor, cascade |
| P-10 | Do the conclusions match the results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-11 | Is every processing step described, and is the result robust to it? | C-PROCESSING 1, 3 | re-centring, normalisation, aggregation, smoothing |
| P-12 | What is the unit of replication, and is it counted correctly? | C-STATISTICS 1 | devices against wafers |
| P-13 | Are effect sizes given with uncertainty? | C-STATISTICS 2, C-UNCERTAINTY 1, 2 | Figs. 5, 6b, 9 |
| P-14 | Are analysis choices disclosed? | C-STATISTICS 3 | clustering methods tried, regime rules |
| P-15 | Does the clustering have structure beyond what the SOM imposes (null data, other algorithms, stability)? | ad hoc; unverified judgement | Sec. II A |
| P-16 | Were cross-validation folds split by wafer? | ad hoc; unverified judgement | Sec. V B |
| P-17 | Are the inferred device-model parameters unique, given everything else that was varied? | ad hoc; unverified judgement | Fig. 6a, ref. [32] |
| P-18 | Are device statistics, simulation parameters and display methods reported as recommended for resistive-switching studies? | ad hoc; benchmark C-011 (abstract only) | Secs. II A, V |
| P-19 | Is the plasma model checked against a measured rate and composition? | ad hoc; unverified judgement | Fig. 7 |
| P-20 | Are MD densities converged, replicated and checked against experiment across the full composition range? | ad hoc; unverified judgement | Fig. 8 |

Dropped as not applicable: C-CONTROLS 2 (blinding; the classification is algorithmic, and the hand-made aggregation is covered by P-14), C-EVIDENCE 4 (no value beyond an established limit), C-STATISTICS 4 (the yields are KDE-smoothed, so scatter is not displayed; covered by P-13), C-PROCESSING 2 (covered by P-1), C-UNCERTAINTY 3 (no quantitative calibration carries a claim).

## Part B: Reference triage

Records were checked with `verify_citations.py` against Crossref and arXiv. Of the 83 references with an identifier, all match on first author and year.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [32] Yarragolla et al. (2026) | Source of the seven parameter sets; basis of the device model | pp. 5, 17, 25 | matches | none found | high |
| [31] Lamprecht et al. (2026) | Device and measurement methods; Cu "pancakes"; area dependence | pp. 4, 17, 18, 20 | matches | none found | high |
| [30] Lamprecht et al. (2025) | Introduces the device stack; thickness dependence | p. 4 | matches | none found | high (it bears on the alternatives for B-05 and D-04) |
| [40] Brusa et al. (2003) | Only experimental support for the density trend in Si-rich oxide | p. 15 | matches | none found | high |
| [43] Bell and Ley (1988) | Comparison for the transition composition | p. 16 | matches | none found | medium |
| [45] Guzman et al. (2015) | Support for defect-controlled Cu transport | p. 17 | matches | none found | medium |
| [33] Wu et al. (2026), [34] Gul and Efeoglu (2017) | Support for VO density setting the regime | p. 11 | matches | none found | medium |
| [44] Lefèvre et al. (2001) | Benchmark for densification under ions | p. 16 | matches | none found | medium |
| [37] Ugwumadu et al. (2023) | Support for few Si-Si bonds near SiO2 | p. 14 | matches | none found | medium |
| [38] Šimurka et al. (2018), [39] Bhatt and Chandra (2007) | Density and stress ranges | p. 15 | matches | none found | medium |
| [58] van Hattum et al. (2006), [59] Tomozeiu et al. (2002) | O2 fraction range for tuning composition | p. 25 | [58] matches; [59] not found by search (no DOI) | none found | medium |
| [35], [36] Gao et al. | Electron injection and vacancy aggregation | p. 13 | matches | none found | low |

Background, low priority: [1]–[29], [41], [42], [46]–[57], [60]–[91]. All those with an identifier match. Not checked, because no identifier exists or the search found none: [47], [48], [50], [53], [69], [70], [83].

**Incomplete citations:** none. Ref. [36] is printed with its DOI in place of an article number.

**Relevant work not cited where a reader would expect it:** ref. [30] is cited only for introducing the stack. Its main finding, that SiOx and Cu thickness across the wafer change the switching behaviour, is not discussed among the causes of radial variability.
