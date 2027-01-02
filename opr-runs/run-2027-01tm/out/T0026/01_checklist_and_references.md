# 01 Checklist and reference triage

## Part A: Checklist

Techniques: STM topography, STS, QPI (Fourier-transform STS), ARPES, slab DFT, XRD. Ad hoc items written for STS/QPI, ARPES and slab DFT. XRD is peripheral.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities (peak energy, width, shift size, relaxation) carry uncertainties? | C-UNCERTAINTY | III.B, III.C |
| P-3 | Are energy zero, resolution and broadening calibrated and stated for STS? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Is there a control region, and is the effect absent there? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Is each ordinary alternative (other domain type, tip, set point, Kondo) tested by measurement? | C-CONTROLS | III.B, III.C |
| P-6 | Are processing steps for dI/dV averages and QPI cuts described, with raw data? | C-PROCESSING | Fig. 4 |
| P-7 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | all |
| P-8 | Do abstract and conclusion match the results? | C-EVIDENCE | abstract, IV |
| P-9 | Are values the same in text and figures, and do figures show what the text says? | C-CONSISTENCY | all |
| P-10 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 2a, 3d, 4 |
| P-11 | Are the numbers of crystals, cleaves, domains and spectra stated? | C-STATISTICS | III |
| P-12 | Is the STS/QPI set point, modulation and temperature stated, and are set-point effects excluded? (benchmark: Macdonald et al., arXiv:1606.07402) | ad hoc | Figs. 2-4 |
| P-13 | Is the QPI q-to-k relation stated, with a dispersing feature traced against the calculation? (unverified judgement) | ad hoc | Fig. 4d, h |
| P-14 | Is temperature dependence of the width used to test a Kondo origin? (benchmark: Nagaoka et al., PRL 88, 077205) | ad hoc | III.B |
| P-15 | Is ARPES surface character and in-plane anisotropy shown (photon-energy dependence, two momentum cuts)? (unverified judgement) | ad hoc | Fig. 2b |
| P-16 | Is surface weight of highlighted slab bands shown, and the slab LDOS compared with STS? (unverified judgement) | ad hoc | Fig. 4 |

Core-card items dropped: randomization/blinding (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply.

## Part B: Reference triage

All 53 references were checked with `verify_citations.py` (52 DOIs, 1 arXiv id): every record matches.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 49 | prior STS/DFT of the same resonance; attribution | III.B | matches | none found | high |
| 50 | identifies the -50 meV feature | III.B | matches | none found | high |
| 24 | theoretical basis: monolayer QSHI, stacking-driven topology | I | matches | none found | medium |
| 30 | monolayer QSHI prediction | I | matches | none found | medium |
| 37 | precedent: top-layer shear changes topology | I, III.C, IV | matches | none found | medium |
| 35 | graphite decoupling; lateral displacements | I, III.C, IV | matches | none found | medium |
| 4 | example of lateral stacking displacements | III.C | matches | none found | medium |
| 52, 53 | examples of domain boundaries | III.C | matches | none found | low |

Background (record matches, low priority): 1-3, 5-23, 25-29, 31-34, 36, 38-48, 51. Notices: ref. 12 has two errata (doi:10.1038/nphys4328, doi:10.1038/nphys4315) and ref. 13 a correction (doi:10.1038/s41567-021-01283-3); no claim of this paper leans on either.

Incomplete or placeholder citations: none.

Relevant work not cited: Macdonald et al., arXiv:1606.07402 (set-point artefacts in QPI), which a reader would expect beside a QPI dispersion; it bears on method, not priority.
