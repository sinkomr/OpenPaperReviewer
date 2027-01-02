# Review of "Ge-I to Ge-II phase transition under large plastic deformation at high pressures : an in situ study"

| | |
|---|---|
| Paper | arXiv:2612.36449, v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares the diamond (Ge-I) to beta-Sn (Ge-II) transition of germanium under silicone oil and under compression and shear in a rotational anvil cell, using XRD, Raman and EXAFS. The central observation holds: without a pressure medium, Ge-II is present while the surrounding Ge-I lattice is at about 3 GPa, far below the 10.4 GPa onset under silicone oil. The quantitative and mechanistic claims built on it are weaker. The phase fractions and some derived quantities do not agree with the paper's own figures or equations, and the claim that stress concentrators have been quantified at near-ideal stresses is not established. The most important reason is that both magnitude estimates are model inversions that are not validated: the Raman model also returns up to 5 GPa under silicone oil, where XRD gives about 0.1 GPa.

**In plain language.** Squeezing germanium unevenly makes it change into a metallic form at much lower pressure than squeezing it evenly. The experiment shows this. It does not show how large the tiny local stresses that might cause it are. Several reported numbers need to be rechecked.

## 2. What the paper establishes

- Under silicone oil, Ge-II appears at about 10.4 GPa and the change is complete near 12.7 GPa (B-01, B-02), with a volume drop of about 17 % (B-11) and a differential stress near 0.1 GPa (C-03).
- In the cell without medium, Ge-II is present when Ge-I is at about 3 GPa, against 10.4 GPa under silicone oil (B-03, B-04), and the Ge-II lattice itself reads about 10 GPa (B-05). This second result is interesting and barely discussed in the body text.
- Torsion at one load raises the Ge-II fraction at every radius and at equal pressure (B-08).
- Ge-I disorder well beyond thermal and macroscopic-stress terms appears by 4.8 GPa (G-03).
- Ge-I deforms plastically under this loading before 3 GPa (C-02), carrying a differential stress of a few GPa (C-01, value disputed).
- Completion occurs in the same broad range in both runs (B-07, F-01).
- Both phases develop fibre textures, with <011> (Ge-I) and [001] (Ge-II) along the load axis (E-01 to E-03).
- Measurement practice that helps: the same powder under both conditions, three probes, radial mapping of pressure and fraction, linear lattice-strain plots, and EXAFS glitch removal by rotating the cell.

## 3. Main problems

### 3.1 Critical

#### I-1: The grain-level stress of about 10 GPa is not established (F-03, H-01)

The value comes from a line-shape model that fits pressure and a lognormal stress distribution together, with estimated pressure-dependent deformation potentials and no quoted parameters or uncertainties. In Fig. 11c it jumps from 0 at 0.2 GPa to about 11 GPa at 1.7 GPa with no point between. Applied to the silicone-oil run it gives up to 5 GPa, where XRD gives about 0.1 GPa (Fig. 5b), so it is not specific to deviatoric stress. A differential stress of 11 GPa implies a maximum shear of 5.5 GPa as a grain average, above the 4.5 GPa ideal shear strength the paper quotes [C-002, abstract]. The paper compares it with the 14 GPa tensile strength and notes that Raman is local and samples the contact surface; the computed limits are for particular planes at zero pressure, so this point is indicative. The silicone-oil result is the stronger one. The abstract's "first in situ quantitative estimates of stress concentrators" (H-01) rests on this number; priority itself was not searched. What would resolve it: show that the inversion returns near zero on the silicone-oil data and recovers a known stress, or measure local strain by spatially resolved diffraction.

#### I-2: The EXAFS data do not show concentrators at limiting stresses, or validate the mechanism (G-04, H-02)

The limiting stress is obtained by dividing an unexplained bond-length spread (0.071 A) by the spread modelled for the XRD stress (0.0159 A) and multiplying the stress by that ratio, 4.5. Disorder from dislocation cores, interfaces or pressure gradients is not a uniform elastic stress, and a volume average cannot separate a small fraction of highly strained bonds from a large fraction of mildly strained ones. Neither Raman nor EXAFS resolves a pile-up, the Raman stress is already saturated at 2 GPa, and EXAFS has one Ge-I state between 4.8 and 13.6 GPa, so continuous generation of concentrators is not followed. What would resolve it: local strain mapping near nucleating Ge-II.

### 3.2 Major

#### I-3: Phase fractions and onset pressures disagree within the paper (B-10, B-06)

