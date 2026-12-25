# Review of "Polarized neutron diffraction with ex-situ 3He neutron spin filter and two-dimensional detector for noncollinear incommensurate magnetic order"

| | |
|---|---|
| Paper | arXiv:2610.09345v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines a polarized monochromatic beam, an ex-situ 3He analyser and a 2D detector, gives a time-dependent polarization correction, and applies it to incommensurate satellites of Mn3WO6. The set-up, the correction algebra and the observation of opposite-sign spin-state contrast at two satellites hold. Two things are weaker than stated. The correction is checked on the same reflection that calibrated the polarizer, and the two raw nuclear datasets shown imply different efficiencies. The fitted moment direction is one of at least four that reproduce the two measured asymmetries, so a structure analysis, and noncollinearity, are not demonstrated.

**In plain language.** The authors built a way to measure which way neutrons' spins point after they scatter off a crystal, including slightly above or below the usual flat plane. The measurement works. The check on its accuracy is partly circular, and the data are too few to pin down how the atomic magnets are arranged.

## 2. What the paper establishes

- A working 3He-analyser and 2D-detector arrangement that records spin-resolved intensity at reflections slightly out of the horizontal plane (A-01, C-04, C-09).
- Analyser characterization that is adequate for asymmetries: cell densities, initial polarization and slow decay (A-04, A-05, A-07, B-01), with the cross section correct (A-06).
- Correct correction algebra for two channels under stated selection rules (B-05, B-06) and its mapping into reciprocal space (B-08).
- Three threefold-related satellite positions that cannot share a plane through the origin (C-01, C-03).
- Rejection of a purely c-axis collinear model (C-06). The review's recalculation reproduces Table 2 to within 0.02.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Validation of the polarization correction is not independent, and Pp is not shown to describe all data (B-03, B-07)

Pp = 0.86±0.06 comes from asymmetries of the 102 peak assuming no spin-flip signal (Eq. 10). The test in Fig. 6(b) is that same peak having no spin-flip signal after correction. Separately, the plotted points give PpPa of about 0.81 for Fig. 6(a) and about 0.98 for Fig. 4(c) (0.90 with no background subtraction); with Pa between 0.95 and 0.99 these do not come from one Pp. The text presents Fig. 4 as the t = 0 measurement, where Pa is highest. The individual Pp values are not listed, so the cause cannot be found from the paper. If Pp were near 0.98 for the magnetic data, the Table 2 magnitudes would fall by about 12% (0.30 to about 0.26, -0.49 to about -0.43); signs would not change. Resolve with a table of all Pp determinations and a correction test on an independent reflection with Pp fixed.

#### I-2: Structure analysis and noncollinear order are not demonstrated (C-10, D-01)

The abstract speaks of analysing complex magnetic structures and the title of noncollinear incommensurate order. The data are two asymmetries, which fix two angles with no redundancy; both models tested are collinear sinusoids and the fit is not unique (C-08). What is shown is measurement of polarization asymmetries at incommensurate satellites that can reject simple models. Either restate the scope or add data that decide between collinear and noncollinear structures.

## 4. Minor and cosmetic points

- A-02: ±4.0 deg, 76 mm radius and 915 mm do not agree (76 mm is 4.75 deg). The satellites sit at 2theta of about 27.2 and 26.2 deg, 4.8 and 5.8 deg from the stated 32 deg detector angle.
- A-08: one areal density is used for all pixels; fine for asymmetries, untested for absolute intensity near the cell edge.
- B-02: only two nuclear points test the NMR decay.
- B-04: background assumed independent of time and spin state.
- C-02: unequal satellite intensities attributed to orientation without excluding domain populations.
- C-05: Table 2 errors appear statistical only.
- C-07: the (H0L) plane contains a* and c, not the direct a axis (contradicted by the lattice geometry; the numbers are unaffected).
- C-08: the fitted moment direction is not unique. Two asymmetries fix two angles, and the review's recalculation with the paper's model gives exact solutions near (theta, phi) = (50, 109), (70, 181), (56, 318) and (40, 201) deg; theta from about 37 to 86 deg is compatible within errors. The paper reports only the first, with no uncertainty. No stated conclusion uses the angles, but they should not be read as a determination.
- D-03: the second magnetic phase could not be checked from the cited abstract.
- B-09 (cosmetic): the Ta curve in Fig. 5 matches Eq. 5 without Tcell = 0.91.
- Fig. 6 caption (cosmetic, no claim): the stated colours of ++ and +- are the reverse of the legend.
- No data or code availability statement.

## 6. References

Wildes (1999, 2006) and Takahashi et al. (2025) support their use, at abstract level. Maignan et al. support the space group; the two-phase statement could not be checked. Thoma et al. support 3He analysis on a diffractometer, not, from the abstract, a 2D detector. Passell and Schermer could not be judged for the number quoted, which agrees with the 1/v value from 5333 b [C-007].

