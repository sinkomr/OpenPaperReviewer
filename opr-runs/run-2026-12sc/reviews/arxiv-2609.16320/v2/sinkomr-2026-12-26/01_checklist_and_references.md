# Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for: tunneling and quantum-dot bias spectroscopy, proximity-effect length analysis, and Andreev conductance analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available for the main results? | C-AVAILABILITY | p. 7, Zenodo |
| P-2 | Do gaps, fit parameters and derived lengths carry uncertainties and say how they were obtained? | C-UNCERTAINTY | Figs. 3f, 4b, S8 |
| P-3 | Are offsets and calibrations described and carried through? | C-UNCERTAINTY | S1, Fig. 2 |
| P-4 | Is there a control in which the proximity feature is absent (field, position) for each gap? | C-CONTROLS | Figs. 2e, 3, 4 |
| P-5 | Are ordinary alternatives for each interpretation tested by measurement? | C-CONTROLS | Sec. results |
| P-6 | Is every processing step stated with parameters? | C-PROCESSING | S1 |
| P-7 | Do the features survive reasonable processing choices? | C-PROCESSING | Figs. 2f, S5 |
| P-8 | Is the evidence in proportion to each claim, with independent lines for headlines? | C-EVIDENCE | all |
| P-9 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Are values the same in text, figures, SI and data? | C-CONSISTENCY | all |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | Figs. 4b, S7, S8 |
| P-12 | Do separately labelled panels show different data? | C-CONSISTENCY | Figs. 3e, S10, S11 |
| P-13 | Is the number of devices and the unit of replication stated? | C-STATISTICS | all |
| P-14 | Are selections and exclusions of data disclosed? | C-STATISTICS | Fig. 2f, S5 |
| P-15 | Are resonances assigned to lead or dot states by a test that separates them (reservoir gating, field evolution relative to the diamond edge)? Benchmark: Escott et al. 2010. | ad hoc | Fig. 3e-g |
| P-16 | Is the induced-gap extraction rule applied uniformly to all traces? Benchmark: Jünger et al. 2019. | ad hoc | S4, S5 |
| P-17 | Does an Andreev conductance comparison use the mode degeneracy of the material and a measured normal-state conductance? Benchmarks: Beenakker 1992; Kjaergaard et al. 2016. | ad hoc | Fig. 2f |
| P-18 | Is a fitted velocity or length compared with an independent estimate at the same carrier density? Benchmark: McCann and Koshino 2013. | ad hoc | Fig. 4b, S7 |
| P-19 | Do the data discriminate between the candidate spatial laws? Benchmark: Cserti et al. 2002; Melsen et al. 1996. | ad hoc | Fig. 4b |

No core card was dropped. The "protection against expectation" part of C-CONTROLS has no blinding to apply to; it is covered by P-14.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Jünger 2019 | basis of the method; support for S-QD-N reading | p. 1, 5 | matches | none found | high |
| [57] Escott 2010 | support for assigning resonances to the lead | p. 6 | matches | none found | high |
| [59] Melsen 1996, [60] Cserti 2002 | theoretical basis of 1/x law | p. 6 | matches | none found | high |
| [55] Beenakker 1992, [56] Kjaergaard 2016 | basis of Andreev formula; comparison for excess conductance | p. 5 | matches | none found | high |
| [42] Li 2020, [53] Moriya 2020 | comparison gaps; p-doping | p. 3, 4 | matches ([53] title holds markup) | none found | medium |
| [58] Möller 2023 | valley g-factor comparison | p. 6, S8 | matches | none found | medium |
| [61] Natterer 2016, [62] Ganguli 2022 | precedent for exponential fit | p. 6 | matches | none found | medium |
| [63], [64] (arXiv 2026) | related work | p. 6 | matches | none found | medium |
| [54] Gani 2019 | possible origin of small gap | p. 4 | matches | none found | low |
| [1] Wang 2024 | background: proximity over hundreds of nm | p. 1 | matches | none found | low |

Background, low priority, records and notices checked by `verify_citations.py`: the remaining references. Field differences it reported: [22] first author (diacritic), [30], [31], [35] year (online against issue year). No retraction or correction was reported for any reference.

Incomplete or placeholder citations: none. Uncited work: none named. The Supporting Information has its own reference list [1]-[7]; [7] is main-text [58].
