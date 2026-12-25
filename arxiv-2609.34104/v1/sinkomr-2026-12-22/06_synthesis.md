# Review of "(Sub)nanoscale Visualization of Reconstruction-Driven Moiré Exciton Localization and Delocalization"

| | |
|---|---|
| Paper | arXiv:2609.34104v1 |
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

The paper combines atomic-resolution imaging, low-loss electron energy-loss spectroscopy (EELS), optical reflectance and GW-BSE calculations on WSe2/WS2 bilayers, and argues that lattice reconstruction and external strain control where moiré excitons sit, and that extra optical peaks alone do not show localization. The images, the higher peak ratio at 0° than at 2.3°, and the calculated loss of localization with less reconstruction are reasonably supported. The stronger statements are not: site contrast is not separated from EELS delocalization and broadband intensity differences, the effect of external strain is not isolated (its direct comparison is in a supplement that was not supplied), and the phase plot rests on few points, with peak ratios half those of the paper's own Fig. 3e. No finding is rated Critical, because each headline claim survives in a narrower form.

**In plain language.** The authors look at where light-excited electron–hole pairs sit in a two-layer crystal with a slight mismatch. The pictures show the layers relax differently at two twist angles, and the calculations say this changes how tightly the pairs are pinned. The measurements of where the pairs are, and the role of stretching the sheet, are less firm than the text says. The ratios in the summary plot are half those in an earlier figure.

## 2. What the paper establishes

