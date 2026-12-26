# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS 2 (randomization/blinding) and C-STATISTICS 1–2 in their sample-population sense (kept only as "number of crystals and reflections"); C-CONSISTENCY 4 has no repeated-panel concern beyond the maps.

Techniques that matter to the headline: single-crystal neutron diffraction with symmetry-based magnetic refinement; magnetometry; specific heat and resistivity; symmetry analysis for Hall responses. Ad hoc items are written for the first, second and fourth.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and refinement files available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the refinement described well enough to repeat? | C-AVAILABILITY 2 | pp. 6, 13–15 |
| P-3 | Are samples, values and units the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | pp. 12, 15, 17, 19 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 5, 6 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Cr4 role |
| P-7 | Is each alternative excluded by a measurement? | C-CONTROLS 3 | single-q vs triple-q |
| P-8 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | triple-Q, moment, Cr4 |
| P-9 | Are there independent lines of evidence? | C-EVIDENCE 2 | triple-Q |
| P-10 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-11 | Does any value exceed established limits or literature? | C-EVIDENCE 4 | 3.91 µB, Cp |
| P-12 | Is each processing step described and robust? | C-PROCESSING 1, 3 | integration, refinement |
| P-13 | Are uncertainties given and propagated? | C-UNCERTAINTY 1, 2 | moments, γ, β, angles |
| P-14 | Are calibrations and normalizations stated? | C-UNCERTAINTY 3 | χ, Cp |
| P-15 | Are analysis choices and rejected models disclosed? | C-STATISTICS 3 | model search |
| P-16 | Are agreement factors (R, χ², reflection and parameter counts) and refinement constraints reported for the accepted and rejected magnetic models? | ad hoc; practice example: Cao et al. 2019, which reports RF and χ² (C-002) | pp. 12–15 |
| P-17 | Is multi-q distinguished from multi-domain single-q by something other than powder-equivalent intensities, such as a time-reversal-odd quantity not otherwise explained? | ad hoc; Park et al. 2023 (C-001) | p. 14 |
| P-18 | Are the refined moments consistent with magnetization along both axes and with literature moments? | ad hoc; C-002, C-003 | Fig. 2, Table 2 |
| P-19 | Does the Hall-symmetry argument agree with the magnetic point group's allowed AHC components? | ad hoc; Suzuki et al., arXiv 2016 (C-007) | pp. 17, 20–21 |
| P-20 | Is the order parameter of each propagation vector shown against temperature? | ad hoc; unverified judgement (standard neutron practice) | p. 6, Fig. 5 |

## Part B: Reference triage

Record checks were made through DOI and arXiv lookups (verify_citations.py, Crossref, OpenAlex). The paper's reference list gives no DOIs; the DOIs used were supplied by the reviewer and accepted only where authors and year agreed.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Cao 2019 | comparator composition; prior FM structure | pp. 7, 9, 12, 18 | matches | none found | high |
| [25] Park 2023 | theoretical basis of the single-q vs triple-q argument | pp. 4, 14, 16 | matches | none found | high |
| [14] Wang 2019 | transport consistency, THE geometry | pp. 3–4, 21–22 | matches | none found | high |
| [13] Liu & Petrovic 2018 | AHE in Cr5Te8 | pp. 3, 22 | matches | published correction, 2020-01-14 (content not read) | high |
| [22] Liu et al. 2019 | isostructure; Cr5Te8 magnetism | pp. 7, 21–22 | matches | none found | high |
| [32] Nocerino 2023 | support for high-spin Cr2+ | p. 13 | matches (DOI 10.1088/2515-7639/acdf21) | none found | medium |
| [24] Takagi 2023 | rarity of triple-Q chirality | pp. 4, 14 | matches | none found | medium |
| [40] Conner 2026 | skyrmions in comparable compositions | p. 17 | matches | none found | low |
| [3] Deng 2018 | self-intercalation | p. 3 | matches | none found | low |

Background, low priority: [1], [2], [4]–[12], [15]–[20], [23], [26]–[31], [33]–[39], [41]–[44]; not checked (no identifier in the paper).

**Incomplete citations:** none with a placeholder. Ref. [24] gives pages as "961+".

**Relevant work not cited:** Suzuki, Koretsune, Ochi and Arita, arXiv:1611.06042, gives the symmetry conditions for an anomalous Hall conductivity, which the paper's chirality-cancellation argument would need to meet (C-007).
