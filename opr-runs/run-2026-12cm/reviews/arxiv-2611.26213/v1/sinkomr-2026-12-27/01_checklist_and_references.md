# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped):

- P-1 Data available for the main results? (C-AVAILABILITY) p. 28
- P-2 Analysis described well enough to repeat? (C-AVAILABILITY) Sec. 2
- P-3 Uncertainty on each headline quantity, with origin? (C-UNCERTAINTY) Figs. 6–9
- P-4 Uncertainty carried into κe, κp, Λ? (C-UNCERTAINTY) Sec. 4.1
- P-5 Calibration of each instrument described? (C-UNCERTAINTY) Sec. 2
- P-6 Control in which the effect is absent? (C-CONTROLS) HPT series
- P-7 Randomisation or blinding? (C-CONTROLS) Sec. 2
- P-8 Ordinary alternatives tested by measurement? (C-CONTROLS) Sec. 4
- P-9 Raw data shown for headline results? (C-PROCESSING) Figs. 6–8
- P-10 Processing steps described and robust? (C-PROCESSING) Figs. 7–9
- P-11 Evidence strong enough for tier-3 claims? (C-EVIDENCE) κ, mechanism
- P-12 Independent lines of evidence? (C-EVIDENCE) headline claims
- P-13 Conclusions matched to results? (C-EVIDENCE) Abstract, Sec. 5
- P-14 Values beyond established limits? (C-EVIDENCE) CP, κmin
- P-15 Same values everywhere? (C-CONSISTENCY) text vs figures
- P-16 Derived numbers recomputable? (C-CONSISTENCY) Eqs. 2–6
- P-17 Figures show what the text says? (C-CONSISTENCY) Figs. 1–9
- P-18 Separate panels show separate data? (C-CONSISTENCY) Figs. 3–5
- P-19 Independent sample count stated? (C-STATISTICS) Sec. 2
- P-20 Effect sizes with uncertainties? (C-STATISTICS) Secs. 3, 4
- P-21 Analysis choices disclosed? (C-STATISTICS) Sec. 2
- P-22 Scatter consistent with stated noise? (C-STATISTICS) Figs. 6–8

Ad hoc items. Techniques: four-probe resistivity, DSC heat capacity, laser-flash diffusivity, Wiedemann–Franz decomposition, minimum-conductivity comparison, synchrotron expansion, TEM, hardness. Items written for the four that carry the headline:

- P-23 (heat capacity) Is CP compared with the Dulong–Petit value or a reference standard, and is an excess explained? Benchmark: the limit 3R per mole of atoms, textbook thermodynamics; no source opened, unverified judgement.
- P-24 (diffusivity to κ) Is density measured per condition, and porosity excluded? Benchmark: κ = αρCP as the paper states it; unverified judgement.
- P-25 (Wiedemann–Franz) Is the sensitivity to the Lorenz number shown? Benchmark: Zhang et al. 2006, grain-boundary-dense films depart from the Sommerfeld value [C-017].
- P-26 (minimum conductivity) Is the high-temperature Cahill formula used with its correct prefactor and measured sound velocities? Benchmarks: Xia et al. [C-005], Haglund et al. [C-004].
- P-27 (electrical) Are absolute values compared with published values for the same alloy? Benchmark: Jin et al. [C-001], Miyajima et al. [C-002].

## Part B: Reference triage

Record check by `verify_citations.py` on 65 references with identifiers (two, [54] and [56], are a book and an old review without a confirmed DOI; not checked). 63 match. Mismatches: [14] first author (the printed name carries a non-Latin character), [41] year (cited 2021, record 2020). Notice: [6] has an erratum (doi:10.1016/j.jallcom.2025.181313); it is background only.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Miyajima | comparison; mechanism support | p. 4, 21 | matches | none | high |
| [46] González-Hernández | sole support for agreement of σ and κ with literature | p. 15, 16 | matches | none | high |
| [58] Jin | inherent resistivity, SRO reduces phonon scattering | p. 20, 21 | matches | none | high |
| [32] own refractory HEA | prior work | p. 4 | matches | none | high |
| [60] Niu, [61] Wang | sole support that SRO lowers ρ0 | p. 21 | matches | none | high |
| [55] Nikbakht | source of vs | p. 19 | matches | none | high |
| [48] Berger | L0 use; defect theory | p. 19, 21 | matches | none | medium |
| [33] Cahill 2014 | Cahill–Pohl model | p. 20 | matches | none | medium |
| [54] Ziman | theory, velocity ratios | p. 18–22 | not checked | none | medium |
| [49] Bevk, [50] Schuck | defects store energy / raise CP | p. 16, 22 | matches | none | medium |
| [57] Ma, [59] Seol, [62] Zhang, [63] Smekhova | SRO support | p. 20–22 | matches | none | medium |
| [13] Zhang 2006 | conventional behaviour | p. 3 | matches | none | low |

Background, low priority (record and notices checked): [1]–[12], [14]–[30], [34]–[45], [47], [51]–[53], [56], [64]–[67]; issues only [6], [14], [41] as above; [54], [56] not checked.

Incomplete or placeholder citations: [38] lacks a title. [46] is about Cu and Al alloys but cited for CrMnFeCoNi values.

Relevant work not cited: Haglund et al., polycrystalline elastic moduli of CrMnFeCoNi [C-004] (measured moduli give the sound velocities needed for Eqs. 5 and 6); Chulist et al. 2022, HPT of CrMnFeCoNi [C-007] (hardness and crystallite size after HPT).
