# Review of "Giant Cavity-Enhanced Second Harmonic Generation in the Chiral van der Waals Semiconductor AgCrP2Se6 at Room Temperature"

| | |
|---|---|
| Paper | arXiv:2612.00244, v1 |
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

The paper reports strong second-harmonic generation (SHG) from AgCrP2Se6, up to 115 times a GaAs reference in a 12 nm flake, a bulk susceptibility of 460 ± 60 pm/V, a surface effect confined mainly below 10 nm, and first-principles support. The thickness data and their explanation by optical interference hold up well; a rebuild of the model in this review reproduces them. The quantitative and interpretive statements around them are weaker than written. The thick-flake fit requires about a third more than the bulk susceptibility; the calculated bulk value is about twice the measured one and the panels of Fig. 4 disagree; and the 3R-MoS2 benchmark is a d coefficient at another wavelength. No headline claim fails outright.

**In plain language.** Very thin flakes of this crystal turn red light into blue light strongly, mostly because light bounces inside the flake and builds up. That part is well shown. The exact strength of the material, how much its surfaces matter, and why the thinnest flakes are weaker are less certain than the paper says.

## 2. What the paper establishes

- The bulk polar patterns have the symmetry expected for point group D3, and the bulk intensity is a few times that of GaAs (A-01, A-02).
- Flakes show SHG up to 115 times the GaAs reference at 12.1 nm, varying by about two orders of magnitude with thickness (B-01, B-02).
- A single susceptibility with linear interference on 108 nm SiO2/Si accounts for the oscillation from about 12 to 307 nm (B-03, B-06, B-07, B-08). The Green's-function model reduces correctly to the semi-infinite formula. This is the strongest part of the paper.
- A surface term improves the match below 10 nm, and a dead top layer does about as well (C-01, C-02). For the stated surface depth of about 2 nm it matters mainly below 10 nm (C-04); just above 10 nm it is still tens of percent (C-03, section 4).
- Calculated values exceed calculated GaAs at 3.1 eV (D-02).
- No earlier SHG study of the compound was found (F-03). Treating interference and surfaces together is a sound recommendation (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The susceptibility is less certain than 460 ± 60 pm/V (A-03, B-04)

**Established from the paper.** Flakes of 10 nm and above need χ = 0.99 χGaAs = 614 pm/V (Fig. 2 caption). The body text quotes the all-flake fit, 527 pm/V, as 15% above bulk. The surface fits give 589 and 657 pm/V.

**Calculation (this review).** With film indices fitted to the paper's curve (section 7), the model gives the paper's Eq. 1 factor (4.78 against 4.76). It then predicts a bulk ratio of 2.63 for 460 pm/V but 4.7 for 614 pm/V, against 2.6 ± 0.4 measured. The paper's own Eq. 1 gives the same: (4.76 ± 0.9) × 0.99² = 4.7 ± 0.9. So bulk crystals and flakes do not agree. The paper attributes the gap to flatter exfoliated surfaces without a measurement (B-05, minor).

**Error budget.** The ±60 does not include the uncertainty of the GaAs value. A later paper quotes it as d36 = 310 ± 50 pm/V [C-003], about 16% (original read as abstract only [C-002]). Adding 16% to the paper's 12% in quadrature gives about ±95 pm/V.

**What would resolve it.** Bulk and thick flakes measured with the same objective and power, tabulated n and k, and the reference uncertainty carried through.

#### I-2: The calculations do not corroborate the measured value, and Fig. 4 is not self-consistent (D-03, D-05, D-06, D-07)

- The calculated bulk |χxxx| at 3.1 eV is about 900 pm/V (Fig. 4e), about twice the measured 460 (D-03).
- Sheet values in Fig. 4c divided by the labelled thickness fall from about 1650 pm/V at 2.0 nm to 1000 pm/V at 9.8 nm. Fig. 4e plots about 1500 pm/V for the thick slabs, which requires an unstated effective thickness near 6.5 nm. Fig. 4d also differs from Fig. 4c (0.235 against 0.33 for the 2.0 nm to 9.8 nm ratio) (D-06).
- As plotted in Fig. 4e, the excess over bulk grows with thickness. Two independent surfaces (Eq. 9) give a constant excess sheet response.
- Relaxation lowers the peak response by 14% at 2.0 nm and 20% at 9.8 nm, so it is not a surface term, and it cannot be a source of the enhancement (D-05).
- Idealised slabs with these problems cannot rule out a reduced surface susceptibility (D-07).

What stands: the thinnest slabs respond more strongly per unit thickness than periodic bulk.

![Panels c, d and e of the paper's Fig. 4](figures/fig4_cde.png)

*What to look at: the 9.8 nm curve (red) in panel c at 3.1 eV is near 1.0 × 10⁷ pm²/V, while panel e puts the same slab near 1.5 × 10³ pm/V. From Fig. 4 of Mitchell et al., arXiv:2612.00244v1; cropped to panels c–e.*

**What would resolve it.** The effective thickness of every slab, tabulated sheet susceptibilities, magnetic state, corrections and convergence tests.

#### I-3: Surface damage is not shown to be the most likely cause (E-01, E-02, E-03)

- "No significant correlation" has no statistic and rests on seven flakes below 10 nm, too few to exclude a cause. The two most suppressed flakes have the two largest C3-breaking values below 10 nm. A stacking change that keeps the threefold axis would not show in that test (E-01).
- Optical contrast falls below the calculation in thin flakes in red and green, but as much or more at several thicknesses above 10 nm (E-02).
- The scatter between flakes of similar thickness (78 against 22 at 6.6 and 7.3 nm) does point to a sample-dependent factor, but not to damage in particular.
- No measurement of oxidation, damage or time dependence is reported. A 1.75 nm dead layer is compatible with the data, as is an intrinsic surface term (E-03).

**What would resolve it.** Thin flakes prepared and measured under inert gas or hBN encapsulation, compared with air-exposed ones.

#### I-4: The 3R-MoS2 benchmark and the ranking (F-01, F-02)

The paper compares 460 pm/V with "3R-MoS2 (500 pm/V at above-gap excitation [42])". The abstract of [42] reports |d21| = 500 ± 200 pm/V at 1064 nm [C-001]. In the usual convention χ = 2d (compare d36 = 310 pm/V [C-003] with the paper's χ = 620 pm/V for GaAs), about 1000 pm/V. Only the abstract was read. The ranking of AgCrP2Se6 among bulk van der Waals materials is therefore not demonstrated, although its value is large.

**What would resolve it.** A table of values at 800 nm in one convention.

## 4. Minor and cosmetic points

- A-04: the χxyz result rests on supplementary material that was not posted.
- A-05: the power exponent is 1.77 with no uncertainty, and no detected spectrum is shown.
- B-05: the surface-quality explanation is untested.
- C-03: at a fixed bulk value the surface term, with the paper's parameters, multiplies the intensity by 0.57 at 10 nm, 0.71 at 15 nm and 0.79 at 20 nm (rebuild, this review). Refitting χbulk from 0.99 to 1.06 χGaAs absorbs much of this, as the paper says, leaving 35%, 19% and 9%.
- B-09 (cosmetic): 9.7 nm is 1/|Δk̃|; the usual coherence length π/Δk is about 30 nm.
- C-05: the earlier InSe and 3R-MoS2 data are not refitted.
- D-01: the 0.74 eV earlier calculation could not be checked against [41].
- D-04: calculated |χ| falls to zero at zero frequency, without comment.
- The Fig. 4 caption says panel (c) shows bulk and GaAs; it shows slabs only.
- Fig. 1b has no radial scale. The number of flakes and the meaning of the error bars are not stated.
- Reference [14] has no authors, journal or year.

## 6. References

[39] supports its use. [40] supports in part. [31], [41] (for the 0.74 eV gap) and [43] could not be judged from what was opened. [42] does not support the sentence it is cited for.

## 7. Methods

**Sound.** Same-session GaAs reference; correct reflection formula; an interference model that reproduces the data.

**Gaps.** Reference uncertainty and indices not carried or shown; no spectrum of the detected light; surface fits without uncertainties; no statistics on the controls; DFT settings incomplete; no SI, data or code.

**How the model was rebuilt (this review).** Normal incidence, film on 108 nm SiO2 on Si; emitted field from reciprocity; Si and GaAs indices from recalled literature values (3.694 + 0.0065i and 5.57 + 0.387i for Si; 3.679 + 0.087i and 4.373 + 2.146i for GaAs; SiO2 1.453 and 1.470); film indices fitted to six points of the solid curve in Fig. 2a and to the factor 4.76: 3.513 + 0.387i (800 nm) and 3.103 + 1.137i (400 nm). These indices are not the paper's measured ones, which are not available. Agreement of the rebuild with the curve and with the 5.4 and 5% figures is the check on it.

## 8. What would settle the open questions

1. Tabulated n and k, bulk and flake measurements under matched optics, and the reference uncertainty (I-1).
2. DFT effective thicknesses, tables and settings (I-2).
3. Protected against air-exposed thin flakes (I-3).
4. A like-for-like comparison table (I-4).
5. Surface-model residuals against d_surf and thickness (C-03, C-04), which would also show how far the 10 nm boundary depends on the assumed 2 nm depth.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 115 × GaAs at 12 nm | established |
| A-03: χxxx = 460 ± 60 pm/V | established in part |
| F-01: among the strongest | established in part |
| B-06: variation mainly from interference | established |
| C-01: surface term improves thin-flake fit | established |
| C-04: surface signature mainly below 10 nm | established |
| D-03: DFT corroborates the value | established in part |
| D-06: surfaces enhance χ in 2–10 nm slabs | established in part |
| E-03: damage most likely | established in part |
| F-04: treat cavity and surface together | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | six-lobed pattern | 1 | Supported | none | High |
| A-02 | bulk intensity ratio 2.6 ± 0.4 | 1 | Supported | none | Medium |
| A-03 | χxxx = 460 ± 60 pm/V | 2 | Partially Supported | Major | High |
| A-04 | χxyz/χxxx | 1 | Cannot Evaluate | Minor | High |
| A-05 | no saturation up to 3 mW | 1 | Partially Supported | Minor | Medium |
| B-01 | 115 × GaAs at 12.1 nm | 2 | Supported | none | High |
| B-02 | two orders of magnitude, peaks at 12 and 120 nm | 1 | Supported | none | High |
| B-03 | peak positions from the model without adjustment | 1 | Supported | none | Medium |
| B-04 | fitted χ = 527 pm/V, 15% above bulk | 1 | Partially Supported | Major | High |
| B-05 | the excess comes from flatter exfoliated surfaces | 2 | Unsupported | Minor | High |
| B-06 | variation is primarily interference | 2 | Supported | none | High |
| B-07 | 5.4-fold field enhancement at 11 nm | 1 | Supported | none | High |
| B-08 | bulk in-phase fraction 5.2% | 1 | Supported | none | High |
| B-09 | coherence length 9.7 nm | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | a reduced surface term matches the thin flakes better | 2 | Supported | none | Medium |
| C-02 | the dead-layer model fits as well | 1 | Supported | none | Medium |
| C-03 | minimal impact above 10 nm | 2 | Partially Supported | Minor | High |
| C-04 | surface signature is primarily below 10 nm | 2 | Supported | none | Medium |
| C-05 | earlier surface-bulk models omitted interference | 2 | Partially Supported | Minor | Medium |
| D-01 | 0.74 eV gap consistent with earlier theory | 1 | Cannot Evaluate | Minor | Low |
| D-02 | calculated values exceed calculated GaAs at 3.1 eV | 1 | Supported | none | High |
| D-03 | DFT corroborates the measured χxxx | 2 | Partially Supported | Major | High |
| D-04 | robust over a wide range including below the gap | 2 | Partially Supported | Minor | Medium |
| D-05 | relaxation gives a small surface SHG | 2 | Unsupported | Major | Medium |
| D-06 | 2–10 nm slabs have higher volumetric susceptibility than bulk | 2 | Partially Supported | Major | Medium |
| D-07 | an intrinsically reduced surface susceptibility is ruled out | 2 | Unsupported | Major | High |
| E-01 | no significant correlation with three controls | 2 | Partially Supported | Major | Medium |
| E-02 | slight optical-contrast suppression below 10 nm | 2 | Partially Supported | Major | Medium |
| E-03 | most likely a damaged top surface | 2 | Partially Supported | Major | Medium |
| F-01 | among the strongest bulk vdW nonlinear semiconductors | 2 | Partially Supported | Major | Medium |
| F-02 | comparable to 3R-MoS2 at 500 pm/V | 2 | Contradicted | Major | Medium |
| F-03 | properties unexplored | 1 | Supported | none | Medium |
| F-04 | cavity and surface must be considered together | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. A. Wagoner, P. D. Persans, E. A. Van Wagenen, G. M. Korenowski, Second-harmonic generation in molybdenum disulfide, J. Opt. Soc. Am. B 15, 1017 (1998) | abstract | confirmed |
| C-002 | S. Bergfeld, W. Daum, Second-Harmonic Generation in GaAs: Experiment versus Theoretical Predictions of χxyz, Phys. Rev. Lett. 90, 036801 (2003) | abstract | confirmed |
| C-003 | R. Zu, B. Wang, J. He, J.-J. Wang, L. Weber, L.-Q. Chen, V. Gopalan, ♯SHAARP: An Open-Source Package for Analytical and Numerical Modeling of Optical Second Harmonic Generation in Anisotropic Crystals (2022) | full_text | confirmed |
| C-004 | M. A. Susner et al., Structural, Magnetic, and Optical Properties of the van der Waals Antiferromagnet AgCrP2Se6, J. Phys. Chem. C 128, 4265 (2024) | abstract | confirmed |
| C-005 | S. Deckoff-Jones et al., Observing the interplay between surface and bulk optical nonlinearities in thin van der Waals crystals, Sci. Rep. 6, 22620 (2016) | full_text | confirmed |
| C-006 | J. Shi et al., 3R MoS2 with Broken Inversion Symmetry: A Promising Ultrathin Nonlinear Optical Device, Adv. Mater. 29, 1701486 (2017) | abstract | confirmed |
| C-007 | Y. Tang, K. C. Mandal, J. A. McGuire, C. W. Lai, Layer- and frequency-dependent second harmonic generation in reflection from GaSe atomic crystals, Phys. Rev. B 94, 125302 (2016) | full_text | confirmed |
| C-008 | R. S. Rao et al., Chiral Phonons and Anomalous Excitation-Energy-Dependent Raman Intensities in Layered AgCrP2Se6, ACS Nano (2025) | abstract | confirmed |
| C-009 | N. Bloembergen, P. S. Pershan, Light Waves at the Boundary of Nonlinear Media, Phys. Rev. 128, 606 (1962) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information is referred to but not posted: refractive indices, derivations, χxyz data, controls methodology.
- [41], [42], [43], [31] read as abstracts only. The tensor convention used in [42] is not stated in its abstract. The repository copy of [43] is blocked by the network settings.
- Plot values were read from rendered figures (about ±5% in position, ±15% on log axes).
- The optical rebuild uses fitted film indices and recalled substrate and GaAs indices, which were not verified against a source.
- Convention statements (χ = 2d, static limit of χ(2) in D3, the usual definition of coherence length) are textbook knowledge not tied to an opened source.
- No survey of bulk χ(2) values at 800 nm was compiled.
