# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: flux-pulse phase gates, interleaved/character randomized benchmarking (items written), Ramsey with injected noise, excitation-accumulation measurement (items written), multi-qubit crosstalk (items written), WRSpice and quantum simulation (items written).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline values carry stated uncertainties? | C-UNCERTAINTY | Sec. IV |
| P-3 | Is calibration (tune-up, voltage to current) described? | C-UNCERTAINTY | Sec. III, IV |
| P-4 | Is there a control in which the effect is absent? | C-CONTROLS | Figs. 3, 5, 6 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3, 6 |
| P-6 | Is every processing and fitting step described? | C-PROCESSING | Figs. 3, 6 |
| P-7 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree across sections and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, 8 |
| P-10 | Are numbers of qubits, shots and sequences stated? | C-STATISTICS | Sec. IV |
| P-11 | Is the IRB estimator stated and are its systematic bounds given? (Magesan et al., arXiv:1203.4550) | ad hoc | Fig. 6 |
| P-12 | Are all decay parameters needed for character RB fidelity reported? (Helsen et al., arXiv:1806.02048) | ad hoc | Fig. 6 |
| P-13 | Is crosstalk separated by varying which elements are driven, comparing with and without? (Gambetta et al., arXiv:1204.6308) | ad hoc | Fig. 6b |
| P-14 | Is leakage above |1⟩ measured, not only P(1)? (unverified judgement) | ad hoc | Fig. 5 |
| P-15 | Are simulation predictions checked against the measured magnitude? (unverified judgement) | ad hoc | Figs. 5, 8 |

No core card was dropped. No duplicated panels or traces were seen (C-CONSISTENCY item 4).

## Part B: Reference triage

Record checks by `verify_citations.py`.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [30] McLaughlin and Scott 1978 | theory basis | p. 2 | matches | none found | high |
| [33] Magesan et al. 2012 | method basis (IRB) | p. 5 | matches | none found | high |
| [34] Helsen et al. 2019 | method basis (character RB) | p. 5 | matches | none found | high |
| [35] Savich et al. 2017 | sole support, quasiparticle-photon mechanism | p. 6 | matches | none found | high |
| [32] Abraham et al. 2026 | basis of readout method | p. 3 | matches | none found | medium |
| [7] Grover et al. 2020 | apparatus design | p. 3 | matches | correction (2022) | medium |
| [20] Bunyk et al. 2014 | support for scalable flux memory | p. 1, 6 | matches | none found | medium |
| [18] Hart et al. 2021 | source of "near 10K" | p. 1 | matches (script flags the author initials only) | none found | medium |
| [10] Hu et al. 2026 | background on cryogenic flux DACs | p. 1 | matches | none found | low |

Background, low priority: [1]-[6], [8], [9], [11]-[17], [19], [21]-[29], [31], [36], [37]. Those with a DOI looked up here ([1]-[3], [8], [21], [22], [27], [37]) match; [5] was looked up with a DOI this review supplied that proved wrong, so it is not checked; the rest are not checked.

Incomplete citations: none found. Uncited work: none that the review can name with a specific expectation.
