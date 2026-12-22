# Review of "Anisotropic mesoscale magnetic scattering across the spin-reorientation transition in TbMn6Sn6"

| | |
|---|---|
| Paper | arXiv:2610.04903v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports small-angle neutron scattering on one TbMn6Sn6 crystal. The maps do show anisotropic low-Q magnetic scattering that appears above the spin reorientation, weakens toward the ordering temperature and depends on applied field. The most important problems are that the plotted integrated intensities are not the signed sums the methods describe, and that the geometry (beam in the kagome plane) cannot test for a sixfold skyrmion lattice with tubes along c. The quoted comparison of length scales with imaging, and the description of the 400 K signal as weaker do not hold. The 400 K data are only a partial control of the line shape.

**In plain language.** The experiment sees magnetic structure inside the crystal that changes with temperature and magnetic field. It cannot resolve how large or what shape that structure is, because much of the signal is hidden behind the beam blocker. It also was set up in a direction from which the most talked-about pattern, a lattice of magnetic whirls, could not be recognised. Some numbers in the graphs include noise as if it were signal.

## 2. What the paper establishes

- A twofold, horizontal low-Q signal in zero field above the reorientation, fading by about 410 K (B-01).
- At 345 K with H ∥ b, steep suppression up to about 700 Oe (C-01, C-03, C-04), robust to sector choice (C-05) and confirmed with a same-temperature reference (C-06).
- At 310 K with H ∥ c, a field-dependent signal along the other detector axis that persists to higher applied field (D-02, D-07).
- At 400 K, a horizontal signal (D-04) whose field-difference maps are featureless (D-06).
- A bulk (transmission) anisotropic magnetic response across this range (E-03), with the orientation selection rule correctly noted (E-02).
- No sixfold pattern in the maps shown (F-01).
- Sound characterization: Laue, XRD, M(T), M(H) (A-01 to A-03); tabulated ROIs; high-field-reference checks.

## 3. Main problems

### 3.1 Critical

None. The headline observations stand, some in narrower form.

### 3.2 Major

#### I-1: Plotted intensities are not signed sums (A-04)

The supplement's integrals should equal differences of the main-figure integrals and do not (345 K, 900 Oe: 6.0×10^3 plotted, about 0.1×10^3 expected). From the embedded maps, keeping only positive pixels reproduces Figs. 2b, 3b 4b, SM2b and SM3b (not the 400 K panels, where only the linearity test applies: SM4b plots 4.2×10^3 at 0 Oe against about -1.4×10^3 expected); a signed sum gives about zero at 430 K, not 5×10^3. The large trends survive (and the 345 K suppression is stronger than plotted), but levels, ratios, and d where the signal is weak are biased. Replot with signed sums and errors.

#### I-2: The geometry does not test for the skyrmion lattice (F-02)

With beam ∥ b, a hexagonal lattice with tubes along c has its wave vectors in a plane that contains the beam, so six spots cannot appear. The paper itself states the perpendicular-plane condition (p. 2). No rocking scan is reported. "No sixfold pattern seen" stands (F-01); "no evidence for a skyrmion lattice" carries no exclusion for c-axis textures. Measure with beam ∥ H ∥ c, with rocking and stated field history.

#### I-3: No resolved length scale, and the comparison with imaging fails (B-04, E-04)

d is 200-240 nm at 345 K and about 440 nm at 310 K (up to 900 Oe); the paper quotes about 100 nm from imaging, which would scatter at 0.0063 Å^-1, beyond the ROIs. The lobes sit on the beamstop edge. "Domain-related" scattering is compatible; agreement with imaged stripes is not shown. The imaging papers could not be read.

#### I-4: Line shape and the 400 K data (D-01, D-03, D-05)

The 310 K bars peak about one detector pixel outside the blank beamstop square, so shadowing of their shape is not excluded. The 400 K data show the vertical bars are not a fixed instrumental pattern, but they too are straight strips, against the mask, so they do not show that the line shape is intrinsic. The text calls the 400 K response weaker, but its intensity is 15-18×10^3 against at most 9.3×10^3 at 310 K, and still at least as large after scaling for sector area.

#### I-5: Sample shape left out of the field comparison (E-01)

If the 0.6 mm thickness is along c, demagnetization is about 2.1 kOe along c and 0.25 kOe in plane, enough by itself to stretch the field scale at 310 K. The paper attributes the contrast to anisotropy and field geometry only. Compare at equal temperatures against internal field.

## 4. Minor and cosmetic points

- B-02: I(T) levels outside the signal window come from the summing rule.
- C-02: the fall of d with field is confounded with a growing noise share.
- E-05, G-01: imaging temperatures and periods could not be checked.
- Error bars on d are undefined; errors on I are mostly not shown.
- Two background temperatures (440, 455 K) are used without explanation.
- The arXiv listing abstract omits two sentences present in the PDF.
- [1], in the preprint read, does not discuss the reorientation for which it is co-cited.

## 6. References

[24] supports TSR = 310 K and the easy-plane state [C-006]. [1] supports structure, TC and growth, not the reorientation temperature in the version read [C-007]. [38] reports an earlier SANS search at higher Q (0.005-0.25 Å^-1) with no incommensurate modulation [C-005]; the temperatures of that SANS measurement were not found in the text. [2], [3] and [4], which carry the real-space comparison, could not be opened [C-002 to C-004]. The SANS review [5] was not opened [C-001].

