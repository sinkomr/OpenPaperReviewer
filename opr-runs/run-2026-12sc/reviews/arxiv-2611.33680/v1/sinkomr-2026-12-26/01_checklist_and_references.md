# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques given ad hoc items: VCO-PLL frequency tracking; RF-power determination of coupling and cable losses.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured quantities carry uncertainties and a stated calibration? | C-UNCERTAINTY | Fig. 6, Eq. 5-10 |
| P-3 | Are there controls (known load, known resonator) for each method? | C-CONTROLS | Sec. 2 |
| P-4 | Is every processing step from raw data to plotted value described? | C-PROCESSING | Fig. 6 |
| P-5 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, Sec. 4 |
| P-6 | Do text, figures, captions and footnotes agree? | C-CONSISTENCY | whole paper |
| P-7 | Are repeats and the unit of replication stated? | C-STATISTICS | Fig. 6 |
| P-8 | Is the loop tested against a resonant load of the relevant bandwidth, with capture and hold ranges separated? | ad hoc; benchmark C-001 | Sec. 2.1 |
| P-9 | Are circulator re-reflection and coupler directivity errors quantified? | ad hoc; benchmark C-003 | Sec. 2.2-2.3 |
| P-10 | Is over- or under-coupling determined independently of the magnitude of reflection? | ad hoc; benchmark C-001 | Eq. 7 |
| P-11 | Is the cable calibration verified against an independent method? | ad hoc; benchmark C-001 | Sec. 2.3 |

Dropped core items: protection against expectation (no human-judged data); separate-measurements duplication (one data figure).

## Part B: Reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [22] Ciovati 2023 | source of the 23 Hz number | Sec. 2.1 | matches | high |
| [24] Frolov 2021 | theoretical basis of Eq. 3 | Sec. 2 | matches (DOI 10.1063/5.0014471) | high |
| [25] Ko 2026 | theoretical basis of Eq. 3 | Sec. 2 | matches | high |
| [26] Ozelis 2007 | basis of the PLL method; prior system | Sec. 2.1 | not checked by identifier; paper opened in Phase 3 | high |
| [28] Seol and Kim 2018 | basis of the PLL method | Sec. 2.1 | matches | medium (no open copy) |
| [29] AD8302 datasheet | phase detector range | Sec. 2.1 | not checked: host unreachable | medium |

Background, low priority, records checked by identifier and matching: [1], [15], [16], [17], [19], [34]. Background, not checked (no identifier looked up): [2]-[14], [18], [20], [21], [23], [27], [30]-[33], [35]-[38]. No notice was seen on any record returned.

No placeholder citations. Relevant work not cited: T. Powers, "Theory and practice of cavity RF test systems", SRF2005 (C-001), which describes circulator-based cable calibration and VCO-PLL testing; J. P. Holzbauer et al., arXiv:1602.02689 (C-003), on systematic errors of RF-power cavity measurements.
