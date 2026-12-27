# Review of "Ferromagnetic resonance and magnetic anisotropy in YbMn6Sn6"

| | |
|---|---|
| Paper | arXiv:2609.28347v1 (with ancillary Supplement.pdf) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Numbers marked as this review's were computed from the stated parameters and from points digitized from the figures (reading uncertainty about ±1 GHz or ±3 kA/m; larger on steep parts of angle scans).

## 1. Summary

The paper reports ferromagnetic resonance (FMR) and magnetometry on YbMn6Sn6 crystals. That c is the hard axis is well established here. A two-fold response in the ab plane is seen at low field in two further crystals and in FMR. Its intrinsic size is much less secure. In the FMR crystal the in-plane hard axis is the disc normal, so most of the effect is shape, and the remainder cannot be separated from demagnetizing factors that cannot be checked because no dimensions are reported. That confound is the most important limitation. The abstract's attribution to growth-induced anisotropy is an untested candidate.

**In plain language.** The crystals magnetize more easily in some directions than others. The paper shows clearly which direction is hardest. It also finds that two directions within the crystal planes differ, but part or all of that difference may come from the shape of the samples. Why it happens has not been tested.

## 2. What the paper establishes

- c is the global hard axis at 250 K, by FMR and magnetometry (F-01, C-01).
- The crystals studied respond with two-fold symmetry in the ab plane at low field, in a second crystal and in a second growth batch (E-02, E-10, C-06).
- The free-energy model is correctly set up and reproduces the form of the angle and field dependence (B-02); the supplement gives the free energy explicitly, which made an independent check possible.
- The c-axis anisotropy constants from the two techniques agree to about 7% (E-08) and are of the same order as for MgMn6Sn6 (E-09).
- No magnetic order on Yb has been established in the cited work (A-02); Ref. [19] raises the possibility near 30 K.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: In-plane anisotropy is confounded with sample shape (F-02, C-08, E-05, F-04)

For the FMR crystal, h.a. is the disc normal. Of the modelled 0.29 T in-plane field, 0.21 T is shape. The paper gives that shape field as (0.206 ± 0.012) T but not the dimensions or the origin of the uncertainty, and says the sample deviates from an ellipsoid. The remaining crystalline term Ku2 = 15 kJ/m³ is degenerate with the demagnetizing factors: about 0.75, 0.09 and 0.15 (h.a., e.a., c) in place of 0.62, 0.15 and 0.21 give the same frequencies without it (this review). For the second crystal, the claim that shape cannot explain the effect needs Nxx ≈ Nyy; its magnetization supports the mean in-plane factor but cannot test the difference. No factors are given for the third. Sample shape, mounting strain and artefacts are therefore not excluded as sources of broken sixfold symmetry. Reported dimensions, a prism calculation and a crystal cut with c normal to a circular disc would settle it.

#### I-2: The magnetometry confirms a low-field response, not its origin (F-03)

The two-fold signal at 0.1 T (24 kA/m amplitude in crystal 2; about 16 kA/m peak to peak in crystal 3) is clear, but it becomes evidence of anisotropy only once shape is excluded (I-1). Crystal 2 also has a nearly field-independent 360° term of about 11 kA/m at 0.3-0.9 T, which a two-fold anisotropy cannot produce, and a 180° term of 5 kA/m at 0.9 T where Ku2 = 7.2 kJ/m³ predicts below 0.1 kA/m (this review). No rotator control or extraction method is given, and the three constants (7.2, 12.6, 15 kJ/m³) differ by a factor of two.

#### I-3: Growth-induced origin is only a candidate (F-05)

The abstract says the two-fold anisotropy "is attributed to growth induced anisotropy". No structural, compositional or growth-dependence measurement is presented. Page 3 says only that it "might be caused by strain in the crystal or a growth induced anisotropy" and that further work is needed. The abstract should say the same. This is rated Major rather than Critical because the body states the narrower position and no other finding depends on it.

