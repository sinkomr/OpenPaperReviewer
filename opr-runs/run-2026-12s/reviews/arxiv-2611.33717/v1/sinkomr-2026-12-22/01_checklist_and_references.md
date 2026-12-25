# Checklist and reference triage

## Part A: Checklist

Techniques: XRD (supplement only), anomalous Hall and pulsed SOT switching, dc I-V critical currents in a perpendicular field (diode effect), lock-in second harmonic, a symmetry analysis with an edge-barrier model, pulsed write/read. Ad hoc items cover the critical-current diode, harmonics, the edge model and SOT writing. All core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1-3, 5 |
| P-3 | Is there a control where the effect should vanish, and are alternatives tested? | C-CONTROLS | Figs. 2, 3, S12 |
| P-4 | Are processing steps (Ic criterion, fits, peak extraction) described? | C-PROCESSING | Figs. 1-3, 5 |
| P-5 | Is the evidence in proportion to each claim, and do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do values and samples agree across text, figures and methods? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent devices and repeats stated? | C-STATISTICS | Figs. 2, 5 |
| P-8 | Is the true field at the sample known near zero (magnet remanence, trapped flux, history)? Benchmark: Kealhofer et al. [C-007]; for how a shifted pattern mimics a diode, Satchell et al. [C-006] | ad hoc | Fig. 2, field-free claim |
| P-9 | Does the edge-barrier model treat both edges for each current polarity? Benchmark: Hou et al. [C-001] | ad hoc | pp. 11-12 |
| P-10 | Are critical currents measured with a stated criterion, sweep rate and repeat statistics? (unverified judgement) | ad hoc | Fig. 2 |
| P-11 | Are harmonic coefficients compared at like field and checked for thermal signals? (unverified judgement) | ad hoc | Fig. 3 |
| P-12 | What fraction of the magnetization do the current pulses switch? Benchmark: Liu et al. [C-002] | ad hoc | Figs. 1e, 5b |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 29 Hou 2023 | theoretical basis of the edge-barrier model | pp. 3, 12 | matches | none | high |
| 32 Liu 2022 | basis for CoPt symmetry and field-free switching | p. 3 | matches | none | high |
| 31 Liu 2021 | same | p. 3 | matches | none | medium |
| 30 Gutfreund 2023 | stray field sets polarity | pp. 3, 13 | matches | none | medium |
| 24 Li 2026 | stray field, two-edge current superposition | pp. 2, 12, 13 | matches | none | medium |
| 17 He 2025 | second-harmonic method | p. 9 | matches | none | medium |
| 10 Cheng 2025 | superconducting-diode memory | pp. 2, 15 | matches | none | medium |
| 40-42 | GL boundary condition | p. 11 | match | none | medium (42 read) |

Background, low priority: 1-9, 11-16, 18-23, 25-28, 33-39. Records checked by DOI or arXiv identifier and match, except: 11, 38 not checked (no identifier to hand). Ref. 15 carries a correction (doi:10.1002/adma.202312070) [C-011] and ref. 18 carries a correction (doi:10.1038/s41563-022-01340-z) [C-012]; no claim depends on either alone.

No placeholder citations found. Relevant uncited work: Kealhofer et al. [C-007] and Satchell et al. [C-006]: the first on magnet remanence near zero, the second on self-field and sample remanence mimicking a zero-field diode in Josephson junctions.
