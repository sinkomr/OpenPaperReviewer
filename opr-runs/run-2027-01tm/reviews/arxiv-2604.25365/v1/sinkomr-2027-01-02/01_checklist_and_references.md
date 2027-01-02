# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped items: C-CONTROLS 2, blinding and randomization, which does not apply to single-crystal transport measurements; C-STATISTICS 2, significance thresholds, as no test is used).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, and does the paper say where? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 3–5 |
| P-3 | Do derived quantities carry uncertainties? | C-UNCERTAINTY | fits |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY | Hall residual, entropy |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY | methods |
| P-6 | Is there a control where each effect should be absent? | C-CONTROLS | SC, Hall |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | SC, Hall, TN |
| P-8 | Is every processing step described with parameters? | C-PROCESSING | Hall, Cp |
| P-9 | Are raw data shown beside processed data? | C-PROCESSING | Hall |
| P-10 | Do features survive other processing choices? | C-PROCESSING | Hall background |
| P-11 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | THE, orientation |
| P-12 | Do independent lines of evidence support each headline? | C-EVIDENCE | THE, SC |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-14 | Do values exceed established limits? | C-EVIDENCE | M(T), entropy |
| P-15 | Are samples and values consistent everywhere? | C-CONSISTENCY | ρ, TN, batches |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY | RRR, entropy, ρ0 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, 4 |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY | Fig. 2(f), S1.3(c) |
| P-19 | Is the number of crystals stated? | C-STATISTICS | all |
| P-20 | Are analysis choices disclosed? | C-STATISTICS | fit range, curves shown |
| P-21 | Is the scatter what the method should give? | C-STATISTICS | Figs. 2–5 |

Ad hoc items (techniques used: XRD/Laue/EDX, SQUID magnetometry, magnetotransport and Hall, specific heat; items written for Hall analysis and for superconductivity screening).

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-22 | Is a THE assignment separated from inhomogeneous or multi-component AHE? | Kimbell et al., Commun. Mater. 3, 19 (2022); Gerber, Phys. Rev. B 98, 214440 (2018) | Fig. 4 |
| P-23 | Are hysteretic sweep branches paired correctly in (anti)symmetrization? | unverified judgement (follows from Onsager reciprocity in a hysteretic system) | Fig. 4 |
| P-24 | Is a topological texture shown by a second probe? | Kimbell et al. (2022) | Fig. 4, discussion |
| P-25 | Is absence of bulk superconductivity tested by susceptibility with known shielding scale, and are resistive transitions explained? | unverified judgement | Figs. 1, 2 |

## Part B: Reference triage

Record check by `verify_citations.py` with identifiers found for this review (the paper prints none for most entries), by Crossref search, or by opening the source.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Lipika et al., PRB 113, 104406 | TN, ac susceptibility textures, ρzx comparison, first-order transition | p. 1, 4, 5, 7 | matches arXiv:2601.17475 (title and authors); journal record not checked | none found | high |
| [24] Takahashi et al., JPSJ 92, 013701 | prior superconductivity, TN, ρzx comparison | p. 1, 2, 4, 5 | matches | none found | high |
| [27] Shoenberg, Nature 142, 874 | Au2Bi superconductivity | p. 2 | matches (OpenAlex, "Magnetic Properties of Superconductors") | none found | high |
| [34] Nishihaya et al., PRB 110, 035159 | analogous THE | p. 6 | matches | none found | medium |
| [33], [35]–[37] | THE in Eu compounds; RRR of EuCuAs | p. 4, 6 | match (DOI of [33] is 10.1021/jacs.3c04249) | none found | medium |
| [32] Wang et al., PRB 108, 115126 | RRR comparison | p. 4 | matches | none found | medium |
| [29]–[31] | TN rises with crystal quality | p. 4 | [29] matches; [30] printed as Sci. Rep. 7, 984, but the article number is 949 (doi:10.1038/s41598-017-00984-1, checked in Phase 7); [31] printed pages 3144 resolve to a related work by Patel et al. | none found | medium |
| [15], [16], [17], [20], [21] | background on THE and textures | p. 1 | match | none found | low |
| [26] | Pb superconductivity | p. 2–3 | matches | none found | low |
| [38]–[40] | short-range correlations in Eu compounds | p. 6 | records opened (abstracts) | none found | low |

Background, low priority: [1]–[8], [14], [25] match; [9] resolves to a different DOI than tried and its record was found by Crossref search; [10]–[13], [18], [19], [23] not checked (no identifier printed); [28] is the supplement.

Incomplete or placeholder citations: [28] "see Supplementary Material" is the paper's own supplement. Supplement reference [3] is garbled ("V. E. 109, N. Ber, ...").

Relevant work not cited: Kimbell et al. (2022) and Gerber (2018) on Hall anomalies that mimic THE, which a THE claim would be expected to address.
