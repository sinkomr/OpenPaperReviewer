# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: X-ray reflectometry and diffraction, polarized neutron reflectometry (PNR), SQUID-VSM magnetometry, cross-section STEM, magnetic domain imaging (XMCD-PEEM, MOKE) and micromagnetic simulation. Ad hoc items are written for all six.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are sample numbers and uncertainties given, and does scatter fit them? | C-STATISTICS, C-UNCERTAINTY | Figs. 2, 5 |
| P-2 | Is there a control where the effect should be absent (no buffer; Si reference)? | C-CONTROLS | Figs. 5, 7 |
| P-3 | Do comparisons change one variable at a time? | C-CONTROLS | Fig. 8 |
| P-4 | Are all fitted layers reported and carried into the conclusions? | C-EVIDENCE, C-CONSISTENCY | Fig. 7, S Figs. 5-8 |
| P-5 | PNR: is layer resolution compared with the Q range, are posteriors shown, does the integrated moment match magnetometry? Benchmark for magnetic SLD conversion: C-010. | ad hoc | Figs. 6, 7 |
| P-6 | XRD: are weak peaks near strong substrate peaks checked against source lines (W L, Cu Kβ) and against the Scherrer limit set by film thickness? Benchmark: C-001. | ad hoc | Fig. 3g,h |
| P-7 | Magnetometry: do moments agree with the calibration, with area and thickness uncertainty? (unverified judgement) | ad hoc | Fig. 5c |
| P-8 | Can derived quantities (Keff, KU) be recomputed from stated inputs? | C-CONSISTENCY | Fig. 5b, S Table 1 |
| P-9 | XRR: does the fit cover the superlattice peak, with parameter uncertainties? (unverified judgement) | ad hoc | Fig. 3 |
| P-10 | STEM: is projection through an inclined step excluded, with chemical mapping and more than one edge? (unverified judgement) | ad hoc | Fig. 4 |
| P-11 | Domain imaging: are the demagnetization state, number of fields and topography registration given? (unverified judgement) | ad hoc | Fig. 8 |
| P-12 | Do image scale bars and Fourier-space axes agree? | C-CONSISTENCY | Fig. 8 |
| P-13 | Micromagnetics: are parameters measured, and is the simulated length scale that of the experiment? (unverified judgement) | ad hoc | S Sec. 3 |
| P-14 | Is any spin-torque or transport measurement behind device statements? | C-EVIDENCE | Abstract, p. 9 |
| P-15 | Are data, code and the referenced supplementary items available? | C-AVAILABILITY | p. 10, S |
| P-16 | Do cited works say what they are cited for? | C-EVIDENCE | p. 1-2, 7 |

C-PROCESSING applies (background subtraction, drift correction, fitting, FFT) and is covered by P-5, P-9, P-12. No core card was dropped.

## Part B: Reference triage

Record check: the DOIs of refs. [1]-[38], [41] and [42] that have journal records were looked up with `verify_citations.py`. Returned first authors, titles, venues and years agree with the paper's list on inspection (the script's "mismatch" lines for background entries arose because placeholder reference strings were submitted). Notice found: ref. [8] (Moreau-Luchaire et al.) carries an erratum, doi:10.1038/nnano.2016.107; no claim leans on it. Refs. [39], [40], [43], [44] were not checked; [43] has the identifier "TBD" and [44] a placeholder URL.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [25] Pan 2022 | support for prior-work statement; buffer use | p. 1, 7 | matches | none | medium |
| [26] DC 2018 | same | p. 1, 7 | matches | none | medium |
| [27] Rojas-Sánchez 2014 | cited for PMA against Pt thickness | p. 2 | matches | none | medium |
| [28] Zahnd 2018 | source of Ta spin diffusion length | p. 1 | matches | none | medium |
| [36], [37], [38] | cited for PMA against Pt thickness | p. 2 | matches | none | medium |
| [22] Bersweiler 2016 | interface quality; related Pt-thickness trend | p. 1 | matches | none | medium |
| [41] Maranville 2016 | PNR conversion factor | p. 6 | matches | none | medium |

Background, low priority: [1]-[21], [23], [24], [29]-[35], [39], [40], [42] ([8] carries an erratum).

Incomplete or placeholder citations: [43] "https://doi.org/TBD"; [44] "[URL will be inserted by publisher] for for details".

No uncited work is proposed.
