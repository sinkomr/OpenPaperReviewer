# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MEP, 4D-STEM/NBD, HAADF-STEM, EELS, multislice simulation, Fourier filtering, non-rigid registration strain mapping. Ad hoc items are written for MEP, Fourier filtering and strain mapping.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a usable form? | C-AVAILABILITY | data statement |
| P-2 | Are processing steps (reconstruction, filtering, registration) described well enough to repeat? | C-PROCESSING | Methods |
| P-3 | Are unprocessed data shown beside processed ones for headline results? | C-PROCESSING | Figs. 2–5 |
| P-4 | Do features survive reasonable changes of processing parameters? | C-PROCESSING | Figs. 2–5 |
| P-5 | Do reported quantities carry uncertainties and calibrations? | C-UNCERTAINTY | pp. 10–14 |
| P-6 | Is there a control region or simulation where each claimed feature should be absent? | C-CONTROLS | defects, strain |
| P-7 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | pp. 8–15 |
| P-8 | Is the number of particles stated, and do conclusions fit it? | C-STATISTICS | size trends |
| P-9 | Are examples shown chosen by a disclosed rule? | C-STATISTICS | Figs. 1–5 |
| P-10 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Do text, captions, figures and methods agree? | C-CONSISTENCY | whole paper |
| P-12 | Are dose, specimen thickness and depth resolution of each MEP dataset given and adequate for the feature claimed? Benchmark: Chen et al., arXiv:2101.00465 | ad hoc (MEP) | defects, depth |
| P-13 | Is single point-defect contrast calibrated against defect-free scatter or simulation at matched conditions? Benchmark: Bhat et al., arXiv:2409.07663 | ad hoc (MEP) | Fig. 3e,f; Fig. 2f |
| P-14 | Is Fourier separation of overlapping lattices validated on a ground truth containing the claimed defects? Benchmark: unverified judgement | ad hoc (filtering) | Figs. 2–5 |
| P-15 | Is strain measured against an unstrained reference, with a noise floor at experimental dose? Benchmark: Ribet et al., arXiv:2402.10084 (limits of depth-resolved strain) | ad hoc (strain) | Fig. 5 |

No core card was dropped. Blinding and randomization (part of C-CONTROLS) do not apply.

## Part B: Reference triage

The reference list gives no DOIs or arXiv identifiers. Records were checked for the works below; the others are background and were not checked (no identifier in the paper).

| Ref | Role | Cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 12 Castelletto 2014 | background for SiC nanoparticles and emitters | p. 3 | matches (10.1021/nn502719y) | none found | medium |
| 27 Zhou 2012 | sole support for the SiC EELS signature | p. 4 | matches (10.1103/PhysRevLett.109.206803) | none found | high |
| 26 Chen 2021 | basis of MEP depth and resolution claims | pp. 3, 8 | matches (10.1126/science.abg2533) | none found | high |
| 35 Lee 2021 | support for "stacking faults enhance coherence and emissivity" | p. 11 | matches (10.1021/acs.nanolett.1c03013) | none found | medium |
| 36 Zhu 2023 | one of three for "broken bonds degrade" | p. 11 | matches (10.1021/acs.nanolett.3c02880) | none found | medium |
| 59 Gilgenbach | reconstruction package | p. 16 | arXiv:2505.14372 is the preprint (2025); the paper cites the 2026 journal version, not checked | none found | low |

Background, low priority, record not checked: refs 1–11, 13–25, 28–34, 37–58, 60, 61.

Incomplete or placeholder citations: none seen. Ref. 39 is given with article number "1" only; ref. 13 is a conference abstract.

Relevant work not cited:

- Ribet et al., arXiv:2402.10084: depth-resolved (slice-by-slice) strain mapping of nanoparticles by multislice ptychography, with stated depth-resolution limits. A reader would expect it beside the strain method.
- Bhat et al., arXiv:2409.07663: simulation study of MEP sensitivity to vacancies and antisites in SiC. A reader would expect it beside the point-defect identifications.
