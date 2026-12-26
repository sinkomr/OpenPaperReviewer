# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: pulsed-gate time-domain control with rf quantum-capacitance readout of a quantum-dot parity qubit; microscopic-model simulation with quasistatic noise. Ad hoc items (P-17 to P-21) cover both.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available with identifiers? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis reproducible from code or description? | C-AVAILABILITY | Methods VI |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Fig. 2, 3, ED7 |
| P-4 | Are uncertainties propagated into derived quantities and model comparisons? | C-UNCERTAINTY | Fig. 2c,d, 3b |
| P-5 | Are calibrations (lever arms, pulse amplitudes, phase) described? | C-UNCERTAINTY | Methods V, VII |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 2e, 4 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Fig. 3, 4 |
| P-8 | Is every processing step described? | C-PROCESSING | Methods IV–VI |
| P-9 | Do features survive processing choices and are raw data available? | C-PROCESSING | Zenodo |
| P-10 | Is evidence proportionate for tier-3 claims, with independent lines? | C-EVIDENCE | abstract |
| P-11 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-12 | Are conditions and values consistent across sections? | C-CONSISTENCY | whole paper |
| P-13 | Can quoted numbers be recomputed from the data? | C-CONSISTENCY | Fig. 2, 3, ED7 |
| P-14 | Do figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | all figures |
| P-15 | Are the number of devices, repetitions and choice of examples stated? | C-STATISTICS | Methods |
| P-16 | Is scatter in keeping with quoted error bars? | C-STATISTICS | Fig. 2d, 3b, ED7m |
| P-17 | Is control about two axes shown (or only one)? Benchmark: two-axis control in the roadmap proposal [C-002]. | ad hoc | Fig. 2, 3 |
| P-18 | Are coherence times beyond driven decay (Ramsey) measured? Benchmark: proposed Rabi and Ramsey protocol [C-003]. | ad hoc | Fig. 2d |
| P-19 | Is the even/odd frequency difference used with its uncertainty as a measure of Majorana overlap? Benchmark: [C-002]. | ad hoc | Fig. 3b,h |
| P-20 | Is single-dot versus two-dot detuning interpreted with the quadratic-protection rule? Benchmark: [C-001]. | ad hoc | Fig. 4 |
| P-21 | Is the noise model tested against data it was not tuned on? Benchmark: unverified judgement. | ad hoc | ED10, ED11 |

No core card dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Leijnse & Flensberg 2012 | theoretical basis: poor man's Majoranas, protection | abstract, p. 2, 4, 8 | matches (doi:10.1103/PhysRevB.86.134528) | none | high |
| [6] Tsintzis et al. 2024 | theoretical basis: qubit Hamiltonian, even/odd test | abstract, p. 2, 6, 9 | matches (doi:10.1103/PRXQuantum.5.010323) | none | high |
| [8] Pan et al. 2025 | basis of dephasing interpretation; readout | p. 2, 6, 9 | matches (doi:10.1103/PhysRevB.111.075416) | none | medium |
| [27] van Loo et al. 2026 | readout method | p. 3, 4, 22, 24 | matches (doi:10.1038/s41586-025-09927-7) | none | medium |
| [4] Dvir et al. 2023 | minimal chain realisation | p. 3, 4, 8 | matches | none | low |

Background, low priority (identifiers were supplied by this review from the printed venue data, as the paper prints none): [1, 2, 5, 7, 9–23, 25, 26, 29–40, 42–44, 46, 47, 49] match; [24] matches and carries a correction notice on the record (it supports only the tunability of the couplings); [28, 41, 45, 48] not checked (no printed identifier, and the lookup with identifiers built by this review found no record).

- Incomplete or placeholder citations: none seen.
- Relevant work not cited: none that a claim turns on. Later theory by some of the same authors, arXiv:2610.17198 [C-005], post-dates the first version and discusses these data.
