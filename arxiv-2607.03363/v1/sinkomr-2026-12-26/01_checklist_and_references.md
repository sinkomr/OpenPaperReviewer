# Phase 1: Checklist and reference triage

## A. Checklist

Ad hoc items were written for: synchrotron single-crystal diffraction (superstructure and CDW satellite search) and high-pressure diffraction (phase identification and refinement). Core card C-AVAILABILITY and the others all apply; in C-CONTROLS, randomization and blinding were dropped as not applicable. No user items (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, structure files and reflection lists available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (pair-intensity test, CDW search, Le Bail fits)? | C-AVAILABILITY | pp. 2-4, SI |
| P-3 | Do quantities carry uncertainties that include calibration (pressure, lattice parameters)? | C-UNCERTAINTY | Figs. 3, 4, S7 |
| P-4 | Is there a positive control for the CDW null (a weak feature of known size detected)? | C-CONTROLS | p. 3 |
| P-5 | Are ordinary alternatives tested: twinning, intergrowth or polytype, multiple scattering, lambda/2, DAC background? | C-CONTROLS | pp. 3-4 |
| P-6 | Is each processing step (reciprocal-space reconstruction, contrast, merging) described? | C-PROCESSING | Figs. 1, 5, S1-S3 |
| P-7 | Is the evidence in proportion to the claim, with conclusions matched to results? | C-EVIDENCE | abstract, p. 6 |
| P-8 | Do samples, values, units and labels agree between text, captions, figures and tables? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers (distances, angles, peak positions, cell relations) be recomputed? | C-CONSISTENCY | Tables S1-S5 |
| P-10 | Is the number of crystals behind each result stated, and are thresholds accompanied by effect sizes? | C-STATISTICS | Fig. 3, p. 2 |
| P-11 | Superstructure refinement: are reflections, Rint, parameters, R for superlattice reflections, GoF and twin law reported (benchmark: IUCr checkCIF criteria; unverified judgement) | ad hoc | Tables S1, S2 |
| P-12 | CDW search: do the searched regions contain the predicted wave vectors, and is the detection limit converted to displacement per sublattice with a structure-factor model? (benchmark: Ramakrishnan et al., C-002) | ad hoc | p. 3, Fig. S3 |
| P-13 | High-pressure refinement: are bond lengths and displacement parameters physically reasonable, and data completeness stated? (benchmark: Xu et al., C-007, for a DAC single-crystal structure determination) | ad hoc | Tables S3-S5 |
| P-14 | Phase assignment under pressure: is instrumental resolution shown, pressure medium stated, and structure measured at the temperature of the transport it is compared with? (benchmark: Shi et al., C-008, He-medium revisit) | ad hoc | Figs. 3, 4 |

## B. Reference triage

Record checks: `verify_citations.py` on the references with identifiers (2026-12-26); no notices were reported on any record. Publisher pages were not searched further for notices.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 23 Li et al. | comparison structure; source of SC dome; synthesis | throughout | matches | high |
| 30 Ramakrishnan et al. (arXiv) | trilayer CDW and phase sequence | pp. 4-6 | matches (script flags year) | high |
| 14 Khasanov et al. | support for "no displacive CDW" in La3Ni2O7 | p. 5 | matches | high |
| 28 Tsunoda et al. | canonical CDW amplitude; exchange striction | pp. 3, 5, 6 | not found (DOI guessed; printed reference has none) | high |
| 37 Pouget et al. | canonical CDW amplitude | p. 5 | matches; page printed as "L" | high |
| 39 Zhang et al. | trilayer CDW | p. 5 | matches; author list garbled as printed | high |
| 11 Xu et al. | bulk modulus; DAC limitations | pp. 3-4 | found as doi:10.1021/acs.jpcc.5c07252 | high |
| 17 Puphal et al. | 12 GPa for undoped compound | p. 4 | matches | medium |
| 26 Zhao and Botana (arXiv) | DFT occupancy and phase diagram | pp. 3-4 | matches | medium |
| 40 Plokhikh et al. | smaller SDW amplitude for n = 2 | p. 5 | incomplete (no article number) | medium |
| 46 Kumar et al.; 47 Zhan et al. | comparable bulk moduli and electron-phonon coupling of n = 2, 3 | p. 6 | match | medium |
| 48 Boetzel et al. (arXiv) | tetragonality destabilizes SDW | p. 6 | matches (diacritic flag) | medium |
| 9 Shi et al. | SC in both structures | p. 1 | matches | medium |

Background, low priority (records match unless noted): 1-8, 10, 12, 13, 15, 16, 18-22 (22 not checked, printed without article number), 24 (arXiv year differs from journal year), 25, 27 (not checked), 29 (not found by the guessed DOI), 31 (not checked), 32, 33 (not found by the guessed DOI), 34, 35 (not checked), 36 (printed volume "97, 104"; the record is Nature Physics 10, 97), 38, 41, 42 (not found by the guessed DOI), 43, 44, 45.

**Incomplete citations:** [4] lacks the volume; [27] prints no volume; [35] has no arXiv identifier; [40] no article number; [36] volume and page garbled.

**Relevant work not cited:** Misawa et al., arXiv:2603.25119 (C-004), a synchrotron single-crystal study reporting weak charge-order reflections in La3Ni2O7 and La2PrNi2O7; a reader would expect it beside a null CDW search in a sister compound. Only v2 was read; v2 is dated after the paper under review.
