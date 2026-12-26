# Phase 1: Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for: fluorescence counting and tracking in microchannels (P-12, P-13), pressure-driven rectangular-duct flow (P-14), and fitting of a kinetic exchange model (P-15, P-16). P-16 has a verified benchmark (ref. [35] of the paper). P-12 to P-15 have no verified benchmark and stand as unverified judgement.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties with stated origin, carried into derived values? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is the normalisation C0 and the instrument calibration described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which accumulation should be absent? | C-CONTROLS | Fig. 1D |
| P-5 | Is each alternative behind a headline interpretation tested by measurement? | C-CONTROLS | Sec. C |
| P-6 | Are processing and fitting steps described well enough to repeat? | C-PROCESSING | Methods, model |
| P-7 | Does more than one independent line support each headline claim? | C-EVIDENCE | headline claims |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-9 | Do text, captions, figures and supplement agree, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-10 | Is the number of independent experiments stated, and is scatter in keeping? | C-STATISTICS | Figs. 2, 3 |
| P-11 | Are analysis choices (steady-state window, exclusions) disclosed? | C-STATISTICS | Methods |
| P-12 | Is the counted depth and detection efficiency established for 12.4 µm channels and near edges? | ad hoc (unverified) | concentration |
| P-13 | Is the steady state demonstrated rather than assumed? | ad hoc (unverified) | Css |
| P-14 | Do stated flow quantities agree with the rectangular-duct solution? | ad hoc (unverified) | flows |
| P-15 | Are fitted parameters identifiable from the data, with independent tests not used in the fit? | ad hoc (unverified) | Sec. C |
| P-16 | Is the effective dispersion consistent with the two-state formula at the quoted rates? | ad hoc, [35] | Eq. (10), Fig. S7 |

No core card was dropped. From C-CONTROLS the blinding item and from C-CONSISTENCY the duplicated-panel item found nothing to apply to beyond the model-versus-data panels.

## Part B: Reference triage

Record checks were made with verify_citations.py on DOIs the reviewer supplied (the list prints none).

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] | prior accumulation past a constriction; continuum model | intro | matches | none found | high |
| [7] | edge transport, upstream swimming | intro, model | matches | none found | high |
| [8] | enrichment in narrow ducts; escape mechanism | intro, axial variation | matches | none found | high |
| [35] | basis of Eq. (10) | Sec. C, SI | matches (DOI 10.1016/j.jelechem.2010.08.017) | none found | high |
| [3] | recent contamination model | intro, model | matches | none found | medium |
| [36] | run-time distribution used in simulations | SI, axial | matches | none found | low |
| [5] | upstream motility | intro | mismatch: volume printed 105, record 102 | none found | low |
| [17] | wall redistribution | intro | cited as "preprint (2014)"; published as J. Fluid Mech. 777, 482 (2015) | not checked | low |

Background, low priority: [2], [4], [6], [9]-[16], [18]-[34], [37]-[41]. Of those checked by DOI ([4], [6], [9]-[16], [18], [19], [21], [22], [34], [39]) all matched; [2], [20], [23]-[33], [37], [38], [40], [41] were not checked. [39]'s printed title includes the subtitle and matches.

Incomplete citations: none with a missing list entry. Uncited relevant work: none named.
