# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped):

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Data and analysis available or reproducible? | C-AVAILABILITY | data statement, SM |
| P-2 | Uncertainties stated, propagated, calibrations described (∇T, jQ, x, peak positions)? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Controls and nulls (ordinary Nernst, single-polarity device, reference film)? | C-CONTROLS | Figs. 3, 5 |
| P-4 | Each headline interpretation tested against alternatives by measurement? | C-CONTROLS | p.7–9 |
| P-5 | Processing steps (HAXPES fits, loop background, anomalous-part extraction) described? | C-PROCESSING | Figs. 2–4 |
| P-6 | Evidence proportional to claim; more than one independent line? | C-EVIDENCE | abstract, conclusion |
| P-7 | Same samples and values everywhere; numbers recomputable? | C-CONSISTENCY | all |
| P-8 | Figures show what the text says? | C-CONSISTENCY | Figs. 2, 4 |
| P-9 | Number of samples or devices and replication stated? | C-STATISTICS | Figs. 3, 5 |

Ad hoc items. Techniques: anomalous Nernst/Hall transport, HAXPES, first-principles comparison, ANE thermopile. Items were written for all four.

| Id | Question | Benchmark | Applies at |
|---|---|---|---|
| P-10 | Is an intrinsic origin backed by conductivity-regime or scaling analysis (σxx against the 10⁴ S/cm bad-metal boundary)? | Nagaosa et al., Rev. Mod. Phys. (arXiv:0904.4154) [C-004] | p.7–9 |
| P-11 | Are core-level shifts separated from screening and local-potential effects before being equated with a chemical-potential shift? | Cui et al., Phys. Rev. B 78, 205113 [C-006] | Fig. 2 |
| P-12 | Does theory–experiment alignment use one stated energy offset consistently for σ and α? | matter of internal logic (no outside benchmark) | Fig. 4 |
| P-13 | Is the thermopile gain compared with an equivalent single-polarity module, and does output scale with element number? | Uchida, Zhou, Sakuraba review (arXiv:2102.04183) [C-009] describes the single-polarity wire-plus-metal thermopile | Fig. 5 |

## Part B: Reference triage

Record lookups were run on 30 of the 32 references with `verify_citations.py` (book [22] and [20] identifiers were guessed from a bibliographic search; [20]'s first guess was wrong and the correct record, doi:10.1063/5.0041100, was found by title).

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 24 Gupta 2026 | source of the calculated σ, α; LMR and spin-fluctuation basis | p.7, 10 | matches | none | high |
| 16 Ito 2024 | prior ANE in MnAlGe; polarity tuning; comparison | p.3, 6, 8 | matches | none | high |
| 13 Guin 2021 | nodal lines, electron doping, bulk Ku | p.3–7 | matches (doi:10.1002/adma.202006301) | none found | high |
| 12 Noguchi 2024 | prior polarity control | p.2 | matches | none | medium |
| 21 Cui 2008 | core-level interpretation | p.5 | matches | none | medium |
| 23 Kubota 2019, 14 Motizuki 1992 | origin of anisotropy | p.6 | matches | none | medium |
| 15 Wernick 1961 | cited for Berry curvature and Fermi-surface simplicity | p.3 | matches | none | medium |

Background, low priority: [1]–[11], [17]–[20], [22], [25]–[32]. Records match except: [22] (a book; the guessed identifier resolved to a different title, not checked); [20] as above. Corrections are attached to the records of [7] and [10]; no claim of this paper rests on either alone.

Citation-form problems: reference list is headed "REFERNCES"; "16,." punctuation (p.8). No placeholder citations. Uncited work: none that a specific opened source requires.
