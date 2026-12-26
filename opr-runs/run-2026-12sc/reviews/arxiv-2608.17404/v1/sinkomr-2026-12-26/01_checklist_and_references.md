# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques the paper's headline rests on: Josephson critical-current and diode measurements versus axial flux; local and nonlocal tunnel spectroscopy; end-to-end correlation of zero-bias features. Ad hoc items are written for all three. No core card dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available with an identifier? | C-AVAILABILITY | p.8 |
| P-2 | Do quantities carry uncertainties and are processing uncertainties carried through? | C-UNCERTAINTY | Figs 1, 3, 4 |
| P-3 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | global signatures, ZBPs |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-5 | Is every processing step (derivatives, circuit correction, offset) described and is the result robust to it? | C-PROCESSING | Figs 4, S3, nonlocal |
| P-6 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | p.5 |
| P-7 | Do values, units and statements agree across text, captions, figures and SM? | C-CONSISTENCY | all |
| P-8 | Is the number of independent units stated (devices, gate points)? | C-STATISTICS | Figs 4, S3 |
| P-9 | Do the tunnel junctions satisfy a tunnelling condition (G well below e²/h)? Benchmark: unverified judgement (basic transport theory) | ad hoc (spectroscopy) | Figs 1-4, S1-S3 |
| P-10 | Do flux-periodic Ic and diode signatures distinguish a topological junction from a trivial two-path interferometer? Benchmark: Souto, Leijnse, Schrade, arXiv:2205.04469 | ad hoc (interferometry) | Figs 1-3 |
| P-11 | Is a correlation statistic compared with the value expected for independent ends? Benchmark: unverified judgement (basic probability) | ad hoc (correlation) | Figs 4, S3 |
| P-12 | Are zero-bias features reproducible as peaks, and compared with known trivial mechanisms? Benchmark: Valentini et al., arXiv:2008.02348 | ad hoc (spectroscopy) | Figs 1, 4 |

## Part B: Reference triage
Record checks were run with verify_citations.py on the references with identifiers.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Nikodem et al. arXiv:2412.07993 | theoretical basis, platform, bulk-free supercurrent | pp.2-3, 8, SM | matches (year in entry is 2025, record 2024) | none found | high |
| [28] Nikodem et al., Sci. Adv. 11, eadw4898 | diode effect basis and comparison | pp.2-3 | matches | none found | high |
| [2] Fu and Kane, PRL 100, 096407 | theoretical basis | pp.1-2 | matches | none found | high |
| [11] Valentini et al., Science 373, 82 | trivial ZBPs | p.1 | matches | none found | medium |
| [12] Hess et al., PRL 130, 207001 | disorder/trivial nonlocal signatures | pp.1, 4 | matches | none found | medium |
| [3] Arakane et al., Nat. Commun. 3, 636 | numbers: 300 meV gap, Fermi velocity | pp.1, 5 | matches | none found | medium |
| [36] Feng et al., Nat. Phys. 21, 708 | nonlocal analysis method | p.7 | matches | none found | low |
| SM[2] Martinez et al. arXiv:2104.02671 | circuit correction method | SM | matches | none found | low |

Background (low), records matching: [1], [4]-[8], [14], [15], [23]-[27], [34], [35], [37]. [9] matches and carries an expression of concern (doi:10.1126/science.abl5286) and a correction; the paper's entry states the concern and no claim leans on it alone. [13] and [29] carry corrections. [10]: the record's first author is "Microsoft Azure Quantum", not Aghaee (form of the author list). [22] matches by identifier, but the current arXiv title differs from the one cited. [16]-[20], [30]-[33]: no identifier supplied here; not checked (background).

Incomplete citations: [4] has no volume or page. The Zenodo sentence on p.8 is duplicated and garbled.
Relevant work not cited: Souto, Leijnse and Schrade, "The Josephson diode effect in supercurrent interferometers", arXiv:2205.04469, which shows a diode effect in a trivial two-junction interferometer with higher harmonics, vanishing and changing with flux at multiples of half a flux quantum.
