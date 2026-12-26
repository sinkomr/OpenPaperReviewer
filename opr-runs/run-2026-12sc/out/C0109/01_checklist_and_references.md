# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: SNSPD dark- and photon-count characterisation (items P-12 to P-15) and angle-dependent high-field measurement with a rotator (P-16 to P-18). No core card was dropped whole; the blinding and randomisation item of C-CONTROLS does not apply to a single-device instrument study.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | p. 4 statement |
| P-2 | Do the threshold currents and fit parameters carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Are thermometry, field angle and readout gain calibrated and described? | C-UNCERTAINTY | p. 1–2 |
| P-4 | Is there a control for each headline interpretation, and are ordinary alternatives tested? | C-CONTROLS | Figs. 2–4 |
| P-5 | Is each processing step (threshold extraction, normalisation, interpolation, fit) described and robust? | C-PROCESSING | Figs. 2, 3 |
| P-6 | Do headline claims rest on more than one kind of measurement? | C-EVIDENCE | 12 T margin |
| P-7 | Do abstract and summary say no more than the results? | C-EVIDENCE | abstract, p. 4 |
| P-8 | Do values agree between figures, text and captions? | C-CONSISTENCY | all |
| P-9 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | Fig. 3, p. 3 |
| P-10 | How many devices, sweeps and cooldowns lie behind each result? | C-STATISTICS | all |
| P-11 | Is the scatter in keeping with counting statistics, and are analysis choices disclosed? | C-STATISTICS | Figs. 1, 2 |
| P-12 | Is photon detection (not only dark counts) shown under the conditions where operation is claimed? (benchmark: Lawrie 2021 [14]; Polakovic 2020 [13]) | ad hoc | abstract |
| P-13 | Is the bias plateau shown at the operating wavelength(s), given that field effects depend on wavelength and width? (benchmark: van der Maas 2026 [24]) | ad hoc | Fig. 1 |
| P-14 | Does the discriminator threshold stay well below the pulse amplitude over the whole mapped range? (benchmark: van der Maas 2026 [24], which notes the effect) | ad hoc | Fig. 2 |
| P-15 | Is the bias current at which pulse amplitude is measured stated, and does amplitude follow (I_bias − I_ret)? (benchmark: Kerman 2006 [23]) | ad hoc | Fig. 4 |
| P-16 | Is the zero of the field angle located by measurement and its uncertainty given? (unverified judgement) | ad hoc | Figs. 2, 3 |
| P-17 | Is the in-plane field direction relative to the wires, and the field polarity, stated? (benchmark: Lawrie 2021 [14]) | ad hoc | p. 2 |
| P-18 | Is interpolated or extrapolated area of a map distinguished from measured area? (unverified judgement) | ad hoc | Fig. 2b, c |

## Part B: Reference triage

Records were looked up by identifier with `verify_citations.py`. The paper's list prints no DOIs except two arXiv numbers; the DOIs used for lookup were supplied by the review and confirmed by the registry's author, title and year.

| Ref. | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 11 Engel 2012 | support for dark/photon contrast and hairpin asymmetry | p. 2, 3 | matches | none | high |
| 12 Lusche 2014 | support for orientation/field behaviour, kinks | p. 1–3 | matches | none | high |
| 13 Polakovic 2020 | prior 5–6 T operation; gap statement | p. 1 | matches | none | high |
| 14 Lawrie 2021 | same | p. 1 | matches | none | high |
| 15 Vodolazov 2015 | mechanism; kinks | p. 2, 3 | matches | none | high |
| 16 McNaughton 2022, 17 Vodolazov 2013, 18 Morgan-Wall 2015 | vortex-row explanation | p. 3 | match | none | medium |
| 19 Chibotaru 2000 | T_c shoulder as vortex reconfiguration | p. 3 | matches | none | medium |
| 20 Engel 2008 | weaker feature at 4 K | p. 3 | matches | none | medium |
| 21 Xi 2010, 22 Lee 2023 | pair breaking at large total field | p. 3 | 21 matches (title carries markup); 22 matches as doi:10.1038/s41467-023-38422-8 | none | low |
| 23 Kerman 2006 | basis of Eq. 1 | p. 3 | matches | none | medium |
| 24 van der Maas 2026 | outlook on device design | p. 4 | matches | none | medium |
| 26 Sarkar 2026 | outlook | p. 4 | matches | none | low |

Background, low priority: 1–10 and 25. Ref. 7 (Chiles 2022) carries publisher correction records on Crossref (dated 2022-09-29 and 2022-12-22); no claim leans on its corrected content. Ref. 9 was checked under article number 122447. Ref. 4 matched on Crossref by title search as doi:10.1063/5.0246490.

No placeholder citations. Uncited work a reader would expect: none that a finding rests on. An OSTI dataset record for this paper exists (see Topic on availability in `05_methods.md`).
