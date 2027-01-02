# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

- P-1 (C-AVAILABILITY) Are data and code available? Whole paper.
- P-2 (C-AVAILABILITY) Is the analysis and simulation described well enough to rewrite? Pp.17-21, Table S2.
- P-3 (C-UNCERTAINTY) Do reported quantities carry uncertainties and calibration? ON/OFF, voltages, binding energies, model parameters.
- P-4 (C-CONTROLS) Is there a control where the effect should be absent (undoped STO devices, unswitched electrode, series-resistance check)?
- P-5 (C-CONTROLS) Are ordinary alternatives to headline interpretations tested by measurement?
- P-6 (C-PROCESSING) Are XPS fitting and curve fitting steps described and robust?
- P-7 (C-EVIDENCE) Is evidence in proportion for tier-3 claims, with independent lines?
- P-8 (C-EVIDENCE) Do conclusions match results?
- P-9 (C-CONSISTENCY) Same samples and values everywhere; figures show what text says; numbers recomputable.
- P-10 (C-STATISTICS) Number of devices and cycles; choice of examples; scatter against noise.

Dropped: blinding and randomisation (C-CONTROLS 2), not applicable to this design.

Ad hoc items. Techniques: DC I-V switching, XPS, compact-model simulation, XRR/XRD/SEM/EDX (no ad hoc items for the last group). No benchmark source for these items was opened; they are unverified reviewer judgement.

- P-11 (ad hoc, RRAM) Are compliance, sweep step/dwell, device statistics and an endurance series reported?
- P-12 (ad hoc, RRAM) Is filamentary conduction tested (area scaling, temperature dependence of LRS, local probe)?
- P-13 (ad hoc, XPS) Do doublets keep the 2j+1 area ratios (p 2:1, d 3:2) and a common splitting?
- P-14 (ad hoc, XPS) Can XPS (nm depth, large spot) see the region the claim is about?
- P-15 (ad hoc, model) Are fitted parameters fewer than, and independent of, the features claimed to be explained?

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 42 Chung 2022 | basis of the gap-dynamics model | p.18 | matches | none reported | high |
| 43 Ranjith 2008 | cited for the current decomposition | p.19 | matches | none reported | high |
| 37 Idriss 2021 | O 1s assignment | p.12 | matches (the script flag is a parsing artefact of the reference split) | none reported | high |
| 29 Maier 2016 | Mn site and valence | p.3 | matches | none reported | high |
| 12 Murugan 2026 | 2% Mn, forming-free, O 1s assignment | pp.3, 4, 10, 14 | matches | none reported | high |
| 10 Asapu 2017 | parallel-filament picture | pp.3, 4, 16 | matches | none reported | medium |
| 41 Sze (textbook, no DOI) | Esaki peak voltage | pp.17, 19 | not checked | not checked | medium |
| 13 Yang 2023 | 2% Mn, Ti4+ | pp.3, 4, 12 | matches | none reported | low |

Background, low priority: 1-9, 11, 14-28, 30-36, 38-40. Records looked up with verify_citations.py: all match the DOI record (37 as noted); no retraction or correction was reported.

Incomplete citations: ref 41 has no edition or pages. No placeholders in the text.

Uncited work: none named.
