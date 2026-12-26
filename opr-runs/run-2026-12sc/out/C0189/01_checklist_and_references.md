# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: coupler spectroscopy with a circuit-model fit; conditional Ramsey (ZZ); swap oscillations (exchange); single- and two-qubit interleaved randomized benchmarking (IRB); Lindblad simulation; multi-mode Hamiltonian calculations. Ad hoc items are written for the circuit model, ZZ/exchange, IRB and leakage.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (fits, τ_eff, pulse optimisation) described well enough to redo? | C-AVAILABILITY | Secs. III, IV, App. D |
| P-3 | Do headline and plotted quantities carry uncertainties? | C-UNCERTAINTY | Table I, II, Fig. 2 |
| P-4 | Are fit and model uncertainties carried into derived values (α_c, collision clearance, simulated fidelities)? | C-UNCERTAINTY | App. D, Sec. V |
| P-5 | Are flux axis, pulse amplitude and phase calibrations described? | C-UNCERTAINTY | Fig. 2, App. D |
| P-6 | Is there a comparison in which each effect should be absent or different (coupler idle vs gate, individual vs simultaneous)? | C-CONTROLS | Secs. III, IV |
| P-7 | Are alternative explanations tested by measurement? | C-CONTROLS | Secs. III, IV C |
| P-8 | Are processing steps from raw data to ζ, g_eff and fidelities described, and raw data shown? | C-PROCESSING | Fig. 2, 3 |
| P-9 | Is each conclusion no stronger than a specific result? | C-EVIDENCE | abstract, Sec. VI |
| P-10 | Do independent measurements agree on each headline (RB vs direct scans, model vs data)? | C-EVIDENCE | Secs. III, IV |
| P-11 | Are any values beyond established limits? | C-EVIDENCE | Tables I, II |
| P-12 | Do values agree between text, tables, figures and captions? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed from the stated inputs? | C-CONSISTENCY | Eqs. (2), (C18), (8), (9) |
| P-14 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 1–4 |
| P-15 | Are separately presented measurements distinct data? | C-CONSISTENCY | Fig. 3 |
| P-16 | Are numbers of sequences, shots and repeated cooldowns stated? | C-STATISTICS | Sec. IV |
| P-17 | Does the data scatter match the stated uncertainties? | C-STATISTICS | Fig. 3 |
| P-18 | Circuit model: is the coupler anharmonicity given at the bias where it is used, not only at half flux? | ad hoc (C-003, C-005) | Secs. II, III, V |
| P-19 | ZZ and exchange: are both reported, with values, at the operating bias, and do they agree with the Hamiltonian with the stated parameters? | ad hoc (C-004) | Sec. III B |
| P-20 | IRB: are the assumptions and systematic bounds of the interleaved estimate addressed? | ad hoc (C-001) | Sec. IV B |
| P-21 | Is leakage measured for a gate that passes through non-computational states? | ad hoc (C-002) | Sec. IV |
| P-22 | Error budget: are dephasing times reported and included? | ad hoc (unverified judgement) | Sec. IV C |

No core card was dropped. C-CONTROLS item on randomisation and blinding does not apply beyond the random Clifford sequences of RB.

Benchmarks: C-001 Magesan et al. 2012 (IRB); C-002 Wood and Gambetta 2018 (leakage RB); C-003 Yan et al. 2016 (C-shunt flux qubit); C-004 Chu and Yan 2021 (ZZ perturbation theory); C-005 Heunisch et al. 2023 (C-shunt coupler proposal).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on all 58 references (all carry a DOI or arXiv identifier) on 2026-12-26: 55 match; [12], [13] and [51] were flagged only on the first author (collaboration names and a diacritic), which is a formatting difference. Notices: [13] has a published correction (doi:10.1038/s41586-026-10559-8); it is background here. The script also reported correction notices on [19] and [27].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] Heunisch 2023 | theoretical basis of a C-shunt coupler for ZZ suppression | p. 1 | matches | high |
| [39] Yan 2016 | basis of the C-shunt anharmonicity claim and circuit model | pp. 1, 2, 10 | matches | high |
| [22] Xu 2020 | TTT comparison value −370 MHz | p. 7 | matches | high |
| [26] Stehlik 2021 | comparison value −140 MHz | p. 7 | matches | medium |
| [50] Magesan 2012 | basis of the CZ fidelity estimator | p. 6 | matches | high |
| [19] Chu and Yan 2021 | source of the ZZ perturbation terms | p. 11 | matches; correction notice | high |
| [55] Wood and Gambetta 2018 | basis of the leakage-model fit | p. 6 | matches | medium |
| [57] Zhao 2026 | fabrication procedure | p. 9 | matches | low |
| [20], [28], [40] | prior experiments with C-shunt elements | p. 1 | match | low |

Background, low priority (records match apart from the formatting flags above): [1]–[18], [21], [23]–[25], [27], [29]–[38], [42]–[49], [51]–[54], [56], [58].

Incomplete or placeholder citations: none found.

Uncited relevant work: none that this review can name from a source opened in this run.
