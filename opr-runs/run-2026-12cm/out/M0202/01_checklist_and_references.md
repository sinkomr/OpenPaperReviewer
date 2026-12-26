# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: PFM (spectroscopy and poling), SKPFM, Raman, HAADF-STEM displacement mapping, THz-TDS, an analytic electrostatic model. Ad hoc items were written for PFM, STEM displacement mapping and the model. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and calibration? | C-UNCERTAINTY | PFM, TEM, Raman, model |
| P-3 | Is there a control in which the effect should be absent, matched in all else? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Are the ordinary alternatives tested by measurement? | C-CONTROLS | switching, SKPFM, TEM |
| P-5 | Are processing steps described and raw data shown? | C-PROCESSING | TEM, Raman, PFM |
| P-6 | Does evidence match the size of the claim; are there independent lines? | C-EVIDENCE | headline claims |
| P-7 | Are values within established limits? | C-EVIDENCE | TEM displacement, model |
| P-8 | Same samples and values everywhere; do numbers recompute; do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-9 | Sample size, replication, representative selection | C-STATISTICS | all |
| P-10 | Is PFM hysteresis/poling contrast distinguished from charge injection, electrostatic force and ionic effects (AC-amplitude dependence, contact-KPFM, relaxation, post-poling KPFM)? | ad hoc (Balke 2015, doi:10.1021/acsnano.5b02227; Vasudevan 2017, doi:10.1063/1.4979015) | switching claims |
| P-11 | Are phase and amplitude both shown for written domains? | ad hoc (same) | Figs. 2A, 3A–D |
| P-12 | Are STEM cation displacements defined relative to the local sublattice, with drift/tilt controls, and compared with known polar perovskites? | ad hoc (BaTiO3 reference values, arXiv:2610.30210; Born charges, arXiv:cond-mat/9805013); the drift/tilt part is unverified judgement | Fig. 4 |
| P-13 | Does the electrostatic model include every conductor in the stack and reproduce the measured soft-mode frequency? | ad hoc (unverified judgement; basic electrostatics) | Eq. (2) |

## Part B: Reference triage

Records checked with verify_citations.py (DOIs added by the reviewer where the paper gives none). All matched for the refs below; no retraction or correction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [31] Haeni 2004 | strain does not explain ferroelectricity | p. 3 | matches | high |
| [32] Jang 2010 | defects promote polar distortion; Raman | pp. 2, 9 | matches | high |
| [36] Ashida 2020, [37] Latini 2021 | theoretical basis: cavity favours ferroelectricity | pp. 2, 12 | matches | high |
| [38] Curtis 2023 | theoretical basis: cavity suppresses | pp. 2, 12 | matches | high |
| [46] Štrkalj 2019 | support for screening argument | p. 13 | matches | medium |
| [34] Rabuffetti 2008 | first-order Raman | pp. 2, 9 | matches | medium |
| [47] Jesse 2008 | nucleation/coercive bias definition | p. 27 | matches | medium |
| [20] Müller 1979, [22] Fauqué 2022, [24] Li 2019, [25] Nova 2019 | background on STO | p. 2 | match | low |

Other references ([1]–[19], [21], [23], [26]–[30], [33], [35], [39]–[45], [48]): background, low priority; not checked (the list gives no DOI or arXiv identifier).

- Placeholder citations: none. [42] is printed with page range "2950–6360", which looks like a journal ISSN rather than pages (cosmetic). [48] carries no volume or article number.
- Relevant work not cited: the PFM artefact literature (Balke et al., ACS Nano 9, 6484 (2015); Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017)), which a reader would expect in a paper whose main evidence is PFM on a nominally paraelectric film.
