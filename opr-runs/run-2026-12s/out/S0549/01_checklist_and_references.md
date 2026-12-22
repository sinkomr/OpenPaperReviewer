# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: PAMBE growth, RHEED/KOH polarity determination, room-temperature Hall/van der Pauw, XRD rocking curves. Ad hoc items written for the first three (XRD is covered by core cards). All core cards apply; dropped: C-AVAILABILITY item 2 (no analysis code involved), C-CONTROLS item 2 narrowed to sample selection, C-PROCESSING items 1-3 narrowed to the Fig. 2 and 3 guide lines and image selection.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY | p. 4 |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-3 | Are fluxes and temperature calibrated, with uncertainty? | C-UNCERTAINTY | p. 1 |
| P-4 | Is there a control where the claimed doping is absent (substrate without AlN, same thermal cycle)? | C-CONTROLS | Fig. 2 |
| P-5 | Is every ordinary alternative for the conduction tested by measurement? | C-CONTROLS | p. 3 |
| P-6 | Are guide lines and representative images faithful to the data? | C-PROCESSING | Figs. 1-3 |
| P-7 | Is evidence in proportion to each claim, with independent methods? | C-EVIDENCE | headline claims |
| P-8 | Do conclusions match results in scope? | C-EVIDENCE | abstract, summary |
| P-9 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed from the figures? | C-CONSISTENCY | pp. 2-4 |
| P-11 | Is the number of independent samples stated, with replicates? | C-STATISTICS | Figs. 2, 3 |
| P-12 | Is the polarity of each sample that carries a polarity claim established (RHEED reconstruction, before/after KOH, or CBED/STEM)? Benchmark: Zhang et al. 2022 (C-005), which compares Al- and N-polar AlN after KOH. | ad hoc | Fig. 1 |
| P-13 | Is the KOH recipe stated and compared with an unetched surface? Benchmark: C-005. | ad hoc | Fig. 1(g,h) |
| P-14 | Under Al-rich PAMBE growth, is excess Al / Al-Si eutectic on the surface addressed before electrical measurement? Benchmark: Roshko et al. (C-006). | ad hoc | Fig. 2 |
| P-15 | Is the conducting layer located (depth profile, C-V, scanning probe, or removal experiment)? Benchmark: Bah et al. 2020 (C-007), Wei et al. 2020 (C-004). | ad hoc | Fig. 2 |
| P-16 | Are carrier density, mobility and contact behaviour reported for the Hall data? Unverified judgement (standard van der Pauw practice recalled, no source opened). | ad hoc | Fig. 2 |

## Part B: Reference triage

Record checks by verify_citations.py (rerun in Phase 7) and Crossref; no retraction or correction notice reported for any record checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 2 | source of the 8.0 W/mm at 94 GHz statement | p. 1 | matches | medium |
| 3 | same | p. 1 | matches; record title concerns 30 GHz | medium |
| 6 | Si out-diffusion (MBE, N-rich); Si donors | p. 3 | matches | high |
| 8 | NbN interlayer route | p. 1 | matches | low |
| 10 | (general: polarity depends on nucleation) | p. 1 | matches (lookup retried in Phase 7) | medium |
| 16 | gamma phase and N-polarity | pp. 1-2 | matches | medium |
| 19 | RHEED behaviour in nitride MBE | p. 2 | matches the cited volume/page; subject is Mn incorporation in GaN | low |
| 20 | N-polar reconstructions; Al and Si diffusion (SIMS) | pp. 2-4 | matches | high |
| 21 | N-polar reconstructions | p. 2 | matches (lookup retried in Phase 7) | medium |
| 22 | KOH pyramids | p. 2 | matches | medium |
| 24 | Al in-diffusion, p-type | pp. 3-4 | matches | high |

Other references (1, 4, 5, 7, 9, 11-15, 17, 18, 23, 25, 26): background, low priority; none found mismatched.

Incomplete citations: none; printed entries carry no titles.

Relevant work not cited, each opened in this run: Chandrasekar et al. 2017, Sci. Rep. (C-008), a different origin (thermal acceptors, polarization inversion layer) for the parasitic channel at AlN/Si; Bah et al. 2020, Sci. Rep. (C-007), growth-temperature dependence of the Al/Ga-doped p-channel.
