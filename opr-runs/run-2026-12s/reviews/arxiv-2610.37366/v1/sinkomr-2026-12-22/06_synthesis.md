# Review of "Superconductivity and local stacking polymorphism in LaNiGa2 thin films"

| | |
|---|---|
| Paper | arXiv:2610.37366v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sputtered LaNiGa2 films on MgO that are (010)-oriented, twinned in plane and superconducting near 1 K, with a mostly Cmcm structure containing Cmmm regions. The orientation, the two in-plane variants, the zero-resistance transition and the existence of local stacking irregularity are supported. Two things are not yet shown: that the superconductivity belongs to the LaNiGa2 lattice (no composition, field dependence or bulk probe), and that the Cmmm-like contrast is a real Cmmm layer rather than shifted variants overlapping along the electron beam. The second is the most important, because it carries the title.

**In plain language.** The authors grew thin crystalline layers of a metal compound that conducts without resistance at very low temperature. That part is largely visible in their data. Their microscope pictures also suggest that some atomic layers are stacked differently, but the pictures flatten a thin slice into two dimensions, which can imitate such differences.

## 2. What the paper establishes

- A film with LaNiGa2 spacings, b axis out of plane (A-02, A-03), with two in-plane variants (A-04, A-06, A-07). XRD and cross-section agree.
- A thickness near 53 nm with sharp enough interfaces for fringes to 5° (A-08), and a smooth surface (A-10).
- A resistive transition to zero resistance near 0.96 K (B-01).
- Orientation variants at different depths (C-02), a Cmcm [100] region (C-03, confirmed here by a row-by-row check of La positions) and layer-scale changes in stacking contrast (C-05).
- Conventional XRD would struggle to separate the two structures (C-09).
- Literature statements on time-reversal symmetry breaking, gap structure, disorder, NQR and lattice parameters and symmetry-enforced degeneracies are supported (D-01, D-02, D-03, D-05, D-06, D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Cmmm regions are not separated from projection overlap (C-04, C-06, C-08)

The identification uses one image, about two layers, and a model overlay that covers much of the data; the text mentions simulated arrangements but no image simulation is shown. Cmcm and Cmmm differ by a (1/2, 0, 1/2) shift of alternate slabs [C-005], so shifted or rotated Cmcm variants stacked through the lamella can superpose into Cmmm-like motifs (reviewer inference). In this review's analysis of the published raster, the two central La rows of the boxed "Cmmm [001]" region lose more than half of their full-period contrast, as mixing would produce; local damage or scan distortion could also do this. The analysis uses the published figure, so it is a flag to check with raw data, not proof. The paper's hedged wording ("consistent with", p. 5; "Cmmm-like", pp. 2, 6, 8) does not address overlap. Resolution: multislice simulations of pure and overlapped models at the measured lamella thickness, repeated on more than one lamella.

#### I-2: "Predominantly Cmcm" is shown only for two small areas (C-07)

No number of areas, lamellae or layers is given, and no diffraction measure averages over the film. The statement holds for the areas imaged. Layer statistics or structure-sensitive diffraction would settle it.

#### I-3: Composition and origin of the superconductivity are untested (A-01, B-03)

No composition is reported. Tc is half the bulk value, and α-Ga, made of a growth constituent, superconducts near 1.08 K [C-013]. This does not show the transition is from Ga; it shows the alternative needs a test. Hc2(T) is the cheapest: bulk LaNiGa2 has µ0Hc2(0) near 0.11 T [C-002]. Composition, Jc and susceptibility complete it. The claim survives as: oriented LaNiGa2 films that show a resistive transition near 1 K.

## 4. Minor and cosmetic points

- A-09 (Contradicted): σ = 2.55 nm cannot produce the plotted XRR curve. With σ on one interface, the Névot–Croce factor at 2θ = 3° is exp(−14.8), so fringes would vanish; on both, reflectivity would fall about 10.6 decades from 1.55° to 3° against about 1.7 plotted. A value of 2.55 Å would fit; check the unit and state the model.
- A-05: MgO φ width not given.
- B-02: a small step at 1.1–1.3 K and a tail to about 0.6 K; width criterion unstated.
- B-04: ref. [11] (arXiv version) gives 0.025 K as a Tc suppression, not a width; no 0.15 K width found.
- C-01: images show only about 16–17 nm of the 53.5 nm film each.
- D-04: the 12.7 meV/atom value could not be checked (full text of ref. [6] not accessible).
- D-08: ref. [5] says the slab shift does change local Ga–Ni and Ga environments.
- Wording: text says TEM, captions say STEM. A one- or two-layer band is a stacking fault more than a "phase".
- A clarification (D-03): the two lattice-parameter sets are two fits of one powder pattern in ref. [5].
- A clarification: state the MgO reflection tilt in the φ scan (A-07).

## 6. References

Records of all 12 references match their DOIs. Ref. [5] supports the parameter and degeneracy statements, and the coordination statement only in part. Ref. [11] supports the disorder statement; the width range was not found in its preprint. Ref. [6] was read at abstract level only. Refs [9] and [10] were not read in full.

## 7. Methods

XRD for orientation and twinning, and the XRR thickness, are sound. Gaps: no composition; an XRR roughness inconsistent with the data; one zero-field ρ(T) curve; STEM without simulation, instrument or lamella details, or sampling statistics; no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Multislice simulation, including overlapped variants, against raw intensity profiles; second lamella (I-1).
2. Hc2(T), composition, susceptibility (I-3).
3. Layer statistics over many areas, or structure-sensitive diffraction (I-2).
4. XRR fit model and parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: (010) orientation | established |
| A-06: two in-plane variants | established |
| B-01: transition near 0.96 K with zero resistance | established |
| B-03: superconducting LaNiGa2 films | established in part |
| C-07: predominantly Cmcm | established in part |
| C-08: local polymorphism with Cmmm regions | established in part |
| C-09: hard to distinguish by XRD | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometry obtained | 2 | Unsupported | Major | High |
| A-02 | No secondary phases in the scan | 1 | Supported | none | High |
| A-03 | (010) out-of-plane orientation | 1 | Supported | none | High |
| A-04 | Fourfold phi scan and FWHM | 1 | Supported | none | Medium |
| A-05 | Width comparable to substrate | 1 | Unsupported | Minor | Medium |
| A-06 | Two in-plane variants | 2 | Supported | none | High |
| A-07 | Epitaxial relationship | 2 | Supported | none | Medium |
| A-08 | Uniform thickness, smooth interfaces | 1 | Supported | none | High |
| A-09 | Fitted thickness and roughness | 1 | Contradicted | Minor | High |
| A-10 | AFM roughness | 1 | Supported | none | Medium |
| B-01 | Zero-resistance transition at 0.96 K | 2 | Supported | none | High |
| B-02 | Single transition, width 0.25 K | 2 | Partially Supported | Minor | Medium |
| B-03 | Superconducting LaNiGa2 films | 2 | Partially Supported | Major | Medium |
| B-04 | Bulk transition widths | 1 | Unsupported | Minor | Medium |
| B-05 | A single step can hide a second transition | 1 | Supported | none | High |
| C-01 | Ordered structure throughout the film | 2 | Partially Supported | Minor | Medium |
| C-02 | Variants at different depths | 2 | Supported | none | Medium |
| C-03 | Lower region is Cmcm [100] | 2 | Supported | none | Medium |
| C-04 | Upper region consistent with Cmmm [001] | 2 | Partially Supported | Major | Medium |
| C-05 | Layer-scale stacking variations | 2 | Supported | none | Medium |
| C-06 | Model overlay supports identification | 2 | Partially Supported | Major | Medium |
| C-07 | Cmcm predominant | 2 | Partially Supported | Major | Medium |
| C-08 | Local polymorphism with Cmmm regions | 2 | Partially Supported | Major | Medium |
| C-09 | Hard to distinguish by conventional XRD | 1 | Supported | none | Medium |
| D-01 | muSR and TRSB | 1 | Supported | none | High |
| D-02 | Two-gap superconductivity | 1 | Supported | none | High |
| D-03 | Reported lattice parameters | 1 | Supported | none | Medium |
| D-04 | 12.7 meV/atom energy difference | 2 | Cannot Evaluate | Minor | Low |
| D-05 | Irradiation robustness | 1 | Supported | none | High |
| D-06 | NQR coherence peak | 1 | Supported | none | High |
| D-07 | Cmcm-only degeneracies | 1 | Supported | none | High |
| D-08 | No change in local coordination | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. D. Hillier et al., doi:10.1103/PhysRevLett.109.097001 | full_text | confirmed |
| C-002 | Z. F. Weng et al., doi:10.1103/PhysRevLett.117.027001 | full_text | confirmed |
| C-003 | S. Sundar et al., doi:10.1103/PhysRevB.109.104517 | full_text | confirmed |
| C-004 | S. K. Ghosh et al., doi:10.1103/PhysRevB.101.100506 | full_text | confirmed |
| C-005 | J. R. Badger et al., doi:10.1038/s42005-021-00771-5 | full_text | confirmed |
| C-006 | Y. Quan, doi:10.1103/PhysRevB.105.064517 | abstract | confirmed |
| C-007 | M. Staab et al., doi:10.1103/PhysRevB.110.165115 | full_text | confirmed |
| C-008 | H. Li et al., doi:10.1007/s11433-024-2559-x | full_text | confirmed |
| C-009 | Y. Li et al., doi:10.1103/cbbg-r8ns | metadata | unverified |
| C-010 | N. L. Zeng and W. H. Lee, doi:10.1103/PhysRevB.66.092503 | metadata | unverified |
| C-011 | S. Ghimire et al., doi:10.1103/PhysRevB.109.024515 | full_text | confirmed |
| C-012 | P. Sherpa et al., doi:10.1103/tsnb-1mxc | full_text | confirmed |
| C-013 | C. Fohn et al., arXiv:2409.05758 | full_text | confirmed |
| C-014 | L. G. Parratt, doi:10.1103/PhysRev.95.359 | abstract | confirmed |
| C-015 | L. Névot and P. Croce, doi:10.1051/rphysap:01980001503076100 | abstract | confirmed |
| C-016 | J. M. LeBeau et al., doi:10.1103/PhysRevLett.100.206101 | abstract | confirmed |

## Appendix C: Limits of this review

- The paper has no supplement and no raw data; image analysis used the figure raster.
- Ref. [6] read as abstract only; [9], [10] not read in full; outside sources read in full were read as arXiv versions.
- α-Ga critical field quoted in B-03 is recalled, not verified.
- The La-row analysis is a simple Fourier-phase check, not an image simulation.
