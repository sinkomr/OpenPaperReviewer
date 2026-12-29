# Review of "Pair distribution function oscillations at electrostatically stabilized nanocrystal surfaces reflect nanocrystal lattice periodicity"

| | |
|---|---|
| Paper | arXiv:2611.22946v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures double-difference PDFs of PbS nanocrystals carrying thiostannate ligands, sees an oscillation of a few ångström, models it with ligands on the nanocrystal, and argues that the period comes from the Pb lattice. The oscillation is reproduced across two experiments, and the calculations show convincingly that a surface scatterer correlated with a periodic core gives lattice-periodic oscillations, so the caution to other ddPDF users is justified. The stronger statement that the measured period is confirmed to originate from the lattice is not established: the fitted period (about 2.75 Å, two cycles, no uncertainty) is too loosely defined to single out the Pb (111) spacing of 3.4 Å, and no measurement varies the lattice. The structural inference (radial, bidentate ligands) rests on agreement confined to the 3-8 Å window used to choose the model.

**In plain language.** X-rays show a faint ripple in how atoms are spaced around these tiny crystals. The authors show by calculation that the crystal's own regular spacing can produce such ripples, which is a useful warning. They have not shown that this is what sets the ripple they measured, or pinned down how the molecules sit on the surface.

## 2. What the paper establishes

- A-01, A-03, B-01, B-03: ddPDFs with an oscillation near 3 Å are obtained at two beamlines with two batches, and do not change with added salt. Matched blanks and tabulated subtraction parameters are good practice.
- C-05, C-06, C-08, C-11: within the model, Pb-Sn pairs dominate, one layer is enough at 3-8 Å, and K+ or some (100) occupancy matter little.
- D-01, D-05, E-02, E-03, E-06: a single external atom gives lattice-set periods; the CdSe trace is much weaker; the recommendation to consider lattice periodicity stands.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured period is not shown to come from the lattice (D-02)

The abstract says a Pt-atom calculation "confirms" the origin of the measured period; a calculation shows a mechanism, not which mechanism operates. The fit in Fig. 1c has a period of 2.75 ± 0.1 Å (read from the plotted curve), below the Pb (111) spacing of 3.43 Å. That gap is not evidence against the lattice: the digitized ligand models, fitted the same way over the same window, give 2.6-3.0 Å. It does show that two cycles do not fix the period (refits give 2.5-3.2 Å), so the data cannot yet tell the lattice from a molecular length near 3 Å. Would resolve it: same ligand on heavy cores of different lattice constant, with fitted periods and uncertainties.

#### I-2: Subtraction residuals are not bounded (A-02)

The ddPDF is about 10% of the size of the core PDF peaks, and no powder, light-ligand or ligand-free reference shows what the pipeline leaves behind. The fitted core envelope radius (15-18 Å) is about half the SAXS radius, unexplained. A reviewer test indicates a plain size-envelope error does not reproduce the ddPDF, so this is an open uncertainty, not a demonstrated artefact. Would resolve it: a measured core reference and a sweep of Qmax and morph parameters.

#### I-3: Model agreement is limited to the window that selected it (C-01, C-07)

From digitized Fig. 2 curves, the one-layer model correlates with the data at 0.64 over 3-8 Å, 0.12 over 8-15 Å and -0.02 over 10-30 Å; the Pb-Sn partial behaves similarly. The calculated curve is also stretched below 4.5 Å (SI p. 6), which moves the Sn-S bond peak from about 2.35 to about 2.0 Å. Would resolve it: full-range scoring without the stretch.

#### I-4: Binding geometry is under-constrained (C-02, C-03)

Low tilt is preferred in the single-ion screen, but placement over a Pb pair is built in and no alternative binding mode is compared. The preferred distance region runs into the 6.5 Å search limit, so the 3.5 Å upper bound is not a measurement. Ref. 3 makes multidentate binding plausible (DFT on CdSe) but does not test it on PbS. Would resolve it: an extended search, competing models, or Sn K-edge EXAFS on PbS.

#### I-5: Supporting comparisons do not isolate the lattice (D-04, D-06)

The model shows that lattice positions matter beyond the intramolecular range, but "at least as significant" as ligand structure is not measured by any quantity. The CdSe control changes scattering power, crystal structure, size, concentration and beamline, and its signal is weaker than scattering power and concentration alone would suggest (rough estimate). Would resolve it: a matched control, and separate variation of lattice and ligand geometry in the model.

## 4. Minor and cosmetic points

- B-02: the features beyond 10 Å are called artefacts without a test, although the paper's own models predict signal there. No conclusion uses them.
- D-03: "similar to" 3.4 Å holds only loosely; give the period with an uncertainty and fit window.
- E-05: ref. 3 (CdSe) supports rigidity and multidentate binding, not the narrowed distributions of distance and orientation.
- C-04: "tilt ≲25°" fits the 95th percentile region; the adopted 90th percentile region reaches about 40°.
- C-09, C-10: salt independence does not test for further bound layers; since even an oriented second layer is barely visible, insensitivity does not indicate disorder.
- D-07: earlier elemental analysis gives CdSe a higher, not lower, ligand coverage at matching sizes (0.86 against 0.75 per nm²).
- D-08: Fig. S8 shows oscillations but not that their period is the grid spacing.
- E-01: narrow "not previously measured" to this system and quantity.
- E-04: ref. 9 supports the dielectric-ratio statement better than refs. 11 and 12.
- Mark ref. 14 as retracted. The SI mentions an 80th percentile model not shown in Fig. S6, and one lattice constant value is missing on SI p. 6.
- The 80-ligand count uses 0.75 per nm²; earlier work finds about 0.55 per nm² strongly bound.

