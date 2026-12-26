# Checklist and reference triage

## Part A: Checklist

Techniques: two-pulse THz Kerr spectroscopy; coupled-oscillator simulation; perturbative electron-phonon model. Ad hoc items are written for the first two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis and simulation code available or fully described? | C-AVAILABILITY | Secs. III-IV |
| P-3 | Do headline values carry uncertainties? | C-UNCERTAINTY | 1.15, 1.36, 0.68 THz; fields; Eq. 8 |
| P-4 | Are calibrations and model parameters propagated or sourced? | C-UNCERTAINTY | gamma_R, gamma_IR |
| P-5 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Fig. 3 |
| P-6 | Is every ordinary alternative tested by a measurement? | C-CONTROLS | mechanism claims |
| P-7 | Is each processing step described and robust? | C-PROCESSING | differentiation, FFTs, Fig. 2d |
| P-8 | Do tier-3 claims exclude ordinary explanations? | C-EVIDENCE | peak B, coupling |
| P-9 | Is there a second independent line of evidence? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match the results? | C-EVIDENCE | abstract, Sec. V |
| P-11 | Do any values exceed established limits? | C-EVIDENCE | Eq. 8 |
| P-12 | Is the paper consistent between sections? | C-CONSISTENCY | novelty of peak B; Eq. 5 vs App. C |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 8, B4, B7; field scaling |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2b, 3c |
| P-15 | Are the number of samples and repeats stated? | C-STATISTICS | all data |
| P-16 | Does the scatter fit the noise of the measurement? | C-STATISTICS | Fig. 2d |
| P-17 | Are first-order Raman modes near each observed frequency excluded before a multiphonon assignment? Benchmark: Leguy et al. [C-001], Yaffe et al. [C-003] | ad hoc (THz Kerr) | peak B |
| P-18 | Are propagation, absorption, birefringence and twinning in the crystal treated? Benchmark: Frenzel et al. [C-002]; Shen et al. preprint [C-006] | ad hoc (THz Kerr) | Figs. 2-3 |
| P-19 | Are IRS and IRRS (b and a terms) separated by an observable that depends only on the mechanism? Benchmark: Khalsa et al. [C-004] | ad hoc (simulation) | Sec. IV |
| P-20 | Do simulated peak heights, not only positions, match the data with damping taken from data? Benchmark: unverified judgement | ad hoc (simulation) | Fig. 3c |
| P-21 | Are probe and pump geometry given in crystal axes so selection rules can be checked? Benchmark: unverified judgement | ad hoc (THz Kerr) | Sec. II |

No core card was dropped. Blinding and randomization (C-CONTROLS 2) do not apply to a single-sample spectroscopy study.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references with a DOI or arXiv identifier (35 records; all match first author, year and, where the reference gives one, title).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Leguy 2016 | support for Ag assignment | Sec. III | matches | none | high |
| [16] Frenzel 2023 | prior TKE in MAPbBr3; peak B seen | Sec. III | matches | none | high |
| [17] Yaffe 2017 | peak B seen in static Raman | Sec. III | matches | none | high |
| [18] Zelezny 2023 | 0.68 THz IR mode, gamma_IR, eps2 curve | Secs. III-IV | matches | none | high |
| [25] Khalsa 2021 | IRRS mechanism | Sec. IV | matches | none | high |
| [13] Shen 2026 | setup details | Sec. II | matches | none | medium |
| [31],[32] Gogolin, Ioselevich 1991 | theory basis of quantum polaron | Sec. V.B | not checked (no DOI in list) | not checked | medium |
| [33],[34] Volosniev 2023 | basis of Eq. 5 | Sec. V.B | matches | none | medium |
| [35] Han 2024 | quadratic coupling | Sec. V.B | matches | correction recorded by the publisher, 30 Sep 2024 (same DOI record); content not read | medium |
| [19]-[24], [26]-[29] | mechanism background | Sec. IV | match | none | low |

Background, low priority: [1]-[12], [30], [37], [38], [41] match; [15], [36], [39], [40], [42] not checked. [15] repeats [6] word for word.

Placeholder citations: none found. Relevant work not cited: M. Basini et al., two-phonon ("ionic") Kerr effect of IR modes, arXiv:2210.14053 [C-007]: the direct route by which an IR phonon gives a two-phonon Kerr signal without a Raman mode, which a reader would expect beside a "two-phonon Raman response" claim.