## 4. Minor and cosmetic points

- C-02, C-04: the model misses the data by up to about 14 GHz near c in the h.a.-c scan (acknowledged at H∥c, but it spans tens of degrees; more than 45° from c the rms is about 2 GHz) and by up to about 6 GHz in the e.a.-c scan, whose plotted curve also carries an unstated angle offset of about 4°.
- D-03, D-04: field sweeps differ from the plotted lines by up to about 4 GHz, so "excellent" is too strong. An in-plane field above the shape value is favoured, but 0.28 T is not determined: point-by-point solutions run from about 0.23 to 0.47 T and a joint fit gives 0.34 T. Parameters were varied by hand, without uncertainties.
- B-04: Eq. (4) of the supplement, as printed, does not give the plotted line; the demagnetization sign appears wrong and units are mixed.
- D-05: α = 0.113 ± 0.002 assumes no inhomogeneous width; with a free offset this review gets 0.066 ± 0.015. Half or full width is not stated.
- D-06, D-07: the comparison with "other magnetic metals" and the cause of the linewidth oscillation are asserted only.
- C-03, D-01, D-02: offsets of a few GHz; an unstated field tilt near H∥c.
- B-03, E-04, E-07: missing dimensions, extraction methods and uncertainties; the text and figures disagree on whether 0.15 belongs to c or e.a.
- E-03, E-06: residual high-field variation; cause of the factor 2.1 discrepancy untested.
- F-07: the c axis, not the whole orientation, is determined.
- F-08: repository content could not be opened here.
- C-07 (cosmetic): "threefold" where sixfold or hexagonal is meant. Also "cristallographic", "symmteric", "ure. 4 c)", "ACKNOWLDEGEMENTS", and a "[url]" placeholder in Ref. [37].

## 6. References

Ref. [33] supports its uses [C-004]. Ref. [19] supports the Curie temperature but also reports possible Yb order [C-001]. Ref. [20] supports nonmagnetic Yb [C-002]; its abstract does not settle the anisotropy wording. Ref. [30] states that Yb does not order, for Fe-substituted alloys [C-012]. Refs. [8] and [29] could not be read. No retraction was returned for the references checked.

## 7. Methods

