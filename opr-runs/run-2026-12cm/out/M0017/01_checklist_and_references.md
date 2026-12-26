# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: PL/PLE spectroscopy and imaging, peak fitting, gate-dependent PL, transport. Ad hoc items written for PL peak assignment, gating and band-alignment inference. No core card dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values carry uncertainties and is their origin stated? | C-UNCERTAINTY | R, α, shift of 3 V |
| P-3 | Are there controls that isolate each claimed effect, and alternatives tested? | C-CONTROLS | Figs. 2–4 |
| P-4 | Are fitting and normalisation described and robust? | C-PROCESSING | Figs. 2b, 4a,b |
| P-5 | Do headline claims have evidence in proportion, from independent measurements? | C-EVIDENCE | abstract |
| P-6 | Are samples and values consistent across figures and text? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-7 | How many independent devices support each result? | C-STATISTICS | Figs. 2–4 |
| P-8 | Is the low-energy CNT peak separated from K-momentum dark-exciton sidebands? (benchmark: ref. 11, which compares with about 0.140 eV) | ad hoc | Figs. 1, 3 |
| P-9 | Is the trion–E11 separation compared with the known diameter scaling? (benchmarks: refs. 31, 12) | ad hoc | p.2 |
| P-10 | Is the charge-neutrality point measured under excitation that probes the CNT alone (E22)? (benchmark: ref. 12 gate measurements on suspended CNTs) | ad hoc | Fig. 3 |
| P-11 | Is band alignment inferred consistently with the earlier chirality series without electrodes? (benchmark: ref. 7) | ad hoc | Fig. 4 |

## B. Reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 7 | same-system band alignment; screening redshift | p.1, p.2 | matches | high |
| 8 | interface excitons, type-II | p.5 | matches | high |
| 11 | trion transfer established; XT origin | p.1, p.2 | matches | high |
| 12 | gate-induced trions; gate response | p.1–4 | matches | medium |
| 31 | trion binding energy | p.2 | matches | medium |
| 19, 40 | Pt induces p-type WSe2 | p.4, p.5 | matches | medium (not load-bearing for any negative finding) |
| 43 | gate switching in TMDC bilayer | p.5 | matches | low |

Record lookup: verify_citations.py on all 46 DOIs (taken from the PDF's links) returned 46 matches. One notice: reference 26 (Phys. Rev. Applied 14, 044028) has a correction (doi:10.1103/physrevapplied.14.044028); it is background for one general introductory sentence and no claim leans on it. All other references are background, low priority.

Placeholders or missing entries: none seen.

Relevant work not cited for a specific point: ref. 11 is cited, but not for its own gate-dependent measurement on a CNT/WSe2 device (its Fig. 4), which a reader would expect beside Fig. 3.