The text gives about 5 % Ge-II at P5 rising to 8 % on rotation; Fig. 4 shows about 2 % at the centre after rotation; Fig. 9 uses about 6 %. The 3.1 GPa pattern of Fig. 2b has clear Ge-II reflections: in a rough peak-area comparison they carry about 9 % of the Ge-II plus Ge-I area, about the same as at 5.7 GPa, whereas Fig. 9 puts c near zero at 3.1 GPa. This proxy ignores structure factors and texture (perhaps a factor of two). "Initiation at about 3 GPa at all radii" holds for the P7 scan, but in the P5 scan c is about 0 at 3.2 GPa and passes the 1 % threshold only above 4 GPa. What would resolve it: one table of c with uncertainty, per state and radius, used by the text and all figures.

#### I-4: The strain-controlled law is less tested than stated (D-02, D-04)

The kinetic fit uses four points on one path where pressure and strain rise together, omits B, w and q0, and so cannot separate strain control from pressure control; the source study for Zr tested three paths [C-004]. The torsion step at P7 (Fig. 4) shows that strain matters (B-08), but it is not used to test the law. The "general rule" (D-04) does not follow. What would resolve it: two or more distinct p-q paths, including torsion at constant load, fitted together.

#### I-5: The differential stress does not follow from the stated equation (C-01)

Calculation: at 3.1 GPa, Fig. 5a gives M0 = 5.606 A and M1 = -0.0257 A. With S11 - S12 - S44/2 = 0.0050 per GPa (ambient Ge constants [C-013]), Eq. 12 gives 6 x 0.0257 / (5.606 x 0.0050) = 5.5 GPa. The plotted 2.7 GPa matches a factor of 3 (stress weight alpha = 1) instead of 6 (alpha = 0.5, as stated). The same holds at 0.5 and 1.1 GPa. Either the text or Fig. 5b needs correction, and with it the Raman-to-XRD ratio. Yielding before 3 GPa survives either way.

#### I-6: The rise of the disorder parameter to 0.013 needs more support (G-02)

The rise is clear at 4.8 GPa (0.009(2)). The 0.013(4) value comes from a two-structure fit with overlapping shells and unreported fractions and correlations; its Ge-I bond length (2.33(4) A) is about one error bar below what the paper's volume data imply (2.38 A). What would resolve it: fit statistics and a fit with distances constrained by XRD.

#### I-7: The orientation relationship is a candidate, not an identification (E-04)

It is the best correlation between two broad bulk textures at one state, with no score, competing maxima or randomized control; the paper's "suggest" and "statistical texture correspondence" do not say how much better it is than other relations. The arithmetic checks: the quoted relation is 6.0 degrees from a Bain correspondence (beta a-axes along cube <100>) composed with a 60 degree rotation about <111>. With the other choice of basal axes it is 36 degrees away. The attribution to Ref. [65] could not be confirmed (E-05).

## 4. Minor and cosmetic points

- Domain sizes and dislocation densities do not follow from Fig. 6 (C-04, C-05). The ambient (111) value in Fig. 6a, 0.0018, read in A^-2 as labelled, means a peak 1.2 degrees wide against about 0.19 degrees in Fig. 2b; read in nm^-2 the widths are compatible but the densities are about 100 times too high. The intercept (0.0019) gives D = 2 nm or 21 nm, not 57 nm, and 8/1.6 is 5, not 7. No number from Fig. 6 enters the abstract or conclusions, and the trends stand.
- The threefold reduction refers to the Ge-I lattice pressure, from one loading, reached by compression alone; the paper's Ref. [50] reports 8.1 GPa for direct compression without medium [C-001, abstract], which is not discussed (B-04).
- No thickness, h0 or q0 values are given (A-02).
- Higher completion pressure and the fall in dislocation density are hedged, untested suggestions (B-09, C-06).
- Classification as strain-induced is plausible but leans on the radius argument (D-01).
- k = 14.2 has no uncertainty and B is not reported (D-03).
- Ge-II plane-orientation wording conflicts with the inverse pole figure; the axis correspondence is between textures, not grains (E-02, E-03).
- Broadening alternatives (gradient, confinement, heating) are not excluded (F-02).
- The Raman to XRD stress ratio is 3 to 5 depending on pressure, not one value (F-04).
- Ambient bond length is given as 2.465 A in text and 2.45 A in Fig. 13 (G-01). The pile-up estimate is not a pile-up calculation (G-05).
- The abstract says Raman shows "splitting"; the spectra show broadening with partial structure.
- Figs. 7, 8 captions read "Sb" for "Sn"; "eqn. 24" refers to Eq. 23.
- Reference entries [24] and [25] end in stray markup strings; [31] carries the DOI of [6] and no work with its title was found; the DOI of [59] has no record, and the title it gives belongs to an article by Hemley, Mao and Struzhkin (doi:10.1107/S0909049504034417), not by Duffy [C-012].
- The arXiv abstract is shorter than the PDF abstract.
- In Ref. [9] the hydrostatic Zr value implied by the factor 4.5 is about 5.4 GPa, quoted as 6 GPa [C-004].

