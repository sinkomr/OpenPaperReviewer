# Phase 1: Checklist and reference triage

## A. Checklist

Techniques that carry the headline: (1) STM/STS conductance mapping; (2) single-wavevector Fourier demodulation and phase-singularity analysis; (3) analytical T-matrix-type scattering model; (4) DFT slab calculations. Ad hoc items are written for 1–3; DFT is covered by the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 36 |
| P-2 | Do measured and derived quantities (d0, tSO/t0, spacings) carry uncertainties? | C-UNCERTAINTY | p. 7–8, 14 |
| P-3 | Are length and wavevector scales calibrated and shown? | C-UNCERTAINTY, C-CONSISTENCY | Figs. 1, 3, 4, ED2 |
| P-4 | Is there a control where windings should be absent, treated identically? | C-CONTROLS | Fig. ED3 |
| P-5 | Are the alternatives to spin-orbit scattering tested by measurement? | C-CONTROLS | p. 6, 8 |
| P-6 | Is every processing step described, and do the features survive changes in it? | C-PROCESSING | Eqs. 1–3, Figs. ED2, ED10 |
| P-7 | Is the evidence in proportion to the tier-3 claims, with independent lines? | C-EVIDENCE | abstract, p. 8–9 |
| P-8 | Do text, equations and figures agree? | C-CONSISTENCY | whole paper |
| P-9 | How many impurities, fields of view and windings were counted, and how were examples chosen? | C-STATISTICS | p. 5–6, Figs. 3, 4 |
| P-10 | Is the amplitude A(r) shown to vanish, above noise, at each claimed singularity? | ad hoc (2): Nye and Berry 1974, doi:10.1098/rspa.1974.0012 (abstract) | Figs. 3d, 4f, ED4, ED5 |
| P-11 | Is the filter width, and hence the spatial resolution, matched to the length scales read from the phase map? | ad hoc (2): Hÿtch et al. 1998, doi:10.1016/S0304-3991(98)00035-7 (unverified judgement: source not opened) | Eqs. 1–3, Fig. 4g,h |
| P-12 | Are structural (lattice displacement) and setpoint contributions to the phase separated from electronic ones, for example by analysing the topography? | ad hoc (1): unverified judgement | Figs. 1b, 3 |
| P-13 | Are spectroscopic settings (setpoint, modulation, pixel size) given? | ad hoc (1): unverified judgement | p. 15–16 |
| P-14 | Can scalar scattering from the assumed band structure or disorder also give dislocations? | ad hoc (2, 3): Dutreix et al. 2019, doi:10.1038/s41586-019-1613-5 | p. 6 |
| P-15 | Does the model's spin-orbit term survive time-reversal symmetry, and what must break it? | ad hoc (3): Kohsaka et al. 2017, doi:10.1103/PhysRevB.95.115307 | Eqs. 6, 14–16 |

No core card was dropped. No user concerns (standard review).

## B. Reference triage

Record checks were run with `verify_citations.py` on DOIs supplied by the reviewer (the reference list prints none). Notices: none reported for any record checked.

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| 5 | Support for semiconducting gap 0.77 eV | p. 14, 16 | matches | medium |
| 6 | Sample synthesis; Eu content dependence | p. 14–16 | matches | low |
| 7 | Semiconductor, ~0.05 eV | p. 14, 16 | matches | medium |
| 9 | TN = 9.5 K, FM/AFM | p. 14, 16 | matches | medium |
| 15 | Basis of the phase-extraction method | p. 3, 17 | matches | high |
| 18 | Geometric phase analysis | p. 3 | matches | medium |
| 19 | Basis of the filtering method (own field) | p. 3, 17 | not checked | low |
| 28 | Berry-phase dislocations | p. 6 | mismatch: registry year 2022, paper 2021 | medium |
| 29 | Cited for Berry-phase dislocations | p. 6 | matches | medium |
| 34 | AHE; As surface | p. 14–15 | matches | low |
| 40 | Band topology; SOC makes bulk weakly metallic | p. 14, 17 | matches | medium |
| 71 | Basis of the impurity model; dislocations | p. 19 | matches | high |
| 72 | Impurity LDOS formalism | p. 19 | matches | low |
| 73 | Same | p. 19 | matches | high (bears on the gap argument) |
| 74 | Theoretical basis of the spin-orbit term | p. 19 | matches | high |

Background, low priority, not checked (no identifier printed): 1–4, 8, 10–14, 16, 17, 20–27, 30–33, 35–39, 41–70, 75–91. (Ref. 12's record was also checked: matches.) References 22 and 27 are the same paper listed twice.

**Incomplete citations:** "Nye–Berry form" (p. 21) has no citation. The STM software and analysis are described only by reference (56, 57).

**Relevant work not cited:** J. F. Nye and M. V. Berry, "Dislocations in wave trains", Proc. R. Soc. Lond. A 336, 165 (1974), doi:10.1098/rspa.1974.0012: the origin of the dislocation concept the paper uses, showing that interfering waves generically produce them.
