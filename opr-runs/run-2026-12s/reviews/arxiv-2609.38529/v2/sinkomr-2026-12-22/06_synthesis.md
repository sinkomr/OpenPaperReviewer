# Review of "Single-particle detection of the Néel transition in LaCrO$_3$ microcrystals via widefield nitrogen-vacancy center magnetic imaging"

| | |
|---|---|
| Paper | arXiv:2609.38529, v2 (the PDF's printed title differs: "Imaging antiferromagnetic domains through the Néel transition in single LaCrO3 microcrystals via widefield nitrogen-vacancy magnetometry") |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images the stray field of single LaCrO3 microcrystals with a layer of nitrogen-vacancy centres in diamond. The central observation holds: in several particles a field appears on cooling near the Néel temperature, does not follow a rotating 1 mT field, and forms a different pattern at each cooldown with recurring elements. Two headline statements need narrowing. The attribution of recurrence to structurally pinned domains is not tested by any structural measurement, and the field maps are not registered to the particle (C-05). The method is therefore shown to detect the transition, changing field patterns and static magnetic sources, but not yet to determine domain structure (E-03).

**In plain language.** The authors use tiny magnetic sensors in diamond to watch single crystals become magnetically ordered as they cool. They do see this, and the pattern is partly the same and partly different each time. Why parts of the pattern repeat is not yet known. The temperature of each crystal is also not known precisely.

## 2. What the paper establishes

- A temperature-switched stray field near the Néel temperature in single particles (B-01, B-03, B-04), in all five particles counted (B-02). Particle 3 is weak, but its maps (Fig. S12b) show the same pattern at three temperatures and none at 298 K.
- Multiple differently oriented regions of micrometre size, which change between cooldowns (C-01, C-07).
- Recurrence of field features (C-02, C-03) with a sign that varies between cooldowns (C-04). The paper shows neither a chance comparison nor a sign count; both were computed here from the 40 maps embedded in Fig. S4a. Five principal components carry 0.53 of the variance against 0.35–0.46 for position-scrambled maps, and the main central feature is positive 20 times and negative 20. A weak fixed component remains.
- Temperature-independent, field-insensitive magnetic sources in nine particles, attributed to impurities (D-02, D-03), with nothing identifying them in the ensemble data (D-05).
- Methods done well: ensemble SQUID and XRD on the same synthesis; a laser-power test that exposes particle heating and is reported openly in the text (A-06); a field-rotation test; forty cooldowns on one particle.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Structural pinning and domain structure are not determined (C-05, E-03)

Sec. IV C states that the domain architecture "is fixed and structurally pinned". No twin, strain or defect measurement is made, no domains are counted, and no map carries a particle outline. Particle 1 is about 5 µm across (Fig. 1) while its field structure spans about 10 µm, so the outer lobes are stray field rather than domain positions. Fixed particle shape or surface defects would also make features recur. The cited source for the link between twin variants and easy axes was read only as an abstract, which does not address it. A registered structural map and a reconstructed magnetization for one particle would settle this. The abstract's statement that the method is a probe of domain structure and impurity phases holds in the narrower sense of detecting patterns and magnetic sources.

## 4. Minor and cosmetic points

- Particle 3 (note on B-02, which is Supported): its mean-magnitude curve is noise-limited, as the Fig. 2 caption says (about 0.08 µT at low temperature, 0.055–0.065 µT at 296–298 K). Frame-by-frame off-particle subtraction would give a usable curve.
- A-03: the stated 10–50 µm size range conflicts with Particle 1 (about 5 µm) on the figure cited for it.
- C-06: the text says the maps do not change with cooling rate; the maps in Fig. S13 differ. The caption's statement (no resolved change in mean magnitude or qualitative domain number) is what the data give.
- A-07: the stated canting definition and 0.52° give about 2×10³ A/m, not 4×10³ A/m. The later conclusions survive.
- A-05: ±0.4 K is repeatability; the 298.15 K reference is assumed.
- B-05, B-07, E-04: Particle 1, in a later mounting, ran at least about 3 K hotter than the diamond reading, so closeness of onsets to the ensemble value is not meaningful, and differences between particles cannot be assigned.
- B-06: the flattening at low temperature has no isolated cause.
- B-08: field rotation is shown for Particle 1 only.
- A-10: the microtesla field scale is explained qualitatively.
- D-01: full temperature sweeps are reported for five of the nine static particles.
- D-04: a two-dimensional map does not place a source inside the particle.
- D-06: ensemble M(H) loops above TN can separate a ferromagnetic part.
- Fourth field angle: 180° in the text and Fig. S4a, 240° in Fig. S5.
- Fig. S10 uses different NV axes from Fig. 2d for P1, P2 and P5.
- The linewidth proxy (Sec. IV A) is explained by field gradients across a pixel. A gradient of 1–10 µT/µm over 110 nm shifts the line by 3–30 kHz, small against the sub-MHz to MHz widths seen in Fig. S1b (read by eye). The proxy does track the field; its mechanism is not shown. This is an observation of the review and is not a registered claim.
- The range "0.97 < T/TN < 1.03" omits the 298 K points (1.04).
- The PDF and listing titles differ. Reference [41] still has a URL placeholder.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[34] supports the canting angle (model calculation). [14] supports the transition temperature. [43] supports the thermometry coefficient. [15] was read only as an abstract and [37] not at all, so the twin-variant argument and the anisotropy value are unverified here. The record of [7] carries a correction notice; no claim rests on it.

## 7. Methods

Field imaging is adequate for detection but lacks registration and stand-off (Topic 1). Thermometry is sound in relative terms; particle temperature is not established (Topic 2). The scalar proxies depend on baseline and axis choice (Topic 3). The cooldown data set is strong but analysed without a null or sign count (Topic 4). Impurity controls lack M(H), elemental analysis and a bare-sensor survey (Topic 5). No data or code statement is given (Topic 6).

## 8. What would settle the open questions

1. Registered overlays of maps on particle images, and a structural (twin) map of one imaged particle. Resolves I-1.
2. Frame-by-frame off-particle background subtraction and longer averaging for Particle 3.
3. Laser-power series per particle, or a thermally anchored mount.
4. Mean map, chance comparison and sign table from raw maps.
5. M(H) above TN, elemental mapping and a bare-diamond survey.
6. Deposit of maps and analysis code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: transition resolved in single particles | established |
| B-02: five particles show a transition | established |
| C-01: multiple micron-scale domains | established |
| C-03: locations recur | established |
| C-04: sign set independently | established |
| C-05: domains structurally pinned | established in part |
| D-03: attribution to ferromagnetic impurities | established |
| D-05: hidden in ensemble measurements | established |
| E-03: NV established as probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Yb doping does not alter the magnetism | 1 | Supported | none | High |
| A-02 | Ensemble Néel temperature | 1 | Supported | none | High |
| A-03 | Particle size range | 1 | Contradicted | Minor | Medium |
| A-04 | Detection limit | 1 | Supported | none | Medium |
| A-05 | Temperature calibration | 1 | Partially Supported | Minor | Medium |
| A-06 | Particle hotter than diamond | 1 | Supported | none | Medium |
| A-07 | Canted moment | 1 | Partially Supported | Minor | High |
| A-08 | Single-domain size | 2 | Supported | none | Medium |
| A-09 | Rotation field | 1 | Supported | none | Medium |
| A-10 | Why fields are only microtesla | 2 | Partially Supported | Minor | Medium |
| B-01 | Transition resolved in single particles | 2 | Supported | none | High |
| B-02 | Five transitioning particles | 2 | Supported | none | Medium |
| B-03 | Particle 1 turn-on and plateau | 1 | Supported | none | High |
| B-04 | Three proxies agree | 1 | Supported | none | High |
| B-05 | Onset temperatures differ between particles | 2 | Partially Supported | Minor | Medium |
| B-06 | Saturation reflects cooling limit | 2 | Partially Supported | Minor | Medium |
| B-07 | Spread dominated by thermal contact | 2 | Partially Supported | Minor | Medium |
| B-08 | Field rotation | 1 | Partially Supported | Minor | High |
| C-01 | Multiple magnetic domains | 2 | Supported | none | Medium |
| C-02 | Five principal components | 2 | Supported | none | High |
| C-03 | Domain locations recur | 2 | Supported | none | Medium |
| C-04 | Sign set independently | 2 | Supported | none | Medium |
| C-05 | Domains pinned by structure | 2 | Partially Supported | Major | Medium |
| C-06 | No change with cooling rate | 1 | Contradicted | Minor | High |
| C-07 | Micron-scale domains dominate | 2 | Supported | none | Medium |
| C-08 | No dependence on field angle | 1 | Supported | none | Medium |
| D-01 | Temperature-independent signals | 1 | Partially Supported | Minor | Medium |
| D-02 | Impurity signals are stronger | 1 | Supported | none | Medium |
| D-03 | Attribution to ferromagnetic impurities | 2 | Supported | none | Medium |
| D-04 | Impurity inside the microparticle | 2 | Partially Supported | Minor | Medium |
| D-05 | Hidden in ensemble measurements | 2 | Supported | none | Medium |
| D-06 | Ensemble cannot separate the impurity | 2 | Unsupported | Minor | Medium |
| E-01 | Prior probes were ensemble ones | 1 | Supported | none | Low |
| E-02 | No prior NV imaging of this kind | 2 | Supported | none | Low |
| E-03 | NV established as probe | 2 | Partially Supported | Major | Medium |
| E-04 | Measuring particle-to-particle variability | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kim and Min, New J. Phys. 13, 073034 (2011) | full_text | confirmed |
| C-002 | Tiwari et al., arXiv:1403.3784 | full_text | confirmed |
| C-003 | Zhou et al., Phys. Rev. Lett. 106, 057201 (2011) | abstract | confirmed |
| C-004 | Acosta et al., Phys. Rev. Lett. 104, 070801 (2010) | full_text | confirmed |
| C-005 | Folven et al., Phys. Rev. B 84, 220410 (2011) | abstract | confirmed |
| C-006 | Levine et al., arXiv:1910.00061 | full_text | confirmed |
| C-007 | Ikeda et al., Appl. Magn. Reson. 46, 1053 (2015) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code was available. The recurrence and sign tests use maps recovered by inverting the colour scale of the embedded Fig. S4a raster (±3 µT saturation, about 1% of pixels); the scripts are not part of the review folder.
- Values read from plots carry the reading uncertainties given in the extraction.
- [15] was read as an abstract only, [37] not at all, [40] was not retrieved; many background references were not opened or record-checked.
- Core checklist benchmark sources were not opened; no statement in this review rests on them.
- The assumed Cr moment (3 µB) and cell volume (58.6 Å³) in A-07, and the exchange stiffness in A-08, are textbook-order values recalled, not looked up.
