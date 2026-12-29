# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: tunable open-cavity positioning; momentum-resolved reflectivity with RCWA; real-space imaging/tomography; PL of strongly coupled perovskite. Ad hoc items written for the first four (P-14 to P-20).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties with a stated origin? | C-UNCERTAINTY | gaps, masses, offsets |
| P-3 | Are positioners, momentum axes and lengths calibrated? | C-UNCERTAINTY | Figs. 1–4 |
| P-4 | Is there a comparison where the moiré effect should be absent? | C-CONTROLS | Figs. 1, 3, S6 |
| P-5 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | gaps, localization, transport |
| P-6 | Are processing steps (normalisation, interpolation, isosurfaces) described? | C-PROCESSING | Figs. 2–4 |
| P-7 | Is evidence proportionate and matched to the conclusions? | C-EVIDENCE | abstract, summary |
| P-8 | Do samples, values and labels agree throughout? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | FSR, masses, moiré period |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-11 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-12 | Is the number of devices, sweeps or spots stated? | C-STATISTICS | whole paper |
| P-13 | Are representative images and excluded data disclosed? | C-STATISTICS | Fig. 4 |
| P-14 | Do gap sizes against displacement follow the Fourier amplitudes of the two profiles (SSH winding needs the coupling to pass zero)? Benchmark: Asbóth et al. (C-005) | ad hoc | Fig. 2 |
| P-15 | Is a localization claim supported by aperiodicity or disorder and a size measure? Periodic potentials have Bloch states. Benchmark: Wang et al. 2020 (C-001) | ad hoc | Fig. 3, 4E |
| P-16 | Is strong coupling shown by an anticrossing with stated exciton energy and coupling strength? Benchmark: Struve et al. 2026 (C-003) | ad hoc | Fig. 4B |
| P-17 | Is transport compared at matched pump, position, detuning, with repeats? Unverified judgement | ad hoc | Fig. 4D,E |
| P-18 | Is in-situ tunability quantified (step, range, repeatability, drift)? Unverified judgement | ad hoc | abstract, p.4 |
| P-19 | Are effective masses given with fit range, direction and fitted data? Unverified judgement | ad hoc | p.8 |
| P-20 | Do simulations use the measured geometry, and are offsets quantified? Unverified judgement | ad hoc | Figs. 1–3 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record check by `verify_citations.py` for references with identifiers.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [33] Struve 2026 | sole support for condensation in the same material; exciton-photon coupling context | p.11 | not checked by script (no identifier given); article found at doi:10.1038/s41467-026-68723-7 | none found | high |
| [34] Adl 2025 | source of binding energy >100 meV | p.9 | matches | none | high |
| [31], [32] Asbóth; Mędrzycka | theoretical basis of the SSH argument | p.2, p.5 | [31] book, no DOI/arXiv in list; [32] matches | none | high |
| [24], [25] Tang 2025; Quard 2026 | twist as tuning parameter (bears on novelty) | p.2 | match (DOI of [24] found by search) | none | medium |
| [28], [29] Jin; Xing | prior moiré polariton condensation | p.2 | match | none | medium |
| [30] Lackner 2021 | basis of the open-cavity platform | p.2, p.4 | matches | none | medium |
| [12] Wang 2020 | photonic moiré flat bands; bears on localization | p.2 | matches | none | medium |

Background, low priority (record matches where checked): [13], [15], [35] (correction notice on the record, doi:10.1038/s41566-021-00846-3; no claim leans on it). Not checked: [1]–[11], [14], [16]–[23], [26], [27], [36], [37].

Incomplete citations: none seen; [31] is given with a URL only.

Relevant work not cited: H. Tang et al., arXiv:2312.09089 (C-002), a MEMS device that tunes twist angle and gap of one moiré photonic crystal in situ. A reader would expect it beside p.2's statement about how twist angle is usually changed. A related published article [24] (not opened) is cited, but only in a list of examples.