## 6. References

Refs. [50], [69], [9] and [32] support their use [C-001, C-002, C-004, C-005]; [57], [58], [62] and [66] support the method or background use [C-008, C-009, C-010, C-007]. The thermal values quoted from [72] follow from the potential coefficients in its abstract (sigma^2 = kT/alpha at 300 K) [C-003]. The orientation relationship attributed to [65] was not found in the repository manuscript; supplement and published version were not read [C-006]. The bulk moduli quoted from [54] were not checked [C-011].

## 7. Methods

Loading and sampling are informative but change medium, gasket and anvils together, with one loading reported. Phase fractions lack uncertainties and a detection limit. The lattice-strain plots are clean but the conversion to stress needs restating. Line-profile analysis has a units or fit problem. Kinetics lacks a second path. The Raman inversion is unvalidated; EXAFS fit statistics are absent; glitch removal and the fixing of S0^2 and Delta E0 are reasonable. Textures are shown clearly; the orientation search lacks a null. No data or code are offered.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Validate the Raman inversion on the silicone-oil data and report parameters, uncertainties and degeneracies.
2. Map local elastic strain near transforming regions (grain-resolved or nanobeam diffraction).
3. Publish one table of c, phase pressures, h and q per state and radius, with refinement fits.
4. Restate alpha and recompute the differential stress.
5. Recheck units, instrumental correction and intercepts in the line-profile analysis.
6. Run compression-only and constant-load torsion paths in the same gasket, repeated.
7. Report EXAFS fractions, correlations and R-factors.
8. Test the OR search against randomized textures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Hydrostatic onset at 10.4 GPa | established |
| B-03: Ge-II at 3.1 GPa without medium | established |
| B-04: Threefold lower initiation pressure | established |
| B-05: 3.1 GPa in Ge-I, 10.3 GPa in Ge-II | established |
| B-06: Initiation pressure independent of radius | established in part |
| B-07: Similar completion pressures | established |
| B-08: Fraction grows with strain at fixed load | established |
| C-02: Plastic deformation before the transition | established |
| D-02: Strain-controlled kinetics | established in part |
| E-04: Sigma3-twin Bain orientation relationship | established in part |
| F-03: Grain stress about 10 GPa | not established |
| G-02: Disorder parameter rises to 0.013 | established in part |
| G-03: Disorder mainly from defects | established |
| G-04: Concentrators at limiting stresses | not established |
| H-01: First quantitative estimates of concentrators | not established |
| H-02: Concentrator hypothesis validated | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two compression geometries | 1 | Supported |  | High |
| A-02 | Accumulated plastic strain from thickness | 1 | Partially Supported | Minor | High |
| A-03 | Onset pressure of Si under strain (imported) | 1 | Supported |  | High |
| A-04 | Ideal strength of Ge (imported) | 1 | Supported |  | Medium |
| B-01 | Hydrostatic onset | 1 | Supported |  | High |
| B-02 | Hydrostatic completion | 1 | Supported |  | Medium |
| B-03 | Ge-II at 3.1 GPa under HP-LPD | 2 | Supported |  | High |
| B-04 | Threefold reduction of initiation pressure | 2 | Supported |  | Medium |
| B-05 | Different pressures in the two phases | 2 | Supported |  | Medium |
| B-06 | Initiation pressure independent of radius | 2 | Partially Supported | Major | Medium |
| B-07 | Similar completion pressures | 2 | Supported |  | Medium |
| B-08 | Fraction grows with strain at fixed load | 2 | Supported |  | Medium |
| B-09 | Cause of higher completion pressure | 2 | Unsupported | Minor | High |
| B-10 | Fraction at P5 | 1 | Contradicted | Major | High |
| B-11 | Volume drop across the transition | 1 | Supported |  | Medium |
| C-01 | Saturated differential stress of 2.7 GPa | 2 | Contradicted | Major | Medium |
| C-02 | Plasticity reached before the transition | 2 | Supported |  | Medium |
| C-03 | Small stress under silicone oil | 1 | Supported |  | Medium |
| C-04 | Coherent domain size | 2 | Contradicted | Minor | Medium |
| C-05 | Dislocation density | 2 | Contradicted | Minor | High |
| C-06 | Fall of dislocation density | 2 | Unsupported | Minor | Medium |
| D-01 | Classification as strain-induced | 2 | Partially Supported | Minor | Medium |
| D-02 | Kinetic equation describes Ge | 2 | Partially Supported | Major | Medium |
| D-03 | Rate constant | 2 | Partially Supported | Minor | Medium |
| D-04 | General rule across materials | 3 | Unsupported | Major | High |
| E-01 | Fibre texture | 1 | Supported |  | Medium |
| E-02 | Preferred orientations | 1 | Partially Supported | Minor | Medium |
| E-03 | Axis correspondence | 2 | Partially Supported | Minor | Medium |
| E-04 | Orientation relationship | 2 | Partially Supported | Major | Medium |
| E-05 | Attribution of the reference OR | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | Raman signal lost near 13.5 GPa | 1 | Supported |  | Medium |
| F-02 | Broadening from deviatoric stress | 2 | Partially Supported | Minor | Medium |
| F-03 | Grain-level stress of 11 GPa | 3 | Unsupported | Critical | Medium |
| F-04 | Ratio to the XRD estimate | 1 | Partially Supported | Minor | Medium |
| G-01 | Ge-I bond shortening | 1 | Partially Supported | Minor | Medium |
| G-02 | Rise of the disorder parameter | 2 | Partially Supported | Major | Medium |
| G-03 | Disorder attributed to defects | 2 | Supported |  | Medium |
| G-04 | Stress concentrators at limiting stresses | 3 | Unsupported | Critical | Medium |
| G-05 | Pile-up sufficient for instability | 2 | Unsupported | Minor | Medium |
| G-06 | Disorder returns to thermal values | 1 | Supported |  | Medium |
| H-01 | First in situ quantification | 3 | Unsupported | Critical | Medium |
| H-02 | Validation of the concentrator hypothesis | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. S. Menoni et al.; doi:10.1103/PhysRevB.34.362 | abstract | confirmed |
| C-002 | D. Roundy et al.; doi:10.1103/PhysRevB.64.212103 | abstract | confirmed |
| C-003 | A. Yoshiasa et al.; doi:10.1107/S0909049598011947 | abstract | confirmed |
| C-004 | K. K. Pandey et al.; arXiv:1912.03259 | full text | confirmed |
| C-005 | S. Yesudhas et al.; doi:10.1038/s41467-024-51469-5 | full text | confirmed |
| C-006 | H. Chen et al.; doi:10.1038/s41467-022-28604-1 | full text | confirmed |
| C-007 | K. Gaál-Nagy et al.; doi:10.1103/PhysRevB.73.134101 | full text | confirmed |
| C-008 | A. K. Singh et al.; doi:10.1063/1.352809 | abstract | confirmed |
| C-009 | A. K. Singh et al.; doi:10.1063/1.367872 | abstract | confirmed |
| C-010 | T. Ungár et al.; doi:10.1107/S0021889899009334 | abstract | confirmed |
| C-011 | X. Yan et al.; doi:10.1063/1.4919003 | abstract | confirmed |
| C-012 | R. J. Hemley, H.-K. Mao, V. V. Struzhkin; doi:10.1107/S0909049504034417 | abstract | corrected |
| C-013 | J. Zhao, J. Wang, G. Wang; arXiv:physics/0004066 | full text | confirmed |

## Appendix C: Limits of this review

- No supplementary material or data were supplied; no fit could be repeated.
- [50], [54], [57], [58], [62], [69] and [72] were read as abstracts only. [9] and [66] were read as arXiv preprints, [32] and [65] as repository copies.
- The publisher copy of [72] refused the fetch. The published correction to [57] was not opened.
- Peak widths and areas are from raster figures; the Ge-II area ratio is a rough proxy.
- The check of Eq. 12 uses ambient Ge elastic constants as quoted in a secondary source [C-013]; their pressure dependence up to 3 GPa was not checked, and the factor of two would need a change far larger than is plausible (judgement).
- Novelty claims were not searched.
