# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pulse-echo ultrasonic velocity and attenuation (ad hoc items written), dynamic-critical analysis of a relaxation time (ad hoc items written), group-theoretical selection rules (ad hoc item written).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Eq. (1), Eq. (2) |
| P-3 | Do values and samples agree everywhere? | C-CONSISTENCY | figures, text, tables |
| P-4 | Can derived numbers be recomputed from the given inputs? | C-CONSISTENCY | Fig. 3, Table II |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1(a), 2(a) |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | other modes, fields |
| P-8 | Are ordinary alternatives tested by measurement or analysis? | C-CONTROLS | Sec. 4 |
| P-9 | Is the evidence proportionate to tier-3 claims, with independent lines? | C-EVIDENCE | multipole claims |
| P-10 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Sec. 5 |
| P-11 | Do values lie outside established values? | C-EVIDENCE | CT |
| P-12 | Are processing steps (backgrounds, offsets) described and robust? | C-PROCESSING | Fig. 3 |
| P-13 | Is the number of independent samples stated? | C-STATISTICS | whole paper |
| P-14 | Are uncertainties stated and carried through? | C-UNCERTAINTY | τ, Table II |
| P-15 | Is the calibration of velocity and attenuation described? | C-UNCERTAINTY | Sec. 2 |
| P-16 | Is the absolute attenuation established, or only relative changes? Benchmark C-001. | ad hoc | Eq. (1) input |
| P-17 | Is the attenuation compared with the known electronic viscosity of the same modes? Benchmarks C-001, C-002. | ad hoc | Sec. 4 |
| P-18 | Are elastic constants consistent with independent measurements? Benchmarks C-003, C-004. | ad hoc | Figs. 2(d), Eq. (1) |
| P-19 | Is the critical exponent determined by a fit inside a critical range? Benchmark C-005. | ad hoc | Eq. (2) |
| P-20 | Does the proposed coupling predict the pattern across modes, including C66 and C11? Benchmarks C-005 and the paper's Eqs. (3)–(5). | ad hoc | Table III |

Dropped core-card items: blinding and randomization (no subjective selection step in a temperature sweep); statistical thresholds and stopping rules.

## Part B: Reference triage

Record check: the 39 references with a DOI that were submitted to `verify_citations.py` (refs. 1–6, 9, 11–26, 28–30, 32, 34–36, 38, 40, 42, 43, 45, 46, 49, 52, 53) all matched; no notice was reported on them. Titles are not given in the paper's list, so title agreement could not be checked by the script. A separate look-up of ref. 15 reported a correction notice (doi:10.1038/s41567-020-01090-2).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 30 Lupien et al. 2001 | prior attenuation of the same modes; ω² consistency; viscosity alternative | Secs. 3, 4 | matches | none | high |
| 45 Kurihara et al. 2017 | theoretical basis (hexadecapole, rotation coupling), Table II values | Secs. 1, 4 | matches | none | high |
| 14 Ghosh et al. 2021 | elastic anomalies, two-component order parameter | Secs. 1, 4 | matches | none | medium |
| 15 Benhabib et al. 2021 | same | Secs. 1, 4 | matches | correction | medium |
| 32 Matsui et al. 2001 | prior ultrasound below Tc | Secs. 1, 3 | matches | none | medium |
| 33 Lüthi (book) | Landau-Khalatnikov formula; conductivity attenuation | Sec. 4 | not checked | not checked | medium |
| 31 Lupien thesis | prior attenuation | Sec. 1 | not checked | not checked | medium |
| 48 Supplemental Material | measurement method; susceptibility | Secs. 2, 3 | not available | – | high |
| 49 Akima et al. 1999 | Hc2 = 1.5 T | Sec. 3 | matches | none | low |
| 34–36 | γ-sheet strain response | Sec. 4 | matches | none | low |

Background, low priority: refs. 1–8, 9–13, 16–29, 37–44, 46, 47, 50–53. Refs. 7, 8, 10, 27, 31, 33, 37, 39, 41, 44, 47, 48, 50, 51 were not submitted to the script.

**Incomplete citations:** none seen as placeholders. Ref. 31 prints "PhD theris".

**Relevant work not cited:** M. B. Walker, M. F. Smith and K. V. Samokhin, Phys. Rev. B 65, 014517 (2001) [C-002], which accounts for the normal-state attenuation anisotropy of Sr2RuO4 by electron-phonon coupling; J. Paglione et al., Phys. Rev. B 65, 220506 (2002) [C-003], absolute elastic constants.
