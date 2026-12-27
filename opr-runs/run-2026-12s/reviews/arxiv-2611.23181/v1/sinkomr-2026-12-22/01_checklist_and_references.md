# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: flux growth, XRD/EDS, SQUID/VSM magnetometry, magnetocaloric analysis by the Maxwell relation, calorimetry, resistivity and high-field magnetoresistance. Ad hoc items written for magnetocaloric analysis, calorimetry and magnetotransport. No core card was dropped; the blinding part of C-CONTROLS does not apply to this kind of measurement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Sec. III |
| P-3 | Are instrument calibration and sample geometry (demagnetization) described? | C-UNCERTAINTY | Sec. II |
| P-4 | Are alternatives to the headline interpretations tested by measurement? | C-CONTROLS | Sec. III |
| P-5 | Are background subtraction, fitting and integration steps described and robust? | C-PROCESSING | Figs. 7–9 |
| P-6 | Do evidence strength and independent techniques match each headline claim? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do text, abstract, captions and figures agree with one another? | C-CONSISTENCY | whole paper |
| P-8 | Can quoted derived numbers be recomputed from the paper's data? | C-CONSISTENCY | Figs. 6–9 |
| P-9 | Do panels presented as separate measurements show separate data? | C-CONSISTENCY | all figures |
| P-10 | How many crystals, and does scatter fit the measurement? | C-STATISTICS | Sec. II |
| P-11 | Does ∆SM agree with what the magnetization (and ideally heat capacity) imply? Benchmark: Pecharsky & Gschneidner, J. Appl. Phys. 86, 565 (1999) [C-007] | ad hoc | Fig. 9 |
| P-12 | Across first-order, hysteretic transitions, is the measurement protocol and sweep branch stated? (unverified judgement: no benchmark opened) | ad hoc | Sec. III C |
| P-13 | Is Cmag obtained with a lattice reference or a background fit whose uncertainty is shown? Benchmark: the LuAlGe-referenced analysis of the same compounds in C-001 | ad hoc | Fig. 8 |
| P-14 | Is γ taken where the lattice/magnetic terms permit it (CP/T bounds γ from above at low T)? (unverified judgement: thermodynamic reasoning) | ad hoc | Fig. 7 |
| P-15 | Are quantum-oscillation and high-field-transition claims backed by shown data and an analysis (background, FFT, field directions)? (unverified judgement) | ad hoc | Sec. III D |

## Part B: Reference triage

Record checks: DOI/arXiv lookups with verify_citations.py for the entries marked "matches"; other entries by Crossref bibliographic search, which returned a matching title for most and was rate-limited (HTTP 429) for the rest.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Slade et al. | comparison; transport behaviour; independent study of the same compounds | Intro, III D | matches (arXiv:2609.29794) | none found | high |
| [25] Laha et al. | number (Gd TN); background | Intro, III B | matches | none found | high |
| [5] Chang et al. | basis of "Weyl family" | Intro | matches | none found | high |
| [26] Kumar et al. (TbAlGe) | comparison; easy-axis context | Intro, III B, E | matches | none found | medium |
| [23] Wang et al. | prior polycrystal work, lattice constants | III A | matches | none found | medium |
| [32] Bouvier et al. | basis of background subtraction | III C | matches | none found | medium |
| [33] Lipika et al. | basis of background subtraction | III C | matches (arXiv:2610.06732) | none found | medium |
| [10] Klepp & Parthé | support for I41md correction | Intro | matches | none found | medium |

Background, low priority, record found or not checked, no problem noted: [1]–[4], [6]–[9], [11]–[16], [18]–[22], [24], [28]–[31], [34]–[55] (a bibliographic search was rate-limited for several; those are not checked). [17] Sanchez et al. carries a published correction (doi:10.1038/s41467-022-29127-5); it is background only.

- **Incomplete citations:** none seen as placeholders. [6] and [7] (Na3Bi, Cd3As2 Dirac semimetals) are cited, with [4], [5], [8], for RAlGe being Weyl candidates; [29], [30] (Tb compounds) for single-ion anisotropy of Dy; [10] (RPtSi, 1982) for a "recent" correction of RAlGe structures.
- **Relevant work not cited:** none identified beyond what is cited; [27] is cited but its results on the same two compounds are not compared.
