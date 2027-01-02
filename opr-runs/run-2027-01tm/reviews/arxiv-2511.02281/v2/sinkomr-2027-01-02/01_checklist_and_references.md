# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: MBE growth; RHEED, AFM, STEM; eight-band k·p calculation; dual-gated Corbino conductance and its temperature dependence; dual-gated Hall-bar transport in perpendicular field. Ad hoc items were written for structural characterization and for QSHI transport.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is scatter in the data in keeping with the noise, and fit quality shown? | C-STATISTICS 4 | Fig. 3d inset |
| P-2 | Can quoted derived numbers be recomputed, and are sizes and values consistent across the paper? | C-CONSISTENCY 1, 2 | pp. 3, 7-9 |
| P-3 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1-4 |
| P-4 | Do headline quantities carry uncertainties, propagated from fit choices? | C-UNCERTAINTY 1, 2 | Δ, λ, magnetoresistance ratios |
| P-5 | Is the calibration and loading of the electrical measurement described? | C-UNCERTAINTY 3 | p. 3, Fig. 4 |
| P-6 | Are processing and fitting steps described and robust? | C-PROCESSING 1, 3 | Fig. 3a, 3d |
| P-7 | Is the number of devices and wafers stated, and how shown data were chosen? | C-STATISTICS 1, 3 | all |
| P-8 | Is there a control where the claimed effect should be absent? | C-CONTROLS 1 | Fig. 4 |
| P-9 | Do conclusions match results in strength? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-10 | Do independent kinds of measurement support each headline claim? | C-EVIDENCE 2 | TRS protection |
| P-11 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3; C-EVIDENCE 1 | Sec. IV |
| P-12 | Are literature comparisons quantitative and correctly scoped? | C-EVIDENCE 4 | pp. 2-3, 9 |
| P-13 | Is coherence or defect density measured over a representative area (XRD maps, defect density, RHEED oscillations)? | ad hoc; benchmark: Akiho et al. 2016, which relates band structure to an inferred buffer strain state [C-005] | Sec. II |
| P-14 | Is bulk conductance negligible against edge conductance at the temperature and gate settings of the edge data? | ad hoc; benchmark [C-002], [C-003] | Secs. III, IV |
| P-15 | Is the activation gap fitted over a stated window, with saturating channels included? | ad hoc; benchmark [C-004] | Fig. 3d |
| P-16 | Is edge length dependence or a non-local signal shown before a coherence length is quoted? | ad hoc; benchmark [C-001], [C-006] | p. 9 |
| P-17 | Is time-reversal protection tested with in-plane and perpendicular fields, current and temperature dependence, and shown inversion? | ad hoc; benchmark [C-002], [C-003] | Sec. IV |

No core item was dropped; items on blinding and randomization (C-CONTROLS 2) do not apply to these measurements and were left out, as was data and code availability's code item (no analysis code is involved beyond the k·p calculation). Data availability is covered in Phase 5.

## Part B: Reference triage

Records were looked up with `verify_citations.py` (DOI); Refs. [14] and [20] were searched in Crossref by bibliographic query.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Du 2017 | main support for strain gap and for field response | pp. 2, 9 | matches | none found | high |
| [19] Li 2017 | sole support for "32 %"; comparison for field response | pp. 3, 9 | matches | none found | high |
| [8] Du 2015 | method for λ | p. 9 | matches | none found | high |
| [16] Irie 2020 | gap range | p. 2 | matches | none found | medium |
| [18] Akiho 2016 | gap range, indium range | pp. 2, 3 | matches | none found | medium |
| [17] Avogadri 2022 | gap range | p. 2 | matches | none found | medium |
| [9] Nichele 2016 | cited for tunability only; bears on alternatives | p. 2 | matches | none found | high |
| [21] Spanton 2014 | method for λ | p. 9 | matches | none found | low (with [8]) |

Background, low priority: [1]-[7], [10]-[13] match their records; [14] matches the Crossref record doi:10.1209/epl/i2001-00450-8 by journal, volume and page; [20] could not be resolved to a DOI (10.1063/1.4922060, constructed here, is not registered; a web search confirms an APL 106, 222101 (2015) article by these authors), so its record is not checked.

Incomplete citations: none found. Reference entries give no titles.

Uncited work: none that a verdict depends on.