- Stacking contrast is visible and the moiré cell at 0° is enlarged to about 10 nm, well beyond the 8 nm of an unstrained lattice (A-01, B-02); unequal tensile strain accounts for this (B-05), and tilt cannot (B-08).
- The A excitons are redshifted in the heterobilayer (C-03).
- The (II+III)/I ratio is higher at 0° than at 2.3° in reflectance, EELS and GW-BSE (C-05). Three independent lines agreeing on this ordering is a strength.
- GW-BSE puts the WS2 exciton on Bernal sites at 0° (D-06), and peak I on AA.
- Ref. 22 had imaged confinement without varying reconstruction (F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Site contrast is not separated from instrumental effects (D-02, D-03, F-01)

The stated 1 Å resolution (C-01, Minor) is not what a 1.7 eV loss signal allows: the paper's own ref. 22 gives about 1 nm [C-001], and a worst-case dipole estimate is about 10 nm (formula from [C-003]; voltage and angles are not stated). The AA excess in Fig. 4c extends over most of 1.6–2.4 eV, so it is not specific to the excitons, and the Bernal intensity cannot be read as exciton delocalization. Resolve with the geometry, a measured point-spread, normalized site spectra with errors, and a forward simulation.

#### I-2: The 2.3° case is not shown to be delocalized (D-01, F-02)

The paper's theory metric at this angle is about 0.55 (Fig. 4e), not zero, and the calculated peak I density (Fig. 4b) is still largest at AA. Related points are minor: the period, 6.4 ± 0.05 nm, is above the calculated 6.0 nm (B-01), and GW-BSE shows two peaks, not three, at this angle (C-04). What holds: extra peaks are weak and localization is reduced.

#### I-3: The effect of external strain is not isolated (B-07, D-04, D-07, F-03, F-04)

The 19 % reduction in reconstruction compares 2.5 ± 0.4 with about 2.2 ± 0.5, which is not resolved. The experimental comparison of site contrast with and without strain is in Fig. S20, not supplied. The displaced WS2 maximum compares a strained experiment with an unstrained calculation, and theory and experiment also disagree on WS2 at 2.3°. What holds: a strained region shows WS2-energy intensity largest at AA.

#### I-4: The phase plot and metrics (E-01, E-03, E-04, E-05)

Fig. 4e has four experimental and two theory points, with overlapping area-ratio errors and no drawn boundary. Its experimental peak ratios (0.13–0.22) are half those of Fig. 3e (0.25, 0.44), and the 2.3° theory point follows neither scale (E-02, Minor). Two points with the same ratio differ in localization, and no test under strain is shown. What holds: localization rises with area ratio across the six points, and the peak ratio rises with it in experiment. Resolve with a table of all points and a test on new samples.

## 4. Minor and cosmetic points

- A-02 (Minor): The direction is supported; 'roughly the same' is not what Fig. 2d shows.
- A-03 (Minor): The calculation is only in the unavailable supplement.
- A-04 (Minor): The shapes are drawn overlays; no segmentation shows them.
- A-05 (Minor): The difference, 0.7 ± 0.7 on the quoted errors, is weakly resolved and the errors are undefined.
- A-06 (Minor): Offered as a possibility; evidence is in the unavailable supplement.
- B-01 (Minor): 6.4 nm is close to, but significantly above, the calculated 6.0 nm.
- B-03 (Minor): The image is in the unavailable supplement.
- B-04 (Minor): The difference of about 1 % is consistent with the period; absolute values lack a stated calibration.
- B-06 (Minor): Unequal sides are visible; the 5–7 % angle figure is only in the supplement.
- C-01 (Minor): 1 Å may be the probe size; loss-signal resolution is about 1 nm or worse [C-001].
- C-02 (Cosmetic): Fig. 3a puts the WS2 A peak near 2.05 eV, not 2.1 eV.
- C-04 (Minor): The 2.3° calculation shows two peaks, not three.
- C-06 (Minor): Peak III differs by about 40 meV, and a ratio difference cannot be in eV.
- C-07 (Minor): Fig. 3e shows 14–18 meV differences and a 0° ratio of 0.72 against 0.44.
- C-08 (Minor): Damage and heterogeneity tests are in the unavailable supplement.
- C-09 (Minor): A redshift is seen; its size depends on which feature is read, and strain is not isolated.
- C-10 (Minor): Fig. 4a shows peaks II and III only together. Ref. 13 (preprint read) reports peak III as charge-transfer like, with negligible electron density at AA when the hole is at AA [C-002], against the paper's next sentence. Show them separately.
- D-05 (Minor): Fig. 2d's 0° calculated ratio is about 3.65; 2.8 is its 2.3° value.
- D-08 (Minor): A broad hump near 2.35 eV appears in Bernal spectra; distinctness is weak.
- D-09 (Minor): The spectra show this, but the paper does not say its theory gives the opposite ordering.
- E-02 (Minor): Fig. 4e's experimental ratios are half those of Fig. 3e; the 2.3° theory point fits neither scale.
- E-06 (Minor): Asserted without argument or test.
- F-05 (Minor): Calculations and data differ between conditions; the calculations shown do not include strain.
- F-07 (Minor): Untested, and worded as a possibility.
- Refs. 28 and 42 appear to duplicate one work; ref. 28 is garbled.

## 6. References

Refs. 12, 13, 22, 29 and 45 were read as preprints. Ref. 22 supports AA localization of peak I, and states a ~1 nm resolution limit [C-001]. Ref. 13 supports peak I, and AA electron density for peak III, but not a peak III maximum with the hole at AA [C-002]. Ref. 29 concerns homobilayers, so the contrast drawn with it is weaker than worded [C-006]. Ref. 12 ties prominent multiplets to small twist [C-005]. Ref. 45 supports the sign of the strain shift, not the size [C-004]. Refs. 44 and 46 were not read.

## 7. Methods

- **Resolution:** not demonstrated; geometry unstated (I-1).
- **Site spectra:** same-data comparison of three sites is sound, and the flat 2.3° spectra argue against a large fixed mask artefact; normalization and errors are missing.
- **ADF structure:** atomic-resolution data are a strength; calibration and segmentation are unstated.
- **Fits and phase plot:** ranges in Fig. 3e are useful; the plotted points in Fig. 4e cannot be traced.
- **GW-BSE:** peak I agrees with earlier work; parameters are not available.
- **Controls and availability:** twist, period and strain vary together; sample numbers, data and code are not given.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A point-by-point table for Fig. 4e reconciled with Fig. 3e.
2. The collection geometry and a forward simulation of site EELS from the calculated excitons.
3. Strained and unstrained 0° site spectra, zero-loss normalized, with errors (main text).
4. Peaks II and III shown separately against ref. 13.
5. Calibrated period and twist angle of the 2.3° region.
6. The supplement, data and fit models made public.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: No significant localization at 2.3° | established in part |
| D-02: Strained 0°: WSe2 peaks localized at AA | established in part |
| D-04: Unstrained region: 15% less Bernal intensity | not established |
| D-07: Strained WS2 localized at AA | established in part |
| E-01: Peak intensities track reconstruction | established in part |
| E-04: Phase-space window and design principles | established in part |
| E-05: Framework distinguishes true localization | established in part |
| F-01: Directly visualized localization and delocalization | established in part |
| F-02: Multiple resonances are insufficient | established in part |
| F-03: Reconstruction and strain drive localization | established in part |
| F-04: Strain moves localization sites | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ADF can estimate reconstruction qualitatively | 1 | Supported | none | Medium |
| A-02 | Reconstruction weakens with twist angle | 2 | Partially Supported | Minor | Medium |
| A-03 | Intralayer strain 1% to 0.7% | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Bernal domain shape | 1 | Partially Supported | Minor | Medium |
| A-05 | Area ratio 2.2 to 1.5 | 2 | Partially Supported | Minor | Medium |
| A-06 | hBN thickness explains simulation gap | 1 | Cannot Evaluate | Minor | Low |
| B-01 | 2.3° period matches theory | 2 | Partially Supported | Minor | Medium |
| B-02 | 0° period enlarged to 10 nm | 2 | Supported | none | Medium |
| B-03 | Nanobubbles corroborate strain | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Layer strains 1% and 2% | 2 | Partially Supported | Minor | Medium |
| B-05 | Unequal strain lengthens the period | 1 | Supported | none | High |
| B-06 | Angular distortion | 1 | Partially Supported | Minor | Medium |
| B-07 | Strain reduces reconstruction by 19% | 2 | Unsupported | Major | High |
| B-08 | Tilt pseudo-strain has the other sign | 1 | Supported | none | High |
| C-01 | ~1 Å spatial resolution of EELS | 2 | Contradicted | Minor | Medium |
| C-02 | Monolayer exciton energies | 1 | Partially Supported | Cosmetic | High |
| C-03 | Heterostructure A exciton redshift | 1 | Supported | none | High |
| C-04 | Three peaks in all three methods | 2 | Partially Supported | Minor | Medium |
| C-05 | Peak ratio larger at 0° | 2 | Supported | none | High |
| C-06 | GW-BSE and reflectance differ by ~0.02 eV | 2 | Partially Supported | Minor | Medium |
| C-07 | EELS and reflectance differ by ~5 meV | 2 | Contradicted | Minor | High |
| C-08 | Broadening is instrumental only | 2 | Cannot Evaluate | Minor | Low |
| C-09 | WS2 redshift from 2% strain | 2 | Partially Supported | Minor | Medium |
| C-10 | All three WSe2 peaks maximal at AA (theory) | 2 | Partially Supported | Minor | Medium |
| C-11 | Agreement with previous calculations | 2 | Supported | none | Medium |
| D-01 | No significant localization at 2.3° | 3 | Partially Supported | Major | High |
| D-02 | Strained 0°: WSe2 peaks localized at AA | 3 | Partially Supported | Major | Medium |
| D-03 | Bernal intensity means weaker localization | 2 | Unsupported | Major | Medium |
| D-04 | Unstrained region: 15% less Bernal intensity | 3 | Cannot Evaluate | Major | Medium |
| D-05 | Theoretical area ratio 2.8 | 1 | Contradicted | Minor | Medium |
| D-06 | WS2 theory: Bernal localization | 2 | Supported | none | Medium |
| D-07 | Strained WS2 localized at AA | 3 | Partially Supported | Major | Medium |
| D-08 | Peak at 2.3 eV on Bernal sites | 2 | Partially Supported | Minor | Low |
| D-09 | 2.3° WS2 weakly localized at AA and W/S | 2 | Partially Supported | Minor | Medium |
| E-01 | Peak intensities track reconstruction | 2 | Partially Supported | Major | Medium |
| E-02 | Phase-plot ordinate from reflectance (Fig. 3e) | 2 | Contradicted | Minor | Medium |
| E-03 | Metrics stay valid under strain | 3 | Unsupported | Major | Medium |
| E-04 | Phase-space window and design principles | 3 | Partially Supported | Major | Medium |
| E-05 | Framework distinguishes true localization | 3 | Partially Supported | Major | Medium |
| E-06 | Electron localization necessary | 2 | Unsupported | Minor | Medium |
| F-01 | Directly visualized localization and delocalization | 3 | Partially Supported | Major | Medium |
| F-02 | Multiple resonances are insufficient | 3 | Partially Supported | Major | Medium |
| F-03 | Reconstruction and strain drive localization | 3 | Partially Supported | Major | Medium |
| F-04 | Strain moves localization sites | 3 | Partially Supported | Major | Medium |
| F-05 | WS2 localization evolves with strain | 3 | Partially Supported | Minor | Medium |
| F-06 | Mechanism experimentally unresolved before | 1 | Supported | none | Low |
| F-07 | Metrics extend to other systems | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Susarla et al., Hyperspectral imaging of excitons within a moiré unit-cell with a sub-nanometer electron probe, arXiv preprint (2022) | full_text | confirmed |
| C-002 | Naik et al., Nature of novel moiré exciton states in WSe2/WS2 heterobilayers, arXiv preprint (2022) | full_text | confirmed |
| C-003 | Elgvin et al., Advances in momentum-resolved EELS of phonons, excitons and plasmons in 2D materials and their heterostructures, arXiv (2025) | full_text | confirmed |
| C-004 | Carrascoso et al., Strain engineering in single-, bi- and tri-layer MoS2, MoSe2, WS2 and WSe2, arXiv preprint (2020) | full_text | confirmed |
| C-005 | Jin et al., Observation of Moiré Excitons in WSe2/WS2 Heterostructure Superlattices, arXiv preprint (2018) | full_text | confirmed |
| C-006 | Hagel et al., Impact of atomic reconstruction on optical spectra of twisted TMD homobilayers, arXiv preprint (2023) | full_text | confirmed |
| C-007 | Carrascoso et al., Biaxial versus uniaxial strain tuning of single-layer MoS2, arXiv preprint (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement (Figs. S1–S27, methods, Note 5.6) was not supplied; claims resting on it are Cannot Evaluate or note the gap.
- Refs. 12, 13, 22, 29 and 45 were read as preprints, not as published.
- Publisher copies of Egerton's delocalization papers were not reachable; the estimate relies on a review [C-003].
- Plot values were read by eye from 300–400 dpi renderings.
- The paper's other references were not opened; no statement of this review rests on them.