## 7. Methods

Sound: single-crystal characterization, paramagnetic-state backgrounds above TC, high-field-reference maps, tabulated sectors and sector-robustness tests. Gaps: summing rule (A-04); beamstop truncation and possible shadowing; detector axes, field history, rocking scans and transmission not stated; demagnetization ignored; one crystal and one pass; data on request only.

## 8. What would settle the open questions

The first two form the smallest set for I-1 and I-2.

1. Reprocess with signed sums and counting errors; release the reduced 2D data and script.
2. Field scans with beam ∥ H ∥ c across TSR, after stated field histories, with rocking scans.
3. Lower-Q measurements that resolve a maximum or show there is none.
4. H ∥ b and H ∥ c at the same temperatures, compared in internal field.
5. A field scan above TC and a crystal rotation, to test instrumental or surface origins of the straight-edged features.
6. State detector axes, plate orientation and transmission.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: zero-field horizontal signal above TSR | established |
| C-01: rapid suppression at 345 K | established |
| D-01: concentrated, line-shaped at 310 K | established in part |
| D-02: persists to higher fields | established |
| E-01: contrast from anisotropy and field geometry | established in part |
| E-03: bulk anisotropic mesoscale response | established |
| E-04: consistent with imaged textures | established in part |
| F-01: no sixfold pattern seen | established |
| F-02: no evidence for a skyrmion lattice | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal and orientation | 1 | Supported |  | High |
| A-02 | TSR from magnetization | 1 | Supported |  | High |
| A-03 | In-plane field scale | 1 | Supported |  | High |
| A-04 | How intensity was integrated | 2 | Contradicted | Major | High |
| B-01 | Zero-field signal versus temperature | 2 | Supported |  | High |
| B-02 | I(T) tracks the contrast | 1 | Partially Supported | Minor | High |
| B-03 | d varies little | 1 | Supported |  | Medium |
| B-04 | d compared with imaging | 2 | Contradicted | Major | Medium |
| C-01 | Suppression at 345 K | 2 | Supported |  | High |
| C-02 | Meaning of the fall in d | 2 | Unsupported | Minor | Medium |
| C-03 | In-plane alignment explains the loss | 1 | Supported |  | Medium |
| C-04 | Crossover field matches M(H) | 1 | Supported |  | Medium |
| C-05 | ROI robustness | 1 | Supported |  | High |
| C-06 | Independent of background choice | 1 | Supported |  | High |
| D-01 | Line-shaped response at 310 K | 2 | Partially Supported | Major | Medium |
| D-02 | Persists to higher fields | 2 | Supported |  | Medium |
| D-03 | 400 K weaker than 310 K | 2 | Contradicted | Major | High |
| D-04 | 400 K returns to horizontal | 1 | Supported |  | High |
| D-05 | 400 K as a geometry control | 2 | Partially Supported | Major | Medium |
| D-06 | 400 K difference data are featureless | 1 | Supported |  | High |
| D-07 | 310 K signal is field dependent | 1 | Supported |  | High |
| E-01 | Cause of the contrast | 2 | Partially Supported | Major | Medium |
| E-02 | Orientation factor | 1 | Supported |  | Medium |
| E-03 | Bulk anisotropic mesoscale response | 2 | Supported |  | Medium |
| E-04 | Consistency with imaging textures | 2 | Partially Supported | Major | Medium |
| E-05 | Same temperature window | 2 | Cannot Evaluate | Minor | Low |
| F-01 | No sixfold peaks seen | 2 | Supported |  | High |
| F-02 | No evidence for a skyrmion lattice | 2 | Partially Supported | Major | High |
| F-03 | DMI forbidden | 1 | Supported |  | Medium |
| G-01 | Helix period from imaging | 1 | Cannot Evaluate | Minor | Low |
| G-02 | Sixfold geometry condition | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mühlbauer et al., Rev. Mod. Phys. 91, 015004 (2019) | metadata | unverified |
| C-002 | Li et al., Adv. Mater. 35, 2211164 (2023) | metadata | unverified |
| C-003 | Li et al., Adv. Mater. 36, 2309538 (2024) | metadata | unverified |
| C-004 | Hu et al., Nano Lett. (2026) | metadata | unverified |
| C-005 | Mielke et al., Commun. Phys. 5, 107 (2022), preprint read | full_text | confirmed |
| C-006 | Riberolles et al., Nat. Commun. 14, 2658 (2023) | full_text | confirmed |
| C-007 | Yin et al., Nature 583, 533 (2020), preprint read | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [2]-[5] were not read; other background references were not checked.
- Raw data were not available. The reconstruction of intensities uses the raster maps in the PDF, their colour bars and an assumed detector pixel of 2.38e-4 Å^-1; maps are shown only for some fields.
- The pixel reconstruction does not reproduce the 400 K intensities of Figs. 5b and SM4b.
- Beamstop extents are estimated from image colours and are upper bounds.
- Demagnetizing factors assume the plate normal is c and use a recalled prism formula.
- No person has checked this review.
