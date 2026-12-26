# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MuMax3 micromagnetic simulation with a prescribed magnetoelastic drive; space-time FFT and harmonic-power scaling; damped-cosine envelope fits; analytic dispersion and linewidth; IDT fabrication and time-gated VNA transmission. Ad hoc items cover the simulation, the drive and the VNA measurement. Dropped core items: protection against expectation (P-4, no subjects or selection by a person) and significance thresholds (P-21, no tests).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available with an identifier? | C-AVAILABILITY 1 | Sec. VII, ref. [60] |
| P-2 | Is the code or analysis described well enough? | C-AVAILABILITY 2 | Sec. II |
| P-3 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | Fig. 4(g)-(i) |
| P-5 | Are ordinary alternatives tested? | C-CONTROLS 3 | Sec. III A |
| P-6 | Is the evidence proportionate to the claim? | C-EVIDENCE 1 | wake claims |
| P-7 | Independent lines of evidence? | C-EVIDENCE 2 | mechanism |
| P-8 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-9 | Any value beyond established limits? | C-EVIDENCE 4 | Fig. 1, strain amplitudes |
| P-10 | Is each processing step described? | C-PROCESSING 1 | FFT, gating, fits |
| P-11 | Is raw data shown? | C-PROCESSING 2 | Fig. 3 |
| P-12 | Robust to processing choices? | C-PROCESSING 3 | fits, P_n windows |
| P-13 | Same values everywhere? | C-CONSISTENCY 1 | throughout |
| P-14 | Can numbers be recomputed? | C-CONSISTENCY 2 | drive, dispersion |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-16 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 4, 5, S5-S7 |
| P-17 | Are uncertainties stated? | C-UNCERTAINTY 1 | Tables S2, S3 |
| P-18 | Are uncertainties carried through? | C-UNCERTAINTY 2 | decay length |
| P-19 | Are calibration and inputs described? | C-UNCERTAINTY 3 | VNA, material parameters |
| P-20 | Sample size and replication | C-STATISTICS 1 | IDT devices |
| P-22 | Are analysis choices disclosed? | C-STATISTICS 3 | snapshot time, fit windows |
| P-23 | Does scatter fit the method? | C-STATISTICS 4 | Fig. 6 |
| P-24 | Is the cell small against the exchange length? | ad hoc: MuMax3 design paper [C-011] | Sec. II A |
| P-25 | Is a steady state (or isolated event) reached before analysis? | ad hoc: unverified judgement | Figs. 4, S2 |
| P-26 | Is the multi-harmonic result compared with linear superposition? | ad hoc: unverified judgement | Sec. III A |
| P-27 | Is the strain amplitude realisable? | ad hoc: Dreher et al. [C-005] | Sec. II B |
| P-28 | Is the strain tensor that of a Rayleigh wave in the film at a free surface? | ad hoc: Dreher [C-005], Küß [C-006] | Sec. II A |
| P-29 | Does the analytic dispersion used agree with the simulations? | ad hoc: unverified judgement (Kalinikos-Slavin [C-012], not opened) | Fig. 1, S1 |
| P-30 | Is the time gate and IDT geometry stated? | ad hoc: unverified judgement | Sec. II B |

## Part B: Reference triage

Record check by DOI lookup with `verify_citations.py`; no notices were reported.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Filatov 2026 | prior demonstration | abstract, I, III A | matches | none found | high |
| [12] Yan 2013 | theoretical basis | I, I A | matches | none found | high |
| [34] Geilen 2025 | source of B2 | II A, III B | matches | none found | high |
| [33] Küß 2021 | basis of drive choice | II A | matches | none found | high |
| [30] Conca 2014 | source of Ms, A, alpha | II A | matches | none found | high |
| [15] Dreher 2012 | magnetoelastic formalism | I, III A | matches | none found | high |
| [20] Schülein 2015 | basis of pulse synthesis | I, II B | matches | none found | high |
| [21] Weiss 2018 | multiharmonic IDTs | I, II B | matches | none found | medium |
| [23] Kunz 2026 | resonance and phase | I A, III A | matches | none found | medium |
| [25] Kawada 2025 | SAW velocity | I A | matches (year flag: preprint date) | none found | medium |
| [53] Heinz 2020 | decay-fit method | suppl. | matches | none found | medium |
| [26] Vansteenkiste 2014 | simulator | II A | not checked by DOI; arXiv copy read | none seen | medium |
| [57] Kalinikos-Slavin 1986 | dispersion and linewidth | suppl. | matches | none found | medium |
| [13] Yan 2011, [22] Geilen 2022, [47] Seeger 2023 | background | I, III C | matches | none found | low |

All other references ([1]-[9], [11], [14], [16]-[19], [24], [27]-[29], [31], [32], [35]-[46], [48]-[52], [54]-[56], [58]-[60]) are background or low priority; records not checked.

**Incomplete or placeholder citations.** [39] "URL will be inserted by publisher"; [60] "Zenodo (2026)" without identifier. References [61], [62], [63] are listed but cited nowhere in the main text or supplement. Ref. [7] lists "..." among its authors. Table S1 cites a nonexistent "Eq. (8) of main text".

**Relevant work not cited.** None named.
