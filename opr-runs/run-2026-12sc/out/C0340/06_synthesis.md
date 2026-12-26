# Review of "Three-dimensional imaging of oxygen dopant distribution in Sr2CuO3+δ by electron ptychography"

| | |
|---|---|
| Paper | arXiv:2608.20199v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses multislice electron ptychography (MEP) on a cross-section of a Sr2CuO3+δ film on SrTiO3 and reports interstitial oxygen between the Cu–O chains, clustered in tensile-strained regions. The lattice images, the first-layer strain modulation, the 4 Å substrate steps and the paired dislocations are well shown. Localized contrast appears at some equatorial midpoints. That it is added dopant oxygen, and that strain controls its distribution, is established only in part. The most important reason: the strongest sites have a Cu–Cu spacing near 3.9 Å, the chain-axis repeat, which is what a 90°-rotated chain domain would give, with chain oxygen at the midpoint; this is raised in the discussion as a related scenario that cannot yet be excluded. Separately, the count calibration does not match the experiment, and several numbers (δ, detection limit, calibration slice thicknesses) do not agree with the paper's own figures.

**In plain language.** The authors' images show faint extra signal, probably from oxygen, in places in a thin crystal film. It is not yet certain that this is extra oxygen added between atoms, because a small region of crystal turned by a quarter turn could look the same. Some of the counts and totals quoted do not match the pictures they come from.

## 2. What the paper establishes

- MEP resolves the film and substrate lattice, including apical oxygen (A-01, A-02).
- In simulation, intensity relative to apical oxygen rises with the number of clustered O and depends on slice thickness (C-01, C-04).
- In the first film layer, the Cu–Cu spacing alternates strongly and the strongest midpoint signals sit on expanded blocks; upper layers are nearly uniform (D-01, D-02, D-06).
- The substrate surface has steps of one perovskite row, seen in depth-resolved slices; dislocation cores come in pairs and coincide with the compressed regions; troughs hold an extra atomic row consistent with an n = 2 unit (E-02, E-05, E-07, F-01).
- The chains are viewed end-on (A-03).
- The paper states that depth resolution cannot yet separate interstitials from a vacancy–twin scenario, and that single interstitials may be missed (D-12).
- δ, whatever its exact value here, is below that of intentionally oxidized films (C-10).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Dopant interstitials are not separated from rotated chain domains or noise (B-01, B-02, D-07, D-10)

