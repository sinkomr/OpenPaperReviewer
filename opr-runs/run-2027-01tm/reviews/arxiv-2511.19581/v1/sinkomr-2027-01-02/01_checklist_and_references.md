# Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: STM/STS, quantum-well analysis (phase accumulation), DFT comparison. AFM, Raman and XRD have none.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are uncertainties stated and carried through (Raman ratio, peak energies, k, v)? | C-UNCERTAINTY | Figs. 3, 5 |
| P-2 | Is there a control in which the effect should be absent (substrate, thick crystal)? | C-CONTROLS | Fig. 5, 7 |
| P-3 | Is every processing step for the spectra described with parameters? | C-PROCESSING | Sec. 2 |
| P-4 | Is room-temperature energy resolution compatible with the reported structure? (benchmark: thermal width 3.5 kT, C-002) | ad hoc | Fig. 5a, 7c |
| P-5 | Do values recompute from the paper's own data and do figures match text? | C-CONSISTENCY | Fig. 5 |
| P-6 | Are raw spectra shown or available? | C-PROCESSING, C-AVAILABILITY | Fig. 5, 7 |
| P-7 | Do (n, d) energies collapse onto one E(k), with confinement-direction momentum? (benchmark: BZ geometry, C-001) | ad hoc | Fig. 5c,f, 6f |
| P-8 | How many independent flakes or areas back each result? | C-STATISTICS | Figs. 3, 5 |
| P-9 | Is surface cleanliness shown across the samples used? | C-EVIDENCE | Figs. 2, 4, 7 |
| P-10 | Are data and supplement available? | C-AVAILABILITY | end |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. 5 |
| P-12 | Is theory-experiment alignment stated and residuals shown? (benchmark: MBE Sb2Te3 STS with calculation context, C-003) | ad hoc | Fig. 5c |
| P-13 | Is the lock-in modulation for each spectrum stated? (benchmark: C-003 states 1 mV rms) | ad hoc | Sec. 2 |
| P-14 | Is the Dirac or topological character probed directly? (benchmark: Dirac point or interference in STS, C-003, C-004) | ad hoc | Sec. 4 |

Dropped: the randomization and blinding part of C-CONTROLS (no allocation), except blind thickness identification under B-01. The one tier-3-like statement is priority (G-01).

## Part B: Reference triage

Record check: identifiers built from the reference list were looked up with verify_citations.py; the list gives no titles, so a "matches" means the record at that volume and page exists with the expected authors and year.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] | prior QWS report, cited as consistent | Sec. 4 | matches (few-layer MoS2) | none found | medium |
| [43] | QWS in MBE films | Sec. 1, 4 | matches | none found | high |
| [44] | QWS in MBE films | Sec. 1, 4 | matches | none found | high |
| [45] | STM of QWS in TI films | Sec. 1 | matches | none found | medium |
| [46] | ambient QWS on crystals | Sec. 1 | matches | none found | medium |
| [82] | basis of the infinite-well model | Sec. 4 | matches | none found | high |
| [59] | WSxM software | Sec. 2 | matches record; topic unrelated | none found | low (read because of mismatch) |
| [29], [52], [53] | basis of PAM | Sec. 4 | matches | none found | medium (standard method; not read) |
| [24], [42] | thickness-dependent gap | Sec. 1 | [24] matches; [42] not checked | none found | medium (no verdict rests on them) |

Background, low priority: [1]-[4], [7], [10]-[15], [20]-[22], [25]-[28], [30]-[32], [34], [38]-[41], [47], [60], [61], [63], [64], [79], [81] (records found, no notice reported; [1] and [57] identifiers as constructed were not found in the registry, which may reflect the constructed identifier); [5], [6], [8], [9], [16]-[18], [23], [33], [35]-[37], [48]-[51], [54]-[56], [58], [62], [65]-[78], [80] not checked.

Incomplete citations: [66] is the supplement, said to be "available as a separate file" and not available here. [72] has no venue. No "[ref]" placeholders.

Relevant work not cited: none named as essential.
