# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: XAS/XLD, XMCD, bias-dependent HAXPES, magnetometry (exchange bias), P-E/I-V measurements. Ad hoc items are written for HAXPES, XAS/XMCD, magnetometry and P-E loops.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Are fit models and processing steps described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 2, 3, S2, S3 |
| P-3 | Do quoted quantities carry uncertainties with a stated origin, carried into derived ones? | C-UNCERTAINTY | H_EB, peak shifts, fit areas, Pr |
| P-4 | Are calibrations described (photon energy, binding-energy reference, magnet field)? | C-UNCERTAINTY | XAS, HAXPES, SQUID |
| P-5 | Is there a control where the effect should be absent (single layers, zero bias, return to zero)? | C-CONTROLS | all |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline claims |
| P-7 | Is the sample count stated, with repeats? | C-STATISTICS | all (randomization and blinding items dropped: not applicable to this design) |
| P-8 | Do samples and values agree across abstract, text, figures and supplement? | C-CONSISTENCY | all |
| P-9 | Do derived numbers recompute, and do figures show what the text says? | C-CONSISTENCY | all |
| P-10 | Are separate measurements shown by separate data? | C-CONSISTENCY | Figs. 2, 4, S4, S5 |
| P-11 | Is there more than one independent measurement per headline claim, and do they agree? | C-EVIDENCE | headline claims |
| P-12 | Do conclusions match the results in strength? | C-EVIDENCE | abstract, conclusion |
| P-13 | Do any values exceed established limits (current, switched charge)? | C-EVIDENCE | Fig. S3, Table-1 |
| P-14 | Bias HAXPES: are rigid electrostatic shifts separated from valence changes, and is the implied charge physically possible? | ad hoc (electrostatics; own calculation, unverified judgement) | Fig. 3, Table-1 |
| P-15 | Fe L-edge valence: is the assignment checked against Fe2+/Fe3+ reference line shapes? | ad hoc (C-001) | Figs. 2b, 4f |
| P-16 | Small loop shifts: is magnet remanence controlled and the field history stated? | ad hoc (C-002) | Figs. 4b-d, S5 |
| P-17 | P-E loops: is leakage separated from switched charge (saturation, PUND)? | ad hoc (C-003) | Fig. S3 |
| P-18 | Electron-yield probing depth and saturation: is the buried layer's signal accounted for? | ad hoc (C-004) | Figs. 2, 4 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` (lookups that returned HTTP 429 were rerun and matched).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Fuchs 2008 | LCO film ferromagnetism | pp. 4, 7 | matches | none | medium |
| [13] Li 2023 | LCO transition; spin states | pp. 4, 7, 13, 15 | matches | none | medium |
| [15] Merz 2010 | sole support for Co4+ assignment from shift | p. 7 | matches | none | high |
| [17] Meng 2019 (in [16-18]) | Fe XAS valence | p. 8 | matches | correction (2023) | high |
| [21] Zhao 2022 | Fe t2g reading | p. 9 | matches | none | high |
| [27] Hill 2024, [28] Park 2007 (in [27-28]) | Fe2+ from binding-energy shift under bias | p. 12 | matches | none | high |
| [32-34] | exchange-interaction signs | p. 14 | [32] identifier broken by a line break in the text; the record for 10.1146/annurev-matsci-070813-113447 was not looked up | none found | medium |
| [S7] Siemons 2014, [S8] Botea 2022 | no structural transition, so BFO polarization unaffected | p. 26 | matches | none | medium |
| [S4-S6] | leakage from Fe heterovalency | p. 25 | matches | none | low |

All other references ([1-9], [11], [12], [14], [16], [18-20], [22-26], [29-31], [33-38], [S1-S3], [S9-S13]): background or method support, low priority. [11] has its DOI broken across a line (lookup of the truncated form fails). The rest match where looked up.

- Incomplete or placeholder citations: none found. Table-of-contents text and "Tittle" headings are draft residue, not citations.
- Uncited work a reader would expect: none named.