The candidate sites are selected to be lateral midpoints. A chain segment rotated by 90° would place its own chain oxygen there, over several atoms in depth, with Cu–Cu spacing near 3.928 Å (the paper's longer lattice constant, called a on p.4 and b in Fig. 3b) and Cu shifts at its ends. The strongest sites are near 3.9 Å (p.4). Orthorhombic chain films on cubic SrTiO3 are known to twin with perpendicular chains [C-001], a study the paper cites for other points. The paper mentions oxygen–vacancy twin domains (p.5) but the abstract and summary state interstitial dopants without that caveat. In addition, no noise threshold, false-positive rate or Oi-free control is given, so weak features are not separated from reconstruction background. The statements that clusters cause the expansion and that added oxygen accommodates tensile strain rest on this identification. *Resolution:* simulate a rotated segment against an interstitial cluster at experimental conditions; determine domain variants (XRD or plan view); report thresholds and false-positive rates.

#### I-2: The strain preference rests on few sites and does not generalize (D-03, D-09, D-13, D-14)

![Fig. 3a: most green dots sit on grey or faintly coloured blocks; strong red blocks are few and in the lowest film layer](figures/fig3a_crop.png)

*Look at where the green dots (Oi) sit against block colour (Cu–Cu spacing). From Fig. 3a of Yang et al., arXiv:2608.20199v1; CC BY 4.0; cropped and resized.*

Estimated from the panel (approximate): about 31 of 38 dots are on blocks below 3.65 Å. The occupied fraction is about 0.3 near the bulk spacing and close to 1 on the roughly seven blocks above 3.65 Å. So a preference exists at those few sites, but most detections are near the shorter lattice constant, 3.512 Å, which the text calls "moderate tensile strain". Fig. 3b omits empty sites, overlays three reconstructions of the same sites under one fit, and shows about twice as many first-layer points per reconstruction as Fig. 3a has first-layer dots. One dataset on one film cannot support statements about cuprates or strain as a doping control; no strain was varied. *Resolution:* per-site table including empty sites, several fields and lamellae, and a strain series.

#### I-3: The count calibration is not matched to the experiment (C-06)

The calibration (Fig. 2) is a simulated 10 nm slab; the experiment is about 20 nm thick. Curves are shown for dz = 5, 8, 10 Å while counts are reported for 4, 6, 8 Å, no count carries an uncertainty, and the method is not tested on known counts. The counts are then a semi-quantitative ranking. *Resolution:* calibration curves at 4, 6, 8 Å and matched thickness and dose, with scatter.

#### I-4: Links to dislocations and steps are indirect or not shown (E-06, E-09)

The paper places dislocation cores at the compressive regions; the expanded, Oi-rich first-layer blocks lie between the pairs, so dislocations are tied to the Oi only through the strain pattern. Oi positions are never overlaid on the step or core maps, and Fig. 3a is a projection while the steps vary with depth, so no influence of roughness is shown. *Resolution:* one co-registered x–z map and distance statistics.

## 4. Minor and cosmetic points

- Labelling: p.4 gives a = 3.928 Å, b = 3.512 Å and calls x the b-axis, while Fig. 3b labels these the other way round; the [010] zone axis agrees with the figure.
- B-03: columns are wavy away from Oi too; displacements are not quantified.
- B-05: the stated minimum of two O per column does not fit Fig. 3b, which plots 1.2–1.9.
- B-04, B-06, B-07: thresholds, beam-stability evidence and the dose simulation are not available or not shown.
- C-02: five Oi reach 0.55–0.79 of the apical intensity, not equal to it.
- C-03: single-atom visibility holds in a simulation whose dose is not stated.
- C-05: relative intensity is not compared with absolute phase.
- C-07: only the 8 Å counts have a plotted calibration curve.
- C-08: similarity across dz is by eye.
- C-09: δ ≈ 0.005 is quoted without a derivation. From Fig. 3a (about 33 sites in the upper four layers), a typical 2.2 O per site and about 5100 Cu (25 columns × 51 along 20 nm × 4 layers), δ ≈ 0.014, about three times larger (±50%, inputs read from figures). The comparison with oxidized films still holds.
- D-04: the second spacing group is broad and first-layer only.
- D-05: the spacings called "moderate tensile strain" lie close to the 3.512 Å bulk value.
- D-08: the fit has about 2 O at zero expansion, so not proportional.
- D-11: Oi are most abundant at the interface per site, not in number of sites (about 5 in the first layer, 13 in the second from the top).
- E-01 (cosmetic): "van der Waals gap" is not shown; the paper elsewhere says Ruddlesden–Popper gap.
- E-03: picometre roughness has no stated precision.
- E-04: only one dislocation pair follows a step over much of the depth.
- E-08: the first layer stays wrinkled.
- F-02: MEP capability for counting oxygen is indicated, not validated.

## 6. References

Ref. [7] (read as preprint) is adequate for the δ comparison and also reports twin domains. Ref. [36] (preprint) supports normalizing slice offsets; ref. [26] (preprint) supports MEP detection of a heavy interstitial. Refs. [37] and [38] were read as abstracts and are adequate for their limited uses. Refs. [8] and [35] could not be read.

## 7. Methods

Lattice imaging and depth-resolved mapping of steps and dislocation cores are sound. Detection lacks thresholds and nulls; count calibration is not matched to the experiment; domain orientation is not characterized; the correlation lacks empty sites, uncertainties and replication; no data or code statement is given and the supplement is a placeholder.

## 8. What would settle the open questions

1. Simulated MEP of a 90°-rotated segment and of interstitial clusters, at experimental thickness, dose and dz (I-1).
2. Domain-variant characterization of the same film (I-1).
3. Threshold and false-positive rate, including an Oi-free region (I-1).
4. Calibration curves at 4, 6, 8 Å and matched thickness; δ arithmetic (I-3; C-09).
5. Per-site table with empty sites, several lamellae (I-2).
6. Films at different strain under the same oxidation (I-2).
7. Co-registered Oi–strain–step–dislocation map (I-4).

There are no Critical findings; items 1–3 are the smallest set that would resolve the central one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: oxygen dopants directly imaged | established in part |
| B-02: oxygen at interstitial sites | established in part |
| C-06: quantification method | established in part |
| D-03: amount correlates with spacing | established in part |
| D-09: strong preference for tensile regions | established in part |
| D-13: distribution in cuprates strain-sensitive | established in part |
| D-14: strain as doping parameter | established in part |
| E-06: regions associated with dislocations and steps | established in part |
| F-01: dislocations and roughness resolved | established |

For D-13 and D-14 the narrower forms are limited: a non-uniform distribution in one field of view, and a hypothesis to test.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film growth | 1 | Supported |  | Medium |
| A-02 | lattice image | 1 | Supported |  | High |
| A-03 | zone axis and axis labels | 1 | Supported |  | High |
| B-01 | direct imaging of oxygen dopants | 2 | Partially Supported | Major | Medium |
| B-02 | interstitial sites | 2 | Partially Supported | Major | Medium |
| B-03 | lateral displacements near Oi | 2 | Partially Supported | Minor | Medium |
| B-04 | identification criteria | 2 | Cannot Evaluate | Minor | High |
| B-05 | minimum detectable count | 2 | Contradicted | Minor | High |
| B-06 | dose chosen to avoid modification | 2 | Cannot Evaluate | Minor | High |
| B-07 | dose needed for one Oi | 2 | Cannot Evaluate | Minor | High |
| C-01 | simulated intensity scales with count | 1 | Supported |  | High |
| C-02 | five Oi as bright as apical oxygen | 1 | Contradicted | Minor | High |
| C-03 | single Oi resolvable | 1 | Partially Supported | Minor | Medium |
| C-04 | smaller dz gives higher ratio | 1 | Supported |  | High |
| C-05 | relative intensity more reliable than phase | 2 | Unsupported | Minor | High |
| C-06 | quantification method | 2 | Partially Supported | Major | High |
| C-07 | counts from the Fig. 2d calibration | 2 | Partially Supported | Minor | High |
| C-08 | similar correlations across dz | 2 | Partially Supported | Minor | High |
| C-09 | δ ≈ 0.005 | 2 | Contradicted | Minor | Medium |
| C-10 | small compared with annealed films | 1 | Supported |  | Medium |
| D-01 | prominent Oi in the first layer | 2 | Supported |  | High |
| D-02 | relaxation away from the interface | 2 | Supported |  | High |
| D-03 | clustering and correlation with spacing | 2 | Partially Supported | Major | High |
| D-04 | two preferred spacings | 1 | Partially Supported | Minor | Medium |
| D-05 | "moderate tensile strain" below 3.6 Å | 2 | Partially Supported | Minor | High |
| D-06 | clusters near 3.9 Å | 2 | Supported |  | Medium |
| D-07 | clusters cause the expansion | 2 | Partially Supported | Major | Medium |
| D-08 | expansion proportional to amount | 2 | Contradicted | Minor | High |
| D-09 | strong preference for tensile regions | 2 | Partially Supported | Major | Medium |
| D-10 | oxygen accommodates the tensile strain | 2 | Unsupported | Major | Medium |
| D-11 | most abundant near the interface | 2 | Partially Supported | Minor | Medium |
| D-12 | alternative scenario not yet distinguishable | 1 | Supported |  | High |
| D-13 | not random in cuprates | 3 | Partially Supported | Major | High |
| D-14 | strain as a tuning parameter | 3 | Partially Supported | Major | High |
| E-01 | van der Waals gap | 1 | Partially Supported | Cosmetic | Low |
| E-02 | 4 Å substrate steps | 2 | Supported |  | High |
| E-03 | picometre-level roughness | 2 | Unsupported | Minor | High |
| E-04 | dislocation pairs near step edges | 2 | Partially Supported | Minor | Medium |
| E-05 | dislocations coincide with compression | 2 | Supported |  | Medium |
| E-06 | tensile regions associated with dislocations and steps | 2 | Partially Supported | Major | Medium |
| E-07 | n = 2 intergrowth in troughs | 2 | Supported |  | Low |
| E-08 | intergrowth removes roughness | 2 | Partially Supported | Minor | Medium |
| E-09 | roughness and dislocations influence dopants | 2 | Partially Supported | Major | High |
| F-01 | MEP resolves dislocations and roughness | 2 | Supported |  | High |
| F-02 | MEP as a tool for light dopants | 2 | Partially Supported | Minor | Medium |
| F-03 | motivation | 1 | Supported |  | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [7] Chen et al. 2021 (preprint read) | full_text | confirmed |
| C-002 | [36] Bhat et al. 2026 (preprint read) | full_text | confirmed |
| C-003 | [26] Chen et al. 2024 | full_text | confirmed |
| C-004 | [38] Karimoto et al. 2001 | abstract | confirmed |
| C-005 | [37] Kim et al. 2021 | abstract | confirmed |
| C-006 | [8] Hiroi et al. 1993 | metadata | unverified |
| C-007 | [35] Voyles et al. 2003 | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material (ref. [33], Figures S1–S3) was not available; B-04, B-06 and B-07 are Cannot Evaluate, and the supplement could change C-07.
- No 4D data or code; nothing was re-reconstructed.
- Site counts, block spacings and plotted values were read from the PDF figures. Fig. 3a counts are good to about ±2 per layer; the occupancy estimate uses colour sampling and is approximate.
- The δ estimate assumes about 20 nm depth, 3.9 Å along the beam and one counted cluster per column.
- Refs. [8] and [35] were not read; [37] and [38] only as abstracts; [7] and [36] as preprints.
- The statement on SrO–SrO bonding (E-01) is from recollection.
- The rotated-domain explanation is an argument from geometry, not simulated here.
