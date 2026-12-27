# Phase 1: Checklist and reference triage

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and code behind the claims obtainable and complete? | C-AVAILABILITY | data statement |
| P-2 | Are measured values calibrated and given with uncertainty? | C-UNCERTAINTY | Figs. 3-5 |
| P-3 | Is there a control or failure test for protective and refusal behaviour? | C-CONTROLS | §2 |
| P-4 | Are processing steps (scaling, interpolation, windows, reconstruction, segmentation) stated and non-distorting? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Is each claim backed by evidence in proportion (demonstration vs general statement)? | C-EVIDENCE | abstract, §5, conclusion |
| P-6 | Do abstract, text, figures and captions agree? | C-CONSISTENCY | all |
| P-7 | Are reliability statements backed by numbers of runs or trials? | C-STATISTICS | §2.2, §3, §4 |
| P-8 | (STEM/diffraction) Are diffraction geometry and lattice angles consistent with the known specimen? | ad hoc; Si diamond-cubic geometry (reviewer's textbook value, unverified) | Fig. 3d,h |
| P-9 | (EDS) Are peak energies consistent with the labelled lines and are acquisition parameters stated? | ad hoc; tabulated X-ray energies (recollection, unverified) | Figs. 3b,f, 5b |
| P-10 | (Tomography) Is resolution or fidelity assessed against tilt sampling and missing wedge? | ad hoc; Crowther criterion, Crowther et al. 1970 (C-014, unverified) | Fig. 4 |
| P-11 | (Record layer) Is schema conformance shown, e.g. validator output? | ad hoc; NXem definition (C-005) | §4 |

No core card was dropped. Techniques with ad hoc items: STEM/diffraction, EDS, electron tomography, NeXus recording.

## B. Reference triage

Record checks used `verify_citations.py` on identifiers this review supplied for the references the paper prints without one.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 7 A-Lab | support for characterization-bottleneck statement | p.1 | matches | author correction 10.1038/s41586-025-09992-y | medium |
| 13/14 Instamatic | prior instrument abstraction | p.1-2 | matches (13) | none found | medium |
| 25 ADAM | prior agentic platform | p.2, 11 | matches; text says "Borch et al.", record lists Spurgeon first | none found | medium |
| 29 AI Safety Report | open-model lag | p.2 | matches | none found | medium |
| 34, 35 pynxtools(-em) | converters need hand-added metadata | p.3 | 34 not found by the lookup (Zenodo DOI not in the registry queried); 35 matches | none found | medium |
| 41, code (Zenodo), 47 (NOMAD) | code and data of this work | p.2, 12 | not found by the lookup; hosts unreachable | not checked | high |
| 44 reconstruction | method basis, Fig. 4d | p.7 | matches | none found | medium |
| 32 NXem | schema | p.3, 9 | not opened at the cited URL (unreachable); definition read from the pynxtools package | not checked | high |

Background, low priority (records that have a DOI or arXiv id and were looked up match; reference 15 differs only by transliteration Uusimäki/Uusimaeki; the others were not checked): 1-6, 8-12, 15-24, 26-28, 30, 31, 33, 36-40, 42, 43, 45, 46. Reference 12's lookup failed (rate limit).

Incomplete citations: none; the running head still carries the template text "Journal Name, [year], [vol.]".

Relevant work not cited: none that the review verified closely enough to name.