## 7. Methods

Analyser characterization is sound, and Pa near saturation makes asymmetries insensitive to it. The processing algebra is correct and raw nuclear data are shown. The gaps are the calibration and validation loop, an untested background assumption, an underdetermined moment fit, and no statement on errors or data availability.

## 8. What would settle the open questions

1. Every Pp determination with time, cell and region, reconciling Figs. 4(c) and 6(a). (Smallest set for I-1: items 1 and 2. There are no Critical findings.)
2. The correction applied to an independent nuclear reflection with Pp fixed beforehand.
3. Asymmetries at more magnetic reflections, or other polarization directions, with all solutions and errors.
4. A pixel-resolved transmission map and the geometry of the analysing region.
5. Background maps in both spin states at two cell ages.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: set-up analyses out-of-plane scattering | established |
| B-07: correction established and validated | established in part |
| B-08: data reduction to reciprocal space | established |
| C-04: polarization-dependent out-of-plane satellite intensities | established |
| C-10: effective for analysing complex magnetic structures | established in part |
| D-01: method for noncollinear incommensurate order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Set-up analyses out-of-plane scattering | 1 | Supported | none | High |
| A-02 | Acceptance and analysing radius | 1 | Partially Supported | Minor | Medium |
| A-03 | Adiabatic spin transport | 1 | Supported | none | Medium |
| A-04 | Cell relaxation times | 1 | Supported | none | Medium |
| A-05 | Decay within one map is negligible | 1 | Supported | none | High |
| A-06 | 3He cross section at 14.7 meV | 1 | Supported | none | High |
| A-07 | Areal densities of the cells | 1 | Supported | none | Medium |
| A-08 | One areal density for all pixels | 1 | Partially Supported | Minor | Medium |
| B-01 | Initial 3He polarization | 1 | Supported | none | Medium |
| B-02 | Nuclear and NMR polarizations agree | 1 | Partially Supported | Minor | Medium |
| B-03 | Polarizer polarization Pp | 2 | Partially Supported | Major | Medium |
| B-04 | Background model | 1 | Partially Supported | Minor | Low |
| B-05 | Two channels suffice | 1 | Supported | none | High |
| B-06 | Correction equations | 1 | Supported | none | High |
| B-07 | Correction established and validated | 2 | Partially Supported | Major | Medium |
| B-08 | Reciprocal-space reduction | 1 | Supported | none | High |
| B-09 | Ta curve from Eq. 5 | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | Three incommensurate satellites | 2 | Supported | none | Medium |
| C-02 | Cause of unequal intensities | 2 | Unsupported | Minor | Medium |
| C-03 | Satellites not coplanar with the origin | 1 | Supported | none | High |
| C-04 | Polarization-dependent out-of-plane intensities | 2 | Supported | none | High |
| C-05 | Measured asymmetries | 2 | Partially Supported | Minor | Medium |
| C-06 | c-axis model rejected | 1 | Supported | none | High |
| C-07 | Axes in the scattering plane | 1 | Contradicted | Minor | High |
| C-08 | Fitted oblique moment direction | 2 | Partially Supported | Minor | High |
| C-09 | Polarization analysis in 3D demonstrated | 2 | Supported | none | Medium |
| C-10 | Effective for complex magnetic structures | 2 | Partially Supported | Major | Medium |
| D-01 | Method for noncollinear order | 2 | Partially Supported | Major | Medium |
| D-02 | Mn3WO6 space group and multiferroicity | 1 | Supported | none | Medium |
| D-03 | Two ordered phases | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | Demonstrations remain limited | 1 | Supported | none | Low |
| D-05 | In-situ upgrade expected to help | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maignan et al. 2020 | abstract | confirmed |
| C-002 | Thoma et al. 2018 | abstract | confirmed |
| C-003 | Takahashi et al. 2025 | abstract | confirmed |
| C-004 | Wildes 2006 | abstract | confirmed |
| C-005 | Wildes 1999 | abstract | confirmed |
| C-006 | Passell and Schermer 1966 | abstract | confirmed |
| C-007 | Rich et al. 1999 | full_text | confirmed |
| C-008 | Blume 1963 | abstract | confirmed |

## Appendix C: Limits of this review

- Only Rich et al. was opened beyond the abstract; most outside sources were read as abstracts.
- References not on the reading list were not checked.
- Values read from plots (Figs. 4-7) carry reading errors; I-1 rests on such readings.
- No raw data or code were available. The moment-fit recalculation is the review's own and assumes the domain relation stated in the methods file.
- The magnetic structure analysis the paper defers to unpublished work was not available.
