# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: flux growth, PXRD, EDX, magnetization, specific heat, resistivity (including T0 and Tc from resistivity), chemical-pressure comparison with hydrostatic pressure, CEF modelling, Abrikosov-Gorkov (AG) pair-breaking fit. Ad hoc items were written for resistive transition temperatures, chemical-pressure mapping and the AG fit.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis details available? | C-AVAILABILITY | data statement, SM |
| P-2 | Do reported quantities carry uncertainties, propagated into derived values, with calibration stated? | C-UNCERTAINTY | Figs. 1, 4, 5, S4 |
| P-3 | Is there a control in which the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | disorder, Kondo and itinerancy interpretations |
| P-4 | Are smoothing, derivative, fitting and normalization steps described and robust? | C-PROCESSING | Figs. S1, S3, S4, 3 |
| P-5 | Do headline claims rest on evidence in proportion, with independent methods, and conclusions matched to results? | C-EVIDENCE | abstract, summary |
| P-6 | Are sample lists, values and units consistent everywhere, recomputable, and shown by the figures? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent samples stated, and are analysis choices disclosed? | C-STATISTICS | all x-dependences |
| P-8 | Are resistive Tc and T0 confirmed by a bulk probe, given inhomogeneity? | ad hoc (benchmark: Semeniuk et al. 2023, doi:10.1103/PhysRevB.107.L220504) | Figs. 4, 5, 6 |
| P-9 | Is the change from La compared with batch-to-batch variation of undoped crystals? | ad hoc (same benchmark) | Figs. 4, 5 |
| P-10 | Is the pressure equivalence checked against the measured pressure dependences, with anisotropy and bulk-modulus caveats? | ad hoc (benchmark: Pfeiffer et al. 2024, doi:10.1103/PhysRevLett.133.126506) | Fig. 5 |
| P-11 | Does the AG analysis use a measured residual resistivity, stated Tc0, converged parameters with uncertainties, and the actual La content? | ad hoc (unverified judgement) | SM III, Fig. 6 |

No core card was dropped. The blinding and randomization question of C-CONTROLS does not plainly apply.

## Part B: Reference triage

Record checks were run with verify_citations.py on 50 references that have a DOI. All matched except [19], where the only difference is the spelling Blawat/Bławat of the first author. No retraction or correction was reported. [38], [42], [48], [49], [52] have no checkable DOI record here (not checked).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] Khim 2021 | source of Hc2; growth; CEF parameters; pristine χ | pp. 1–3 | matches | high |
| [30] Pfeiffer 2024 | positive-pressure data and basis of the expectation | pp. 1, 4, 5 | matches | high |
| [36] Petrovic 2002 | comparison data | Fig. 6 | matches | high |
| [40] Ahlheim 1988 | comparison data | Fig. 6 | matches | high |
| [18] Semeniuk 2023 | growth method; in-plane field behaviour | pp. 1, 2 | matches | medium |
| [17] Hafner 2022 | itinerant scenario; in-plane field | pp. 1, 5 | matches | medium |
| [39] Ali 2023 | bulk modulus (number) | p. 4 | matches | medium |
| [21] Christovam 2024 | quasi-quartet ground state | pp. 1, 3 | matches | medium |
| [24] Khanenko 2025 | non-Fermi-liquid behaviour | p. 1 | matches | medium |
| [35] Očko 2001 | anisotropic expansion of (Ce,La)Cu2Si2 | p. 2 | matches | medium |
| [37] Landaeta 2022 | bonding argument | p. 2 | matches | low |

Background, low priority (records match unless noted above): [2–16], [19], [20], [22], [23], [25–29], [31–34], [41], [43–47], [50], [51], [53–55].

Incomplete or placeholder citations: Ref. [38] has "[URL]"; Fig. S4 caption refers to "Eq. R1", which does not exist; [42] is cited through an OSTI link.

Relevant work not cited: none named.