## 6. References

Refs. 9, 14, 15, 16, 17 and 18 support their use. Ref. 3 supports the E-05 premise in part. Ref. 11 supports E-04 in part; ref. 12 was read only as an abstract. The grafting-density source (ref. 21, a thesis) was not opened.

## 7. Methods

Measurement and replication are sound, apart from unreported Q limits. The double difference lacks a residual control. The model search is systematic but scored in one window with no competing binding modes. The Pt calculation isolates the mechanism well. No uncertainties on derived values and no data or code statement.

## 8. What would settle the open questions

Smallest set for the main findings: items 1 and 2.

1. Same ligand on heavy NC cores of two lattice constants, periods fitted with uncertainties.
2. A measured powder or light-ligand reference through the same pipeline, with Qmax and morph sweeps.
3. Full-range model fits comparing binding modes and an extended distance range.
4. Sn K-edge EXAFS on the PbS samples.
5. Release of I(Q), G(r), structures and scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ~3 Å oscillation to ~10 Å | established |
| C-02: radial alignment, bidentate | established in part |
| C-06: Pb-Sn dominates the calculated signal | established |
| D-02: period originates from lattice constant | established in part |
| E-06: lattice periodicity merits consideration | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | total-scattering PDFs at high energy | 1 | Supported | none | High |
| A-02 | what the double difference leaves | 2 | Partially Supported | Major | Medium |
| A-03 | reproduction in a second experiment | 1 | Supported | none | Medium |
| B-01 | ~3 Å oscillation to ~10 Å | 2 | Supported | none | Medium |
| B-02 | features beyond 10 Å are artefacts | 2 | Unsupported | Minor | Medium |
| B-03 | no change with added salt | 1 | Supported | none | High |
| C-01 | model matches the ddPDF | 2 | Partially Supported | Major | High |
| C-02 | radial alignment and bidentate binding | 2 | Partially Supported | Major | Medium |
| C-03 | Pb(111) to terminal S distance of 3-3.5 Å | 2 | Partially Supported | Major | High |
| C-04 | tilt ≲25° | 2 | Partially Supported | Minor | High |
| C-05 | 90th percentile model scores best | 1 | Supported | none | Medium |
| C-06 | Pb-Sn pairs dominate | 2 | Supported | none | High |
| C-07 | the measurement reports Sn positions | 2 | Partially Supported | Major | Medium |
| C-08 | one layer suffices | 1 | Supported | none | Medium |
| C-09 | insensitivity to further ions | 2 | Partially Supported | Minor | Medium |
| C-10 | further layers already disordered | 2 | Unsupported | Minor | High |
| C-11 | K+ and (100) facets matter little | 1 | Supported | none | High |
| D-01 | period set by lattice constant in the Pt model | 1 | Supported | none | High |
| D-02 | the measured period originates from the lattice constant | 2 | Partially Supported | Major | Medium |
| D-03 | 3.4 Å similar to ~3 Å | 2 | Partially Supported | Minor | Medium |
| D-04 | lattice at least as important as ligand structure | 2 | Partially Supported | Major | Medium |
| D-05 | CdSe shows no comparable oscillation | 1 | Supported | none | Medium |
| D-06 | CdSe supports Pb as the cause | 2 | Unsupported | Major | Medium |
| D-07 | lower grafting density on CdSe | 2 | Contradicted | Minor | Medium |
| D-08 | toy model shows the generality | 1 | Partially Supported | Minor | Medium |
| E-01 | not previously measured | 2 | Partially Supported | Minor | Medium |
| E-02 | lattice contribution not yet considered | 2 | Supported | none | Low |
| E-03 | earlier ddPDF results re-evaluated | 1 | Supported | none | High |
| E-04 | simulations show dielectric-ratio layering | 1 | Partially Supported | Minor | Medium |
| E-05 | Sn2S6 rigidity and bidentate binding narrow distributions | 2 | Partially Supported | Minor | Medium |
| E-06 | lattice periodicity merits consideration | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 3, Protesescu 2015 | full_text | corrected |
| C-002 | Ref. 8, Jeong 2024 (arXiv) | full_text | confirmed |
| C-003 | Ref. 9, Coropceanu 2022 (OSTI) | full_text | confirmed |
| C-004 | Ref. 11, Jeong 2026 (arXiv) | full_text | confirmed |
| C-005 | Ref. 12, Guerrero Garcia 2014 | abstract | confirmed |
| C-006 | Retraction note for ref. 14 | full_text | confirmed |
| C-007 | Ref. 15, Thoma 2023 | abstract | confirmed |
| C-008 | Ref. 16, Zobel 2015 (arXiv) | full_text | confirmed |
| C-009 | Ref. 17, Kamysbayev 2019 (OSTI) | full_text | confirmed |
| C-010 | Ref. 18, Yang 2026 (arXiv) | full_text | confirmed |
| C-011 | diffpy.morph 0.4.0 source code | full_text | confirmed |
| C-012 | Ref. 21, Portner 2023 (thesis) | none | unverified |

## Appendix C: Limits of this review

- Numbers marked as digitized come from the paper's raster figures, not from data; overlapping curves were interpolated.
- The diffpy.morph version used by the authors is not stated; 0.4.0 was read.
- Ref. 21 (thesis) was not opened; refs. 8, 11, 16 and 18 were read as arXiv versions, refs. 9 and 17 as repository manuscripts.
- Periods of the data and the digitized model curves depend on the fit window; the values quoted are reviewer fits, not the authors'.
- The period estimate, the CdSe amplitude expectation and the Fig. S8 re-calculation are reviewer calculations with the stated simplifications.
- Core-card benchmark sources were not opened in this run.
