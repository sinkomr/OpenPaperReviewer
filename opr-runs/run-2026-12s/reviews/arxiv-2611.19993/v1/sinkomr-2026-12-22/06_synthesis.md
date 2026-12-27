# Review of "Angular dependence of the low-temperature skyrmion state in Cu2OSeO3"

| | |
|---|---|
| Paper | arXiv:2611.19993v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial (ref. [26] is named but was not opened; no finding rests on it) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps how the tilted conical state and the low-temperature skyrmion state of Cu2OSeO3 at 5 K change as the field is rotated from ⟨100⟩ to ⟨110⟩, using susceptibility and microwave spectroscopy on one crystal. The headline claims hold as written: skyrmion signatures weaken and are not seen beyond about 20°, tilted conical signatures reach about 40°, and the low-field unwinding field stays at 14 mT. No Critical or Major problem was found. The findings are Minor; the most useful to fix is that the microwave cycling field sits at a different distance from the tilted-conical boundary at different angles, so the microwave weakening with angle is not cleanly an effect of angle alone.

**In plain language.** A magnetic crystal can host tiny whirls called skyrmions at very low temperature. The authors tilted the magnetic field relative to the crystal and found the whirls disappear from their measurements after about 20 degrees, while a related magnetic pattern survives to about 40 degrees. The measurements support this. A few side statements need correction or more data.

## 2. What the paper establishes

- One crystal was measured both ways with a stated, sensible geometry (A-01, A-02), and the angle scale is known to a few degrees (A-03).
- The Hs1 maximum stays at 14 mT, weakens steadily and is last seen at 20° (−25°) (C-05, C-06, C-08).
- Tilted conical boundaries move to higher field and are followed to 40°; above 45° only the standard transitions remain (C-01, C-02, C-09). Hc1 and Hc2 values agree with the figures (C-03, C-04).
- Cycling produces a low-frequency mode at 0–20° and none at 30°; without cycling none is resolved. Its assignment to skyrmion gyration agrees with earlier work (D-02 to D-05, D-10).
- Under the protocols used, the tilted conical state appears without a detectable skyrmion state, and skyrmion nucleation by field sweeps is seen only where the tilted state exists (E-02, E-03, E-04).
- Other checked statements stand: B-01, B-02, D-01, D-07, D-09, E-07, E-09, E-10.

Methods done well: the with- and without-cycling comparison, data at both signs of angle used to estimate the alignment offset, and an explicit statement that thermodynamic and kinetic explanations cannot be separated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- D-06: Hcyc lies about 1, 3, 7 and 7 mT below |Ht2d| at 0, 10, 20, 30° (read from Fig. 4, ±1 mT). The "less LTS is nucleated" inference across angles needs a window fixed relative to the boundaries, or a scan of it. The magnetometry trend supports the direction.
- E-05: no 25° microwave data are shown, although cycled sweeps in 5° steps to 30° are described; the microwave limit is only bracketed between 20° and 30°.
- C-07: the Hs2 shoulder is faint; no criterion fixes its field or its limit of 15°.
- C-10: the helical field range is not "essentially independent" of direction; Hc1 changes from 44 to 36 mT between 0° and 35°.
- D-08: remanence as the cause of the 15 mT high-angle shift is not tested.
- E-06: AC excitation as hidden field cycling is a conjecture; a sweep with the drive off would test it.
- E-01: the statement that the state "has not been studied for oblique fields" conflicts with the rotation study the paper itself cites [14]. What is new is the mapping of its formation range.
- E-08: the cited neutron study covers three high-symmetry directions, not all directions.
- B-03: the zero-field-cooled data are not shown.
- E-11: robustness to sample shape is an expectation from one shape.
- No data or code availability statement.

## 6. References

Six references were opened in full text (arXiv versions for five, publisher version for one) and the relevant passages read. [14], [16], [24], [27], [29] support their use; [17] supports a slightly narrower statement than the one made. Other references were checked for their records only, or not at all (refs 13, 19, 20, 34).

## 7. Methods

Magnetometry protocol is sound; feature criteria and uncertainties are missing. The microwave protocol has a good null comparison but an uneven cycling window and one cycle number. Field calibration of the vector magnet is not shown. A cuboid makes the internal field non-uniform at oblique angles, which the paper acknowledges. No data statement.

## 8. What would settle the open questions