Sound: derivative-divide background removal by a published method, explicit free energy, replication across batches. Gaps: demagnetizing factors, hand-tuned parameters, linewidth analysis, rotator controls, no crystal measured by both techniques.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Measured dimensions and prism-formula factors for all three crystals (I-1, I-2).
2. FMR or torque on a circular disc with c normal, rotated in plane, ideally remounted at several angles (I-1).
3. Re-centred magnetometer rotations with a reference sample, and the extraction method (I-2).
4. A growth or annealing series, or diffraction showing a lattice distortion; otherwise state that the origin is unknown (I-3).
5. Global FMR fit with field angle free, residuals and parameter correlations.
6. Linewidth fit with offset and defined width.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: c is the global hard axis | established |
| F-02: pronounced two-fold in-plane anisotropy | established in part |
| F-03: independently confirmed by magnetometry | established in part |
| F-04: breaks sixfold symmetry in the magnetic response | established in part |
| F-05: growth-induced origin | established in part (as an untested candidate only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Curie temperature | 1 | Supported | none | High |
| A-02 | No Yb order | 1 | Supported | none | Medium |
| A-03 | Prior c-axis hard | 1 | Supported | none | Medium |
| A-04 | MgMn6Sn6 FMR | 1 | Supported | none | High |
| B-01 | Temperature choice | 1 | Supported | none | High |
| B-02 | Resonance formula | 1 | Supported | none | High |
| B-03 | Demagnetizing factors | 2 | Cannot Evaluate | Minor | High |
| B-04 | Linewidth fit formula | 1 | Partially Supported | Minor | Medium |
| C-01 | c is hard | 1 | Supported | none | High |
| C-02 | Agreement in h.a.-c plane | 2 | Partially Supported | Minor | Medium |
| C-03 | Agreement in ab rotation | 2 | Partially Supported | Minor | Medium |
| C-04 | Agreement in e.a.-c plane | 2 | Partially Supported | Minor | Medium |
| C-05 | Reduced intensity | 1 | Supported | none | Medium |
| C-06 | Three principal directions | 2 | Supported | none | High |
| C-07 | Threefold symmetry | 1 | Partially Supported | Cosmetic | High |
| C-08 | Crystalline in-plane term required | 2 | Unsupported | Major | Medium |
| D-01 | H along e.a. | 1 | Partially Supported | Minor | Medium |
| D-02 | H along c | 1 | Partially Supported | Minor | Medium |
| D-03 | Anisotropy field 0.28 T | 2 | Partially Supported | Minor | Medium |
| D-04 | Consistent description | 2 | Partially Supported | Minor | Medium |
| D-05 | Gilbert damping | 2 | Partially Supported | Minor | Medium |
| D-06 | Damping similar to other metals | 2 | Unsupported | Minor | Medium |
| D-07 | Wavy linewidth from setup | 1 | Unsupported | Minor | Medium |
| E-01 | Saturation fields | 1 | Supported | none | High |
| E-02 | Low-field 180° period | 1 | Supported | none | High |
| E-03 | Weaker at high field | 1 | Partially Supported | Minor | High |
| E-04 | Ku2 = 7.2 kJ/m³ | 2 | Partially Supported | Minor | Medium |
| E-05 | Shape cannot explain | 2 | Partially Supported | Major | Medium |
| E-06 | Discrepancy from crystal variation | 2 | Unsupported | Minor | Medium |
| E-07 | c-axis constant | 2 | Partially Supported | Minor | Medium |
| E-08 | Agreement with FMR Ku | 1 | Supported | none | Medium |
| E-09 | Comparable to MgMn6Sn6 | 1 | Supported | none | High |
| E-10 | Third crystal | 2 | Supported | none | Medium |
| F-01 | c is global hard axis | 1 | Supported | none | High |
| F-02 | Pronounced two-fold in plane | 2 | Partially Supported | Major | High |
| F-03 | Confirmed by magnetometry | 2 | Partially Supported | Major | Medium |
| F-04 | Broken sixfold symmetry | 2 | Partially Supported | Major | Medium |
| F-05 | Growth-induced origin | 2 | Partially Supported | Major | Medium |
| F-06 | Previously unreported | 2 | Supported | none | Low |
| F-07 | Orientation determination | 1 | Partially Supported | Minor | High |
| F-08 | Data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jiang et al. 2024 (Ref. 19) | abstract | confirmed |
| C-002 | Li et al. 2024 (Ref. 20) | abstract | confirmed |
| C-003 | Xia and Bobev 2006 (Ref. 32) | abstract | confirmed |
| C-004 | Pal et al. (Ref. 33) | full_text | confirmed |
| C-005 | Schoen et al., arXiv:1512.03610 | full_text | confirmed |
| C-006 | Osborn 1945 | abstract | confirmed |
| C-007 | Aharoni 1998 | abstract | confirmed |
| C-008 | Kalarickal et al. 2006 | abstract | confirmed |
| C-009 | Maier-Flaig et al. 2018 (Ref. 34) | abstract | confirmed |
| C-010 | Lv et al. 2023 (Ref. 8) | metadata | unverified |
| C-011 | Eichenberger et al. 2017 (Ref. 29) | metadata | unverified |
| C-012 | Magnette et al. 2018 (Ref. 30) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. [8] and [29] were not read (Ref. [30] by abstract only); other background references were checked for record only. The reading list was not completed for these, so verification is partial.
- The Zenodo dataset could not be reached; all numerical comparisons rest on digitized figures, with overlapping symbols partly hidden under the model line.
- Crystal dimensions, raw spectra and magnetometer settings are not available.
- The arXiv page showed no notice; publisher notices on the paper do not apply (preprint).
