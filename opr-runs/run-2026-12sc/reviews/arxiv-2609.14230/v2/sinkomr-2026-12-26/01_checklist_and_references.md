# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: two-tone spectroscopy and Cooper-pair-box fitting; Rabi control; T1/Ramsey/echo time-domain statistics; offset-charge and parity monitoring; vdW heterostructure fabrication. Ad hoc items were written for time-domain coherence, offset-charge monitoring and merged-element participation. All core cards apply. Dropped from them: blinding and randomization (C-CONTROLS 2), not meaningful for this kind of device measurement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | p. 19, p. 5–12 |
| P-2 | Do reported quantities carry uncertainties and calibration? | C-UNCERTAINTY | Table 1, Fig. 3 |
| P-3 | Are there controls, such as the on-chip Al transmon? | C-CONTROLS | Fig. 1D, Fig. 3 |
| P-4 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | Fig. 4, p. 12 |
| P-5 | Are processing and fitting steps described? | C-PROCESSING | Fig. 3, Sec. 6 |
| P-6 | Do evidence and conclusions match in scope? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are samples, values and counts consistent everywhere? | C-CONSISTENCY | whole paper |
| P-8 | Do quoted numbers follow from the stated inputs and figures? | C-CONSISTENCY | Table 1, Fig. 2, p. 8 |
| P-9 | Is the number of devices stated, with choice of device and traces? | C-STATISTICS | p. 5, Fig. 3 |
| P-10 | Are coherence times given as distributions over time and thermal cycles, all cooldowns disclosed? (benchmark: Burnett et al., C-010; Schlör et al., C-014) | ad hoc | Fig. 3D–G |
| P-11 | Is Ramsey/echo analysis consistent with the 2T1 limit and the noise model? (benchmark: Krantz et al., C-016) | ad hoc | p. 8–10 |
| P-12 | Is the offset charge monitored in situ and compared with the calculated dispersion? (benchmark: Koch et al., C-006; Serniak et al., C-007) | ad hoc | Fig. 4 |
| P-13 | Is the capacitance budget and energy participation of the junction shown? (benchmark: Wang et al., C-002; Mamin et al., C-011) | ad hoc | p. 3, p. 13 |

## Part B: Reference triage

Record checks by `verify_citations.py` (DOIs supplied from the reviewer's knowledge where the paper prints none). All 41 records exist as cited (ref. 12 at doi:10.1103/3ssz-jjt6; ref. 14 matches, the script's first-author flag being an apostrophe in "D'Elia"). Notices: corrections on refs. 15, 16 and 35; no retraction found.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 2 | theoretical basis (transmon charge dispersion) | p. 10 | matches | high |
| 10 | main support: hBN loss, participation, footprint | p. 3, 5 | matches | high |
| 11 | co-support for tan δ < 10⁻⁵ | p. 3 | matches | high |
| 13 | prior all-vdW qubit, novelty context | p. 2, 3 | matches | high |
| 14 | prior vdW qubit | p. 2 | matches | medium |
| 23 | source of a number (oxide loss) | p. 3 | matches | medium |
| 25 | merged-element basis | p. 3 | matches | medium |
| 31 | Hamiltonian, parity | p. 7, 10 | matches | medium |
| 35 | cooldown-to-cooldown variability | p. 10 | matches; correction | high |
| 36, 37 | cooldown-to-cooldown variability | p. 10 | matches | medium |
| 40 | parity-induced dephasing | p. 10 | matches | medium |
| 41 | resonator temperatures | p. 12 | matches | high |
| 12 | merged-element with vdW junctions | p. 3 | matches | medium |

Background, low priority (records match): 1, 3–9, 15–22, 24, 26–30, 32–34, 38, 39. Ref. 30 is used here as a checklist benchmark.

Incomplete or placeholder citations: none found in the main text.

Relevant work not cited: none that a finding rests on. Bland et al. (ref. 8) is cited; it is used in this review as a current benchmark for transmon quality factor.
