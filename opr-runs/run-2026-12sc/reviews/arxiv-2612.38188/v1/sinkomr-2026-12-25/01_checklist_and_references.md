# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: circuit-QED spectroscopy and vacuum Rabi calibration; bus T1/Ramsey; pulsed state transfer; Lindblad modelling. Ad hoc items are written for state transfer and modelling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available under an identifier? | C-AVAILABILITY | p.6 |
| P-2 | Are uncertainties given on headline quantities and carried through? | C-UNCERTAINTY | Figs. 2, 3 |
| P-3 | Is readout calibration described? | C-UNCERTAINTY | P_S, P_R, P' |
| P-4 | Is there a comparison isolating the claimed cause (joint material, detuning mechanism, reconnection)? | C-CONTROLS | abstract |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | detuning gain |
| P-6 | Are processing and fit steps described and robust? | C-PROCESSING | Fig. 3c, 3h |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree between sections and can they be recomputed? | C-CONSISTENCY | all |
| P-9 | Are replication and scatter stated? | C-STATISTICS | Fig. 3d |
| P-10 | Are the model's parameters taken from independent measurements, and which are fitted? | ad hoc (benchmark: Burkhart et al., PRX Quantum 2, 030321, where detuning dynamics are compared with loss-limited expectations) | Fig. 3 |
| P-11 | For a tunable-frequency qubit, is the change of dephasing with operating frequency (flux noise) measured when frequency is the control variable? | ad hoc (benchmark: Hutchings et al., arXiv:1702.02253) | Fig. 3 |
| P-12 | For a demountable joint, are remount cycles measured? | ad hoc (benchmark: Mollenhauer et al., arXiv:2407.16743, App. D) | title, abstract |

No core card was dropped. Item 2 of C-CONTROLS (blinding, randomisation) does not plainly apply.

## Part B: Reference triage
Record checks by scripts/verify_citations.py.

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| [7] Kurpiers 2018 | comparison (loss) | matches | none reported | high |
| [9] Zhong 2021 | comparison (mode lifetime), prior link | matches | none reported | high |
| [11] Mollenhauer 2025 | prior demountable benchmark | matches | none reported | high |
| [12] Huang | prior demountable benchmark | arXiv:2512.24926 matches; journal citation not checked | none reported | medium |
| [14] Wang & Clerk 2012 | basis of hybrid protocol and dark-state argument | matches | none reported | high |
| [16] Burkhart 2021 | detuned protocol; S2 bus population | matches | none reported | high |
| [23] Sundaresan 2026 | independent demonstration | matches | none reported | high |

Background, low priority (all records checked match): [1]-[6], [8], [10], [13], [15], [17], [18], [19], [20]-[22], [24].

Incomplete citations: the Data availability placeholders "[repository name]" and "[DOI]". No missing entry found in the reference list.

Relevant work not cited: none established as necessary. Niu et al., Nat. Electron. 6, 235 (2023), arXiv:2302.02751, links five four-qubit modules with wire-bonded Al cables; it is not demountable and is noted only as context.
