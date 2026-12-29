# 01 Checklist and reference triage

## Part A: Checklist

Core cards C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS; none dropped. Techniques: SEM grain sizing, XRD, XPS, Raman/PL, UV–vis Tauc, TLM, junction I–V, two-frequency C–V. Ad hoc items written for TLM, C–V, Raman and Tauc.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole |
| P-2 | Do reported quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | Figs. 4–8 |
| P-3 | Is there a control that isolates nucleation-layer removal from the plasma treatment itself? | C-CONTROLS | Figs. 7, 8 |
| P-4 | Were blinding, ordering or exclusion rules stated? | C-CONTROLS | Figs. 4, 8 |
| P-5 | Are processing steps (grain sizing, baselines, α, Tauc fit range) described? | C-PROCESSING | Figs. 4–6 |
| P-6 | Is the evidence proportional, with more than one line for headline claims? | C-EVIDENCE | headline |
| P-7 | Do values agree between text, figures, equations and cited earlier work? | C-CONSISTENCY | whole |
| P-8 | Are numbers of independent membranes and devices stated? | C-STATISTICS | Figs. 4, 7, 8 |
| P-9 | TLM: are geometry, fits and specific contact resistivity or transfer length given? | ad hoc (C-009) | Fig. 7 |
| P-10 | High–low C–V: is series resistance or conduction loss excluded or corrected before C differences are read as trap capacitance? | ad hoc (C-002) | Fig. 8c |
| P-11 | C–V: is the junction area given and the Dit arithmetic reproducible? | ad hoc (C-002) | Eq. (1), Fig. 8 |
| P-12 | Raman: are excitation wavelength, probed depth and G-band fitting treated? | ad hoc (C-011) | Fig. 5 |
| P-13 | Tauc: is the validity of the extrapolation addressed? | ad hoc (C-012) | Fig. 6 |

## Part B: Reference triage

Record check by `verify_citations.py` on all 34 DOIs: 33 match, 1 mismatch ([23]). One notice: [33] carries an author correction (acknowledgements only, C-003).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] | earlier values for top/bottom surfaces (bandgap, B 1s, XRD, Rsh); growth method | pp. 3–13 | matches | high |
| [33] | basis of Eq. (1) | p. 19 | matches; author correction | high |
| [31] | precedent for dispersion from interface states | p. 18 | matches | high |
| [9] | prior nucleation-side etching; novelty | p. 3 | matches | medium |
| [10] | prior nucleation-side etching; novelty | p. 3 | matches | medium |
| [16] | hydrogen at grain boundaries, depth trend | p. 11 | matches | medium |
| [8], [28] | conductivity near nucleation interface; contact doping | p. 15 | matches | medium |
| [30] | p+-Si/p-diamond rectification | p. 16 | matches | medium |
| [23] | optical scattering; Si transfer printing | pp. 13, 14 | mismatch: cited as "S. Liu, Y. Liu, J.-H. Seo, Z. Ma, and W. Zhou"; record's first author is Hongjun Yang | low |

Background, low priority, records matching: [1]–[3], [5]–[7], [11]–[15], [17]–[22], [24]–[27], [29], [32], [34].

No placeholder citations found. No uncited work is proposed.
