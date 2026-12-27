# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: polarization-resolved Raman scattering (items written), temperature-dependent Raman (items written), DFT phonon calculation with spin-lattice Berry curvature (items written), magnetization and THz absorption (imported from [61], no items).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.13 |
| P-2 | Do quoted quantities carry uncertainties, carried into comparisons? | C-UNCERTAINTY | Table I, Fig. 1c |
| P-3 | Is there a control where the effect should be absent (cleaner sample)? | C-CONTROLS | activation claim |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | 266 cm-1 assignment |
| P-5 | Are processing steps described and raw data shown? | C-PROCESSING | Fig. 1, S1 |
| P-6 | Is the evidence proportionate to each claim? | C-EVIDENCE | headlines |
| P-7 | Are there independent lines of evidence? | C-EVIDENCE | 266 assignment |
| P-8 | Are values and lists consistent across text, figures, SI? | C-CONSISTENCY | whole |
| P-9 | Are replication and scatter adequate? | C-STATISTICS | Fig. 1c, 2 |
| P-10 | Do XX, XY, RR, RL intensities obey the tensor relations of the assigned symmetry? Benchmark: polarization decomposition used in [61] [C-002] | ad hoc | Fig. 1c |
| P-11 | Is resonance tested by excitation-energy dependence, the known route to antisymmetric vibrational scattering [C-003]? | ad hoc | activation |
| P-12 | Is a defect-activated mode compared across defect concentrations [C-002]? | ad hoc | activation |
| P-13 | Is the onset temperature taken from fitted intensity and width, not visibility? Benchmark: integrated-area analysis in [61] [C-002] | ad hoc | Fig. 2 |
| P-14 | Are calculated PAM values given and consistent with site symmetry [C-001]? | ad hoc | Fig. 3 |
| P-15 | Is the calculated effect of the method (strain, U, Berry curvature) on frequencies and PAM stated [C-001]? | ad hoc | Table I |

No core card was dropped; randomization and blinding (part of C-CONTROLS) do not apply.

## Part B: Reference triage

Record checks were run with verify_citations.py on all references with a DOI or arXiv identifier. No notice was reported for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [61] Wu et al., arXiv:2609.00801 | sole support for vacancies, defect modes, TN | p.6, 10, 12 | matches | high |
| [64] Ren et al., PRX 2024 | theoretical basis; PAM framework | p.9, 10 | matches | high |
| [49] Spiro & Strekas 1972 | resonance route to antisymmetric tensor | p.3 | matches | medium |
| [47] Placzek 1934, [48] Hayes & Loudon | selection rules | p.3, 22 | not checked (book) | medium |
| [52] Huang 2020 | antisymmetric tensor under time-reversal breaking | p.3 | matches | medium |
| [56] Shim 2004 | frequency comparison | p.5 | matches | medium |
| [58] Samuelsen 1969 | magnon energies | p.6 | not checked (no DOI) | medium |
| [62], [63] | comparison frequencies | Table I | [62] not checked; [63] matches | low |
| [65], [73], [77] | method basis | p.10, 13, 23 | matches | low |

Background, low priority: all other references. [1]-[46], [50], [51], [55], [57], [59], [60], [66]-[68], [70]-[72], [76], [78] with identifiers match; [45] is cited without a year; [22], [39], [42], [47], [48], [53], [54], [58], [62], [69], [74], [75] have no identifier extracted and were not checked.

Incomplete citations: [45] has no year. No placeholders found.

Relevant uncited work: none named.
