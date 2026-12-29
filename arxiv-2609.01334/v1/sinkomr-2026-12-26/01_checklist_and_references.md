# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and code behind the figures available, with an identifier? | C-AVAILABILITY 1-2 | p. 8 |
| P-2 | Does each headline quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1-2 | Fig. 2, abstract |
| P-3 | Are flux, timing and assignment calibrations described? | C-UNCERTAINTY 3 | Figs. 2-4 |
| P-4 | Is there a control in which the claimed effect is absent (coherence without FQ; no preparation)? | C-CONTROLS 1 | Figs. 2, 3 |
| P-5 | Are ordinary alternatives tested (heralding, thermal population, mis-assignment)? | C-CONTROLS 3 | Fig. 2 |
| P-6 | Are processing steps (FFT, alias unfolding, deconvolution, fits) described? | C-PROCESSING 1-3 | Fig. 3, S2 |
| P-7 | Do abstract claims match specific results at the same scope? | C-EVIDENCE 3 | abstract, discussion |
| P-8 | Do headline claims rest on more than one kind of measurement, and exceed established values with evidence to match? | C-EVIDENCE 1, 2, 4 | abstract |
| P-9 | Are values and labels consistent between text, captions and figures? | C-CONSISTENCY 1-3 | whole paper |
| P-10 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Appendix C |
| P-11 | Are sample size, shots, exclusions and choice of representative devices disclosed? | C-STATISTICS 1, 3 | Fig. 2 |
| P-12 | Does the scatter fit the measurement noise? | C-STATISTICS 4 | Fig. 4B |
| P-13 | Is readout time defined to include every step needed to get the result (ramp, amplification, integration) and reset? | ad hoc, readout: Walter et al. 2017, doi:10.1103/PhysRevApplied.7.054020 | abstract, Fig. 4 |
| P-14 | Is the assignment fidelity given per prepared state, with the preparation and any pre-selection stated? | ad hoc, readout: Walter et al. 2017 | Fig. 2 |
| P-15 | Is a speed record compared with the fastest published readout at similar fidelity? | ad hoc, readout: Spring et al. 2025, doi:10.1103/PRXQuantum.6.020345; Walter et al. 2017 | abstract |
| P-16 | Is the adiabatic/non-adiabatic error analysis consistent with the Landau-Zener formula? | ad hoc, adiabatic passage: Zener 1932, doi:10.1098/rspa.1932.0165 (not read; checked here by derivation, so unverified judgement as a source) | p. 3, Appendix C |
| P-17 | Is the persistent-current amplification chain demonstrated on the signal it is meant to read? | ad hoc, QFP readout: Grover et al. 2020, doi:10.1103/PRXQuantum.1.020314 | Fig. 4 |

Techniques with ad hoc items: single-shot qubit readout, adiabatic passage, QFP amplification. Core-card items dropped: C-CONTROLS 2 (blinding and randomisation do not apply to these device measurements); C-CONSISTENCY 4 (no two panels are presented as separate measurements of the same trace).

## Part B: Reference triage

Records were checked with `verify_citations.py`; DOIs were supplied by the reviewer because the paper prints none.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [4] Walter 2017 | benchmark: readout speed state of the art | p. 1, p. 7 | matches | none found | high |
| [5] Spring 2025 | benchmark: readout speed | p. 1 | matches | none found | high |
| [11] Jordan 2026 | sole support: SFQ control still needs a microwave tone | p. 1 | not checked with a DOI (none supplied); same work confirmed as arXiv:2503.09879 | none found | high |
| [12] Grover 2020 | basis of the QFP readout chain | p. 2, p. 5-6 | matches | the registry lists a "correction" record under the same DOI; no separate correction notice with a stated reason was found | high |
| [13] Ballard patent | sole support: ADC that digitises the signal | p. 1-2, p. 6-7 | matches (patent front page) | none found | high |
| [30] Martinis 2005 | TLS density and coupling strengths | p. 10 | matches | none found | medium |
| [31] Zanuz 2025 | TLS density comparison | p. 10 | matches (registry first author "Colao Zanuz") | none found | medium |
| [32] Wolff 2026 | path to fewer TLS | p. 11 | matches | none found | medium |
| [14] Wei 2008 | names the RAP technique | p. 1 | matches | none found | medium |
| [10] Liu 2023 | SFQ control context | p. 1 | matches | none found | medium |

Background, low priority: [1]-[3], [6]-[9], [15]-[29]. All records with a DOI supplied matched except: [6] flagged on first author only (collaboration author "Google Quantum AI"); [25] the DOI first tried was not registered (the reviewer's guess was wrong; a web search shows 10.1038/s41928-022-00729-7, volume and pages as cited). [16], [18], [20], [22], [26] were not checked.

Incomplete citations: none. Numbering slip: Fig. S2 caption cites [26-28] where the Lindblad and Gorini-Kossakowski-Sudarshan papers are [28, 29].

Relevant work not cited, which a reader would expect beside the speed, amplifier and microwave-free claims:
- Sunada et al., arXiv:2202.06202: 40 ns dispersive readout at 99.1% fidelity.
- Chen et al., arXiv:2208.05879: 99.5% assignment fidelity in 140 ns without a quantum-limited amplifier.
- Zhang et al., arXiv:2002.10653: single-qubit gates using flux pulses only (reset and readout there use microwave drives).
