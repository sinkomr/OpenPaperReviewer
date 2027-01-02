# Review of "Influence of Femtosecond Laser Texturing on the Tribological Behavior of DLC Coatings"

| | |
|---|---|
| Paper | arXiv:2612.09647v1 |
| Notices on the paper | none found (arXiv abstract page, checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper textures a HiPIMS DLC film with a femtosecond laser and measures dry reciprocating friction against a steel ball. The central observation holds for the runs shown: the textured surfaces had higher friction than the untextured film (means over 15 min of about 0.19 and 0.18 against 0.13). The abstract's statement that friction in parallel sliding drops "after approximately 150 cycles" is contradicted by the paper's own Fig. 3 and test frequency: 150 cycles is 19 s, while the drop comes at about 900 to 1600 cycles. The attribution of the higher friction to local film disruption is plausible but not isolated from other causes, and the dependence on sliding orientation rests on one curve per direction, with no repeats reported.

**In plain language.** A laser was used to carve fine patterns into a hard carbon coating, and the patterned coating rubbed with more friction than the smooth one. The reason offered, that the laser damaged the coating, may be right but was not tested against other reasons. One timing figure in the summary is wrong by roughly a factor of ten.

## 2. What the paper establishes

- The laser setting used produced rough central bands, repeating at the 50 µm hatch spacing, flanked by ripples (A-01, A-02, A-04). The stated overlaps, sliding speed and contact pressure check out (A-06, B-01, B-02).
- In the runs shown, both textured surfaces had higher COF than the untextured film (C-05), the perpendicular run fell to about 0.16 and rose to about 0.22 (C-02), and the parallel run showed no early drop (C-03) and later fell to about 0.16 before rising slowly (C-04).
- Ripples and most central relief were erased at the scar centre after the full test (D-04).
- The fs-processing background statement is supported by the sources read, the contamination point only indirectly (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cause of the higher friction is not isolated (E-01)

Track floors lie at about the film thickness (Fig. 2), so damage is real and a fair candidate. The design has one laser setting and nothing that separates damage from: chemical change of the whole irradiated surface (not checked by Raman or EDS); roughness from ripples and ridges; exposed interlayer; or steel wear and transfer. On the last, a scar about 0.4 mm wide made by an unworn 5 mm radius ball would be about 4 µm deep, against 0.6-0.7 µm reported, which suggests a flattened ball (hypothesis; falsified by an unworn ball image). The supported statement is that this laser treatment raised dry friction and that local film removal may contribute.

#### I-2: Orientation dependence rests on one curve per direction (E-04)

The two curves differ by up to about 0.05, but no repeat is reported to show the run-to-run spread, and track depth varies strongly across the sample (A-05). The ripples also run normal to the tracks, so "perpendicular" sliding is along the ripples and "parallel" sliding is across them, which the discussion does not weigh.

## 4. Minor and cosmetic points

- C-07: the parallel-sliding drop is placed at "approximately 150 cycles" in the abstract, but at 8 Hz that is 18.75 s, when Fig. 3 reads 0.211, unchanged from the start. The fall begins near 110 s (about 880 cycles) and passes 0.16 near 205 s (about 1640 cycles). The paper's own data contradict the number; the delayed drop itself stands. Reading 150 s as 150 cycles would explain it (hypothesis).
- B-03: 8 Hz for 32 min gives 15 360 cycles, not 30 000 (30 000 would fit only if each stroke were counted).
- C-01: the untextured COF dips to 0.105 and reaches 0.13 only after about 450 s, not "after the initial few cycles".
- A-03: the Fig. 1b scale bar (5 µm) gives a central band of 2.3 µm against 12 µm in Fig. 1a; one bar is likely wrong.
- A-05: track depth varies from about 0.65 to 1.5 µm; no spread is given.
- A-07: Table 1 values are credited to an earlier study of a differently named deposition mode.
- C-06: the data after 900 s are not shown, although Sec. 4 discusses the end of the test.
- D-01, D-02: what is exposed in the scars is not identified; Fig. 4 does not show more exposure for perpendicular sliding.
- D-03: wear depths lack a reference level and uncertainty.
- D-05: inside the worn zone near the edges, dark pits remain, not raised asperities.
- D-06: end-of-test images cannot show that ripples wore away early.
- D-07: filling of the grooves is suggested by the smooth profiles, but the filler is not identified.
- E-02: the untextured film shows a larger early drop than the perpendicular run, so the drop may be ordinary running-in.
- E-03: no tribolayer is shown, and the cited paper (Niu et al.) reports none and compares no sliding directions.
- F-01, F-06: the general benefit of texturing and the need for optimization are not tested here.
- F-03, F-04, F-05: the cited sources could not be read.
- Text says Fig. 5 shows the scar of Fig. 4a (parallel); the caption says perpendicular (D-04).
- Reference list: [7] is dated 2003 but the record says 2020; [22] is given as Appl. Phys. A but is in Applied Surface Science; [26] has article number 415 for 4115.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Niu et al. (ref. 26, read in full) supports debris capture by textures but not the orientation or tribolayer mechanisms it is cited for. Bonse et al. (ref. 14, read in full) supports the femtosecond-processing statement. Etsion (ref. 11, abstract) does not mention DLC in its abstract; not settled. The abstract of ref. 15 supports precise femtosecond texturing of DLC films. Refs. 13, 20, 21, 24 and 25 could not be read.

## 7. Methods

The laser and tribometer settings are reported well enough to repeat, and the derived overlaps, speed and contact pressure are consistent. Gaps: no repeat tests; a conflict between duration and cycle count; no chemical analysis; no examination of the ball; no depth definition; data available only on request.

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Friction records against cycle number, with the true frequency and duration.
2. Three or more runs per orientation and for the untextured film.
3. A fluence series including a texture that leaves the film intact.
4. Images and analysis of the steel balls, and Raman or EDS of tracks and scars.

Then: corrected Fig. 1b scale bar, a track cross-section, interrupted tests for ripple wear.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: asperities at centres, LIPSS at periphery | established |
| C-02: perpendicular COF falls below 0.16, rises to about 0.20 | established |
| C-04: parallel COF drops below 0.16, then rises | established |
| C-05: textured COF higher than untextured | established |
| E-01: higher COF due to film disruption | established in part |
| E-04: friction evolution depends on orientation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Texture morphology | 1 | Supported | none | High |
| A-02 | LIPSS orientation | 1 | Supported | none | High |
| A-03 | Asperities in Fig. 1b | 1 | Partially Supported | Minor | High |
| A-04 | Track spacing | 1 | Supported | none | High |
| A-05 | Track depth and width | 1 | Partially Supported | Minor | Medium |
| A-06 | Laser overlap | 1 | Supported | none | High |
| A-07 | Film properties | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Contact stress | 1 | Supported | none | High |
| B-02 | Sliding speed | 1 | Supported | none | High |
| B-03 | Duration and cycle count | 1 | Contradicted | Minor | Medium |
| C-01 | Pristine friction | 1 | Partially Supported | Minor | High |
| C-02 | Perpendicular friction curve | 1 | Supported | none | High |
| C-03 | No early drop when parallel | 1 | Supported | none | Medium |
| C-04 | Parallel drop and recovery | 1 | Supported | none | Medium |
| C-05 | Textured friction is higher | 1 | Supported | none | High |
| C-06 | Nothing changes after 15 min | 1 | Cannot Evaluate | Minor | High |
| C-07 | Onset of the parallel drop | 1 | Contradicted | Minor | High |
| D-01 | Coating partly removed in scars | 1 | Partially Supported | Minor | Medium |
| D-02 | More exposure when perpendicular | 2 | Unsupported | Minor | Medium |
| D-03 | Wear depths | 1 | Partially Supported | Minor | Medium |
| D-04 | Features erased at scar centre | 1 | Supported | none | High |
| D-05 | Asperities survive at scar edges | 1 | Partially Supported | Minor | Medium |
| D-06 | Ripples wear early | 2 | Unsupported | Minor | High |
| D-07 | Debris fills the tracks | 2 | Partially Supported | Minor | Medium |
| E-01 | Cause of the higher friction | 2 | Partially Supported | Major | Medium |
| E-02 | Perpendicular mechanism | 2 | Unsupported | Minor | Medium |
| E-03 | Parallel mechanism | 2 | Unsupported | Minor | High |
| E-04 | Orientation dependence | 2 | Partially Supported | Major | Medium |
| F-01 | Texturing improves DLC | 1 | Partially Supported | Minor | Medium |
| F-02 | Femtosecond precision | 1 | Supported | none | Medium |
| F-03 | Longer pulses unsuitable | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Ripples reduce DLC friction | 1 | Cannot Evaluate | Minor | Low |
| F-05 | Ripples on ta-C coated steel | 1 | Cannot Evaluate | Minor | Low |
| F-06 | Optimization is essential | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bonse et al. 2018 | full_text | confirmed |
| C-002 | Niu et al. 2026 | full_text | confirmed |
| C-003 | Etsion 2005 | abstract | confirmed |
| C-004 | Pfeiffer et al. 2013 | metadata | unverified |
| C-005 | Kononenko et al. 2005 | metadata | unverified |
| C-006 | Mizuno et al. 2006 | metadata | unverified |
| C-007 | Li et al. 2024 | metadata | unverified |
| C-008 | Ferreira et al. 2018 | metadata | unverified |
| C-009 | Lu and Wood (paper's ref. 7), year check | metadata | unverified |
| C-010 | Rathmann et al. (ref. 22), venue check | metadata | unverified |
| C-011 | Rosenkranz et al. 2021 (ref. 23) | metadata | unverified |
| C-012 | Čermák et al. 2022 (ref. 15) | abstract | confirmed |
| C-013 | ASTM G133 | none | unverified |

## Appendix C: Limits of this review

- Several publisher and repository hosts were blocked or gave no text; five works on the reading list were not read, nor were most background references. No Major or Contradicted finding rests on them.
- Values from Fig. 3 were digitized from the embedded 640×480 image (about ± 0.003 in COF, ± 5 s).
- Exposed-area fractions (D-02) and Fig. 1 widths are estimates by eye from the images.
- The ball-wear inference assumes the Fig. 4 profile width is the worn width.
- Raw data were not available. ASTM G133 was not opened.
- Text extracted from the reference list broke some DOIs; they were repaired by hand before lookup.
