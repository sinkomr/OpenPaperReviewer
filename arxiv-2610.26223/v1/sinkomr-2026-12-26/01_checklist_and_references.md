# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS). Dropped: blinding/randomization (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2), which do not apply to a metrology description.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available or described precisely enough? | C-AVAILABILITY | Sec. VI.D, X |
| P-2 | Does each value carry an uncertainty with stated origin? | C-UNCERTAINTY | Figs. 3-5, Table II |
| P-3 | Are probe, projection and calibration corrections propagated? | C-UNCERTAINTY | Eqs. B1, B8, C3 |
| P-4 | Is there a reference measurement with known geometry? | C-CONTROLS | App. E |
| P-5 | Are processing steps and parameters complete and consistent? | C-PROCESSING | Sec. VI.C-D |
| P-6 | Do results survive changes of filter and threshold choices? | C-PROCESSING | Rρ, Fig. 2, Fig. 5 |
| P-7 | Are the conclusions no stronger than the results? | C-EVIDENCE | Abstract, V |
| P-8 | Do text, figures, captions and appendices agree? | C-CONSISTENCY | all |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | IV.B, App. G |
| P-10 | Are sample numbers and replication units stated? | C-STATISTICS | Figs. 3-5 |
| P-11 | Is the image treated as tip-surface dilation, so that image protrusions bound the tip radius? | ad hoc (tip reconstruction); benchmark Villarrubia 1997 [C-006] | App. C, E |
| P-12 | Is tilted-scan height converted to lateral position with the right trigonometry? | ad hoc (tilted AFM); benchmark Yoo et al. 2022 [C-007] | Eq. B1 |
| P-13 | Are roughness values compared only at equal spatial bandwidth? | ad hoc (surface texture); benchmark unverified judgement | Figs. 3f-h |
| P-14 | Is curvature (a second derivative) tested against noise and pixel size? | ad hoc (profile analysis); benchmark unverified judgement | Rρ, ρmin |
| P-15 | Is repeatability separated from reproducibility by repeated measurement with several probes? | ad hoc (metrology); benchmark Yoo et al. 2022 [C-007] | Fig. 3h, App. G |

Techniques given ad hoc items: tilted intermittent-contact AFM, tip-radius estimation and correction, roughness filtering and curvature analysis.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] Martinis 2022 | theoretical basis of Eq. 1-2 | II.B | matches | none found | high |
| [11] Quintana 2014 | support for "sidewall angles may influence coherence" | I, II.B | matches | none found | medium |
| [12] Kim 2025 | same; sidewalls and loss | I, II.B | matches | none found | medium |
| [13] Murthy 2025 | same; descriptor motivation | I, II.B | matches | none found | medium |
| [16]/[19] Kizu 2020 | prior tilted-AFM roughness metrology | I | matches | none found | medium |
| [20] Yoo 2022 | prior 3D-AFM sidewall roughness | I | matches | none found | medium |
| [42] López-Núñez 2025 | number: λ ≈ 60 nm | II.B | matches | none found | medium |
| [54] Villarrubia 1997 | tip estimation | App. C | matches | none found | high |
| [62] NioProbe sheet | characterizer description | App. E | not checked (product sheet "received together with the item") | not checked | high |
| [63] Liu et al. 2008 | characterizer radius < 5 nm | App. E | matches (record gives no year) | none found | high |

Background, low priority: [1]-[7], [9], [10], [14], [15], [17], [18], [21]-[41], [43]-[53], [55]-[61]. Records checked for those with a DOI or arXiv identifier that was looked up: all exist. [5] carries a published correction (doi:10.1038/s41534-019-0178-3); it is background only. [59] prints "Kyhle" where the record has "Kühle". [25], [26], [27], [33], [36], [37], [40], [41], [44], [45], [47], [49]-[53], [56], [57], [62] were not looked up by identifier.

Incomplete or duplicate citations: [16] and [19] are one paper; [28] and [45] are one work (journal version and arXiv version); [52], [53], [62] are product pages.

Uncited work: none that a finding rests on.
