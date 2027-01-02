# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (dropped: C-STATISTICS item 2, no significance tests are made; C-CONTROLS item 2, blinding does not apply to band mapping).

- P-1 (C-AVAILABILITY 1): Are the data available? All results.
- P-2 (C-AVAILABILITY 2): Is the analysis and calculation detail enough to repeat? DFT, FFT filtering.
- P-3 (C-CONSISTENCY 1): Same samples and values everywhere?
- P-4 (C-CONSISTENCY 2): Do recomputable numbers agree? Q in π/a, node energies.
- P-5 (C-CONSISTENCY 3): Do figures show what the text says?
- P-6 (C-CONSISTENCY 4): Do separate panels show separate data? (Fig. 3c reuses Fig. 1c, stated.)
- P-7 (C-CONTROLS 1): Is there a comparison where the effect should be absent? Replicas above TN; bulk-sensitive SX data.
- P-8 (C-CONTROLS 3): Are ordinary alternatives for each interpretation tested by measurement?
- P-9 (C-EVIDENCE 1, 2): Is there more than one independent line of evidence per headline claim?
- P-10 (C-EVIDENCE 3): Are conclusions matched to results?
- P-11 (C-EVIDENCE 4): Is any value beyond established limits?
- P-12 (C-PROCESSING 1): Is every processing step described?
- P-13 (C-PROCESSING 2, 3): Are raw data shown and features robust to processing (contrast enhancement, FFT filter)?
- P-14 (C-STATISTICS 1, 3): Number of samples and cleaves; selection of shown data.
- P-15 (C-STATISTICS 4): Is scatter consistent with the method (Fig. 1h peak positions)?
- P-16 (C-UNCERTAINTY 1–3): Uncertainties and calibration of energies, momenta, Q.

Ad hoc items (techniques: ARPES identification of surface states; topological nodal-line analysis; magnetic band folding).

- P-17 (ad hoc): Is the surface-state assignment based on hν independence and location in a projected bulk gap? Benchmark: Chan et al., arXiv:1510.02759, gives the bulk-boundary correspondence for drumhead states [C-001].
- P-18 (ad hoc): Does the calculated Berry/Zak phase region match where the drumhead state is claimed? Benchmark: C-001.
- P-19 (ad hoc): Is the surface termination established independently of the fit to the calculation (core levels, STM)? Benchmark: unverified judgement.
- P-20 (ad hoc): Does the replica wave vector match the magnetic structure of the phase at the measurement temperature? Benchmark: Moya et al. 2022 [C-002]; Vibhakar et al. 2023 [C-003].
- P-21 (ad hoc): Are known competing orders (CDW) and surface reconstructions considered? Benchmark: Vibhakar [C-003]; Li et al., arXiv:2509.04742 [C-004].

## Part B: Reference triage

Record checks: every entry with a locatable identifier (refs 1–36 and 38–53) was looked up with verify_citations.py in this run: 51 match; [36] differs only in that the reference text gives no year. Ref [37] is the supplementary material itself (no record). DOIs not printed in the paper were supplied by the reviewer. Notices: [35] has a publisher correction (2024) on its record; [5] has a published erratum (doi:10.1103/PhysRevLett.110.209902). Neither is relied on for a claim beyond background.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Lei 2023 | theoretical basis: nodal line in the family; MR value | pp.3, 5 | matches | none found | high |
| [39] Moya 2022 | magnetic order, Q, helical schematic | Fig. 4, p.7 | matches (author list in paper is cut short) | none found | high |
| [40] Vibhakar 2023 | magnetic order, Q | Fig. 4, p.7 | matches | none found | high |
| [20] Hurst 2015 | prediction of charged skyrmions | pp.2, 7 | matches | none found | high |
| [21] Andrikopoulos 2016 | same | pp.2, 7 | matches | none found | high |
| [36] Li 2025 | prior ARPES; EuAl4 surface reconstruction | p.3 | matches | none found | high |
| [34] Eaton 2024 | prior ARPES; EuAl4 termination | p.3 | matches | none found | medium |
| [24] Moya 2023 | THE across composition; candidate | pp.2, 3 | matches | none found | medium |
| [26] Takagi 2022 | EuAl4 skyrmions | pp.3 | matches | none found | medium |
| [38] Stavinoha 2018 | Ga/Al ordered structure | p.4 | matches | none found | medium |
| [30] Arai 2026 | nesting origin; SX data | pp.3, 6 | matches | none found | medium |

Background, low priority (records match): [1]–[19], [22], [23], [25], [28], [29], [31]–[33], [35], [41]–[53].

Incomplete citations: [37] "(URL)". Relevant work not cited: none beyond what is already in the list; [39] and [40] report a CDW and, for the low-temperature phase, a cycloid, which the text does not mention.
