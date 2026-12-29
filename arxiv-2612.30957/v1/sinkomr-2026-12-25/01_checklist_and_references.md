# Phase 1: Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for: resonator circle fits (hanger geometry), time-domain decay fitting, Kerr/photon-number calibration. Other techniques (electron-beam lithography, shadow evaporation, pulse calibration) got none. Benchmarks for core items are the sources on their cards. No core-card item was dropped except the randomization part of C-CONTROLS 2, which does not apply to a device study.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code or a repeatable description given? | C-AVAILABILITY 2 | Figs. 2, 3, 6 |
| P-3 | Does each headline quantity carry an uncertainty with stated origin? | C-UNCERTAINTY 1 | Qi, Q, T2, K_J |
| P-4 | Are calibration and model uncertainties propagated? | C-UNCERTAINTY 2 | n, K_J, Qi |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | power at device; displacement |
| P-6 | Is there a comparison where the effect should be absent or reference behaviour known? | C-CONTROLS 1 | CPW reference |
| P-7 | Were analysis choices fixed or disclosed against expectation? | C-CONTROLS 2 | fits |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | loss mechanism; Qi discrepancy |
| P-9 | Is every processing step repeatable? | C-PROCESSING 1 | Figs. 2, 3 |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING 2 | Figs. 2, 3 |
| P-11 | Do results survive other processing choices? | C-PROCESSING 3 | fit models |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | all |
| P-13 | Is there more than one independent line per headline claim? | C-EVIDENCE 2 | Qi, Q |
| P-14 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-15 | Is any value beyond established limits or prior bests? | C-EVIDENCE 4 | K_J, Qi |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | T2, Qi |
| P-17 | Do derived numbers recompute? | C-CONSISTENCY 2 | C_J, K_J, Q, n |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 6 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2, 3, 6 |
| P-20 | Are sample numbers and units of replication stated? | C-STATISTICS 1 | devices |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS 2 | comparisons |
| P-22 | Are data selection and representative examples disclosed? | C-STATISTICS 3 | Fig. 2, Fig. 3 |
| P-23 | Is scatter consistent with stated errors? | C-STATISTICS 4 | Figs. 6, 9 |
| P-24 | Is the Fano/impedance-mismatch systematic on Qi bounded for over-coupled fits? | ad hoc: Rieger et al. 2023, doi:10.1103/physrevapplied.20.014059 | Fig. 2c, Fig. 6 |
| P-25 | Are decay models compared with alternative non-exponential forms, including long-lived TLS environments? | ad hoc: Spiecker et al. 2024, doi:10.1103/physreva.109.052218 | Fig. 3b,c |
| P-26 | Are all parameters of the fitted decay function, including scale and offset, stated? | ad hoc: Gustavsson et al. 2016, doi:10.1126/science.aah5844 (gives the model's full expression) | Fig. 3b |
| P-27 | Is the photon-number scale behind K_J checked independently? | ad hoc: Weißl et al. 2015, doi:10.1103/physrevb.92.104508 | Fig. 2b |

## Part B: Reference triage

Records were checked with verify_citations.py against DOIs or arXiv ids found by bibliographic search.

| Ref | Role; where cited | Record check | Notices | Priority |
|---|---|---|---|---|
| [10] | source of grAl Qi number; Sec. I | matches | none found | medium |
| [12] | source of the same number; Sec. I | matches (arXiv) | none found | medium |
| [15] | one of several supports for JJA inductors; Sec. I | matches | none found | medium |
| [36] | basis of Qi method; Sec. III A | matches | none found | high |
| [37] | support for Qi uncertainty statement; Sec. III A | matches | none found | high |
| [38] | theoretical basis for K_J explanation; Sec. III A | matches | none found | medium |
| [39] | method (number-selective readout), thesis; Sec. III B | not checked (no DOI) | not checked | low |
| [40] | basis of quasiparticle model; Sec. III B | matches | none found | high |
| [43] | basis of quasiparticle model; Sec. III B | matches | none found | high |
| [44], [45] | support for TLS attribution of non-exponential decay | matches | [45]: a correction, doi:10.1038/s41534-019-0178-3 | medium |
| [46] | TLS alternative; Sec. III B | matches | none found | high |
| [50], [51] | gap engineering and trapping; Sec. III B, App. B | matches | none found | low |

Background, low priority (all others: [1]-[9], [11], [13], [14], [16]-[35], [41], [42], [47]-[49], [52]-[54]): records match where looked up. [48] was confirmed to exist at its arXiv id by a single lookup. [39] not checked. The record of [2] matched; the bibliographic search also returned an erratum to it (doi:10.1103/16q1-c2m4), not opened; no claim leans on [2].

Incomplete or placeholder citations in the text: none. The appendix refers to figures as "E 1" and "E 4" where the figures are numbered 6 and 9.

Relevant work not cited: none named. The bridge-free technique used in [15] for junction-array superinductors is cited through [15] but not mentioned as an existing alternative to the Dolan bridge.