1. Cycled microwave spectra with the window at the same fraction of Ht1–Ht2 at 0–30°, including 25°, with fitted line areas (D-06, E-05). This is the most decisive single step.
2. A cycle-number series at 25° and 30° (bears on E-04).
3. A magnetization sweep at 0° with the AC drive off (E-06).
4. A field standard at several angles in the vector magnet (D-08).
5. dM/dH − Re χ plots and stated criteria for Hs2 (C-07).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: tilted conical signatures persist to about 40° | established |
| C-05: unwinding fields unchanged | established |
| C-06: Hs1 maximum weakens, resolved to 20° | established |
| C-09: standard sequence above 45° | established |
| D-10: gyration mode as indicator and qualitative volume measure | established |
| E-02: skyrmion signatures weaken and end within about 20° | established |
| E-03: tilted conical state a prerequisite under field sweeps | established |
| E-04: tilted conical state not sufficient | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same sample for all techniques | 1 | Supported | none | High |
| A-02 | Excitation geometry | 1 | Supported | none | High |
| A-03 | Angular uncertainty | 1 | Supported | none | Medium |
| B-01 | Hs1 peak without AC response | 1 | Supported | none | High |
| B-02 | Hc1d not seen in the earlier sample | 1 | Supported | none | High |
| B-03 | ZFC sweep reproduces the signatures | 1 | Cannot Evaluate | Minor | High |
| C-01 | Shift of the tilted-cone boundaries | 2 | Supported | none | High |
| C-02 | Tilted-cone signatures to about 40° | 2 | Supported | none | Medium |
| C-03 | Shift of Hc1 | 2 | Supported | none | High |
| C-04 | Anisotropy of Hc2 | 1 | Supported | none | High |
| C-05 | Unwinding fields unchanged | 2 | Supported | none | High |
| C-06 | Hs1 maximum weakens and ends at 20° | 2 | Supported | none | High |
| C-07 | Hs2 shoulder to 15° | 2 | Partially Supported | Minor | Medium |
| C-08 | No skyrmion signature at 25° and above | 2 | Supported | none | Medium |
| C-09 | Conventional sequence above 45° | 1 | Supported | none | High |
| C-10 | Helical field range independent of angle | 1 | Contradicted | Minor | Medium |
| D-01 | Kittel kink marks the tilted cone | 1 | Supported | none | High |
| D-02 | No skyrmion modes without cycling | 1 | Supported | none | High |
| D-03 | Assignment of the low mode | 2 | Supported | none | High |
| D-04 | Mode resolved at 20° | 2 | Supported | none | Medium |
| D-05 | No skyrmion modes at 30° | 2 | Supported | none | Medium |
| D-06 | Gyration weight and nucleated volume | 2 | Partially Supported | Minor | Medium |
| D-07 | Agreement of transition fields | 2 | Supported | none | Medium |
| D-08 | Cause of the high-angle field shift | 1 | Unsupported | Minor | Medium |
| D-09 | Mode splitting at oblique angles | 1 | Supported | none | Low |
| D-10 | Gyration mode as indicator | 2 | Supported | none | Medium |
| E-01 | Novelty: oblique fields unstudied | 2 | Contradicted | Minor | Medium |
| E-02 | Angular range of skyrmion signatures | 2 | Supported | none | Medium |
| E-03 | Tilted cone as prerequisite | 2 | Supported | none | Medium |
| E-04 | Tilted cone not sufficient | 2 | Supported | none | Medium |
| E-05 | Same range from both techniques | 2 | Partially Supported | Minor | High |
| E-06 | AC excitation as field cycling | 2 | Unsupported | Minor | Medium |
| E-07 | Persistence on rotation to 40° | 1 | Supported | none | High |
| E-08 | All field directions after rapid cooling | 1 | Partially Supported | Minor | Medium |
| E-09 | Comparison with Zn-substituted neutron data | 1 | Supported | none | Medium |
| E-10 | 1/cos α scaling test | 2 | Supported | none | High |
| E-11 | Robustness across sample shapes | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chacon et al. 2018 | full_text | confirmed |
| C-002 | Halder et al. 2018 | full_text | corrected |
| C-003 | Aqeel et al. 2021 | full_text | corrected |
| C-004 | Lee et al. 2022 | full_text | corrected |
| C-005 | Moody et al. 2021 | full_text | confirmed |
| C-006 | Bannenberg et al. 2019 | full_text | corrected |
| C-007 | Leonov and Pappas 2023 (ref. [26]) | metadata | unverified |

## Appendix C: Limits of this review

- Field values from figures were read from rendered images; no numerical data were available.
- Five sources were read as arXiv versions, which may differ from the published ones. In all six, the full text was opened and the passages bearing on the claims were located by search and read, not every page.
- A registry search found no correction or retraction notice for the sources in Appendix B; notices were not checked for the paper's other references.
- A theory paper on reorientation (ref. [26]; C-007, unverified) could not be opened, so the statement that no calculations exist for arbitrary directions was not judged.
- No supplementary material exists for the paper.
