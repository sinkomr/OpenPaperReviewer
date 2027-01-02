# Review of "Kinetics-Driven Selective Stoichiometric Shift and Structural Asymmetry in Bi4Te3 Nanostructures for Hybrid Quantum Architectures"

| | |
|---|---|
| Paper | arXiv:2603.24496v1 |
| Notices on the paper | none found (arXiv listing, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of Bi4Te3 films on Si(111), selective-area growth of nanostructures, and STEM imaging. The film growth study is the solid part: composition, roughness, XRD and pole figures show a stoichiometric, smooth, single-orientation film at the chosen conditions (B-03, A-05, A-07), and selective growth down to 50 nm is shown (C-01). The two results named in the title are not established. No figure relates composition to feature size, and the Te diffusion length of 15 ± 0.5 nm comes with no data (C-02 to C-05). The asymmetry of the van der Waals gaps is a 0.11 Å difference at about two standard uncertainties, in a structure whose accepted symmetry makes the two gaps equal; the paper's own line profile shows a larger, 0.5 Å, mismatch between bonds that should be equal (D-05). The main reason in both cases is that the data shown cannot separate the effect from nothing, or from artefact.

**In plain language.** The authors grew very thin crystals of a bismuth-tellurium compound and did this well. They say tiny structures of it come out with a slightly different recipe from large films, but the paper does not show the measurements that would demonstrate it. They also say two atomic spacings that should match are different, but the evidence is within the noise of the method.

## 2. What the paper establishes

- A growth window (Bi:Te 1:2, 4.8 nm/h, 300 °C) giving films of 57 % Bi with about 0.28 nm roughness by XRR and AFM (A-05, A-07; Figs. 3-6). The XRR density, 8.44 g/cm3, agrees with the crystallographic 8.45 g/cm3 (reviewer's calculation).
- Single-phase (000l) films (B-01) and no detectable rotational twins at 4.8 nm/h, with twinned films at 7 and 10 nm/h as positive controls (B-03).
- Above 300 °C, extra Bi appears as surface crystallites while film diffraction does not move (A-09).
- Selective growth of c-axis Bi4Te3 in trenches down to 50 nm (C-01, C-06).
- STEM shows a sharp Te-passivated interface and alternating QL and BL stacking (D-01, D-02).
- The topological classification cited from earlier work is reported there (E-01) [C-002].

## 3. Main problems

### 3.1 Critical

#### I-1: The selective stoichiometric shift and its diffusion explanation are not shown (C-02, C-03, C-04, C-05; supporting claims C-07, C-08 rated Major)

Section 4 states that TEM and XRD showed composition shifting with feature size, that fits gave L_D-Te = 15 ± 0.5 nm, and that reducing the Te flux restored stoichiometry. None of the inputs appears: no TEM thicknesses or compositions, no width series, no flux values, no fit. Figure S4, cited as support, stacks unlabelled (0009) profiles, with no widths, sample types, compositions or substrate reference peak. Figure S3 shows one width only, with the planar value of c.

The idea is physically reasonable. Unequal diffusion from the mask should change the arrival ratio, composition depending on pattern geometry is known in III-V growth [C-004], and the group's earlier paper noted the effect for Bi and Sb [C-001]. Calculation (long ribbons, L_D-Bi = 12 nm, L_D-Te = 15 nm, Eq. (1) for each element): Te:Bi arrival rises by 1.1, 2.7, 4.8 and 8.1 % at 500, 200, 100 and 50 nm. By Fig. 3b that is only about 0.4 points less Bi at 100 nm and 0.8 at 50 nm, or under about 0.07° on (0009). Quoting ±0.5 nm needs thickness or rate to about ±1.3 % at 50 nm. Data of this precision may exist, but must be shown. Assumption that matters most: that each element follows Eq. (1) independently; the paper does not say how it combined them. The earlier paper also says L_D-Te had been extracted from stoichiometric alloys, including Bi4Te3, in a 2022 thesis [C-001; the thesis, C-008, was not opened]. The present paper offers the value as its own analysis and shows no data for it.

Resolution: a width series grown at identical fluxes, with compositions, thicknesses, Si-referenced peak positions, planar controls, and the corrected series.

#### I-2: Intrinsic asymmetry of the two van der Waals gaps is not established (D-05, D-06)

Table 1 gives d_QB = 2.47 ± 0.04 and d_BQ = 2.36 ± 0.04 Å. The difference is 0.11 ± 0.06 Å (1.9σ, if the errors are independent; their meaning and the sample size are not given). Bi4Te3 is described in R-3m, which the paper's own Fig. 1 adopts; an inversion centre in the bilayer makes the two gaps equal. The coordinates listed by Nabok et al. give 2.40 Å for both [C-002], close to the mean of the paper's two values.

The profile in Fig. 9d allows a test. Inside a quintuple layer the two bonds to the central Te atom should be equal. Digitised over three periods they are 1.80 and 2.30 Å, and the pattern repeats. The gaps read from the same profile are 2.67 and 2.13 Å: they differ in the direction claimed, but by about five times Table 1's difference, and neither matches its values. An asymmetry that appears where none is expected, at the same size, means this profile cannot be used to claim one between the gaps. The resolution of the published image (0.15 Å per pixel) limits the numbers, not the conclusion that the spacings scatter by far more than 0.11 Å. If the structure did lack inversion symmetry, the inner bonds would not have to be equal; but the paper describes undistorted R-3m units and reports no such distortion.

![Fig. 9d with spacings read between intensity peaks](figures/fig9d_spacings.png)

*What to look at. The second and third spacings of each quintuple layer, on either side of the central Te (1.79-1.80 and 2.28-2.36 Å), against the expected symmetric pattern. From Fig. 9d of Jalil et al., arXiv:2603.24496v1; CC BY 4.0; cropped, with the reviewer's peak spacings added below.*

The argument that different lamellae agree (D-06) comes with no values, and would not remove a bias common to all.

Resolution: column fitting on many distortion-corrected images in two scan orientations, image simulation for tilt, and equal QL bonds as the control.

### 3.2 Major

#### I-3: Reproducibility is asserted, not shown (A-01)

No repeat growth at the optimum, number of films or run-to-run spread is reported. The narrower statement, that these conditions gave a stoichiometric, smooth, single-orientation film, stands.

#### I-4: Integration and device outlook go beyond this paper (E-03, E-04)

No superconducting device or transport is measured. The devices in Fig. 8 were metallised ex situ; in situ stencil lithography and junctions on selectively grown Bi4Te3 are earlier work [C-006, C-007]. "High-coherence" has no measurement, and nanoscale stoichiometry control rests on I-1.

## 4. Minor and cosmetic points

- A-02: Fig. 2d rates reach 5.2 nm/h, not "consistently below 5".
- A-03: the Bi4Te5 band is not wider in Fig. 2c than in 2a (both about 1 °C).
- A-04: Figs. 2a (raising Bi flux, T_Bi 492-505 °C) and 2c (lowering Te flux, T_Te 308-299 °C) show the same ten compositions, 42.6 to 44.65 %, with matching error bars. Independent RBS series with ±0.3-0.45 % bars would not be expected to coincide like this; the paper does not say one is replotted or assigned. Please check both panels against the spectra. Conclusions stand either way: Fig. 3b shows the Te-flux effect and Figs. 2b, 2d carry the rate argument.
- A-06: "Bi:Te ratio" is written the wrong way round.
- A-08: no diffraction data for growth above 15 nm/h (Cannot Evaluate).
- A-10: "most Bi-rich stable phase" holds only for the fluxes explored; bulk Bi2Te was prepared at 285 °C [C-003].
- A-11: a Si(111) step is 0.314 nm (from a = 0.5431 nm [C-005]), not 0.39 nm; check the AFM height or the assignment.
- A-12: rms values compare AFM scans of very different size, and cite panel 3e for 3g.
- B-02: Q_z in Fig. 6d gives c = 41.91 Å, not 41.89 ± 0.01 Å.
- B-04: the (0006) splitting rule has two examples without measured compositions.
- D-03: the unit cell is quoted as 4.90 (Å in text, nm in Fig. 9); the profile gives 4.23 nm, agreeing with XRD (4.19 nm).
- D-04: "strain-free" does not follow from an interface spacing; XRD's a = 4.45 Å is the better evidence.
- D-07: only d_BQ is clearly below the reference gaps.
- E-02: priority wording for the junctions cannot rest on the cited works.
- Rocking width is 63 arcsec in text and 62.2 in Fig. 6c.

## 6. References

Read in full (some as preprints): [29], [8], [11], [9], [45]. They support their use, [45] only in part for the priority wording. [29] states that L_D-Te could not be measured with Te in excess, gives L_D-Bi = 11.9 ± 0.2 nm, and says L_D-Te was extracted from stoichiometric alloys in a thesis [C-008] that was not opened. Other references were record-checked or treated as background.

## 7. Methods

Sound: RBS with visible fits, XRR consistent with density, pole-figure twin test with positive controls, XRR agreement with AFM. Gaps: no calibration of XRD peak position to composition, no data for the diffusion-length fit, no STEM calibration or statistics, undefined error bars, no repeat counts, no methods section, data only on request.

## 8. What would settle the open questions

Smallest set for the Critical findings, items 1 and 2.
1. Width series at fixed fluxes with composition, thickness, Si-referenced XRD and planar controls; then the Te-corrected series.
2. STEM column statistics in two scan orientations with the inner-QL control.
3. RBS spectra behind Figs. 2a and 2c.
4. Repeat growths at the optimum.
5. Labelled Fig. S4 and a peak-position calibration.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: reproducible growth of stoichiometric, twin-free, smooth films | established in part |
| B-03: twin-free at 4.8 nm/h | established |
| C-01: laterally confined nanostructures by SAE | established |
| C-02: feature-dependent stoichiometric deviation | not established |
| C-03: caused by unequal Bi and Te diffusion | not established |
| C-04: L_D-Te = 15 ± 0.5 nm | not established |
| C-05: Te compensation gives stoichiometric nanostructures | not established |
| D-05: intrinsic asymmetric vdW gaps | not established |
| E-03: scalable route to superconducting circuits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth recipe | 2 | Partially Supported | Major | Medium |
| A-02 | Te-reduction route rate | 1 | Partially Supported | Minor | High |
| A-03 | window width | 1 | Contradicted | Minor | High |
| A-04 | two RBS series share values | 2 | Unsupported | Minor | High |
| A-05 | 1:2 flux ratio | 1 | Supported | none | High |
| A-06 | direction of ratio wording | 1 | Partially Supported | Cosmetic | High |
| A-07 | optimum rate | 1 | Supported | none | High |
| A-08 | peaks above 15 nm/h | 1 | Cannot Evaluate | Minor | High |
| A-09 | film composition above 300 °C | 1 | Supported | none | Medium |
| A-10 | most Bi-rich phase | 2 | Partially Supported | Minor | Medium |
| A-11 | substrate step height | 1 | Contradicted | Minor | High |
| A-12 | roughness comparison | 1 | Partially Supported | Minor | High |
| B-01 | single phase film | 1 | Supported | none | High |
| B-02 | c from symmetric map | 1 | Partially Supported | Minor | High |
| B-03 | twin-free film | 2 | Supported | none | High |
| B-04 | (0006) splitting rule | 2 | Unsupported | Minor | Medium |
| C-01 | selective growth | 1 | Supported | none | High |
| C-02 | composition depends on width | 2 | Unsupported | Critical | High |
| C-03 | diffusion mechanism | 2 | Unsupported | Critical | High |
| C-04 | Te diffusion length | 2 | Unsupported | Critical | High |
| C-05 | flux compensation | 2 | Unsupported | Critical | High |
| C-06 | array keeps orientation | 1 | Supported | none | High |
| C-07 | (0009) peaks as evidence | 2 | Unsupported | Major | High |
| C-08 | TEM thickness and composition | 2 | Unsupported | Major | High |
| D-01 | sharp Te-passivated interface | 1 | Supported | none | High |
| D-02 | QL-BL alternation | 1 | Supported | none | High |
| D-03 | STEM unit-cell length | 1 | Contradicted | Minor | High |
| D-04 | strain-free inference | 2 | Unsupported | Minor | Medium |
| D-05 | gap asymmetry | 3 | Unsupported | Critical | High |
| D-06 | repeat lamellae argument | 2 | Unsupported | Major | High |
| D-07 | why hybrid gaps are smaller | 2 | Partially Supported | Minor | Medium |
| E-01 | topological classification | 1 | Supported | none | High |
| E-02 | earlier junction devices | 2 | Partially Supported | Minor | Medium |
| E-03 | route to superconducting circuits | 2 | Partially Supported | Major | High |
| E-04 | stoichiometry control and coherence | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jalil et al., Nanomaterials 13, 354 (2023) | full_text | confirmed |
| C-002 | Nabok et al., Phys. Rev. Materials 6, 034204 (2022) | full_text | confirmed |
| C-003 | Bos et al., Phys. Rev. B 75, 195203 (2007) | full_text | confirmed |
| C-004 | Shapiro et al., arXiv:1305.3581 (2013) | full_text | confirmed |
| C-005 | Mohr et al., CODATA 2022, arXiv:2409.03787 | full_text | confirmed |
| C-006 | Rosenbach et al., arXiv:2301.03968 (2023) | full_text | confirmed |
| C-007 | Kölzer et al., Nanomaterials 13, 293 (2023) | full_text | confirmed |
| C-008 | Jalil, thesis, RWTH Aachen (2022) | none | unverified |

## Appendix C: Limits of this review

- Values from figures were read from the embedded raster images; Fig. 9d spacings are limited by 0.15 Å pixels, and the underlying STEM data were not available.
- References [8], [9], [11] were read as arXiv preprints.
- The 2022 thesis (paper's ref. [14], C-008), which [29] gives for an earlier extraction of L_D-Te, was not opened: one web search found no open copy. Citation verification is therefore recorded as partial. No finding rests on it.
- Standard practice for STEM distance metrology (P-15) is the reviewer's unverified judgement.
- No search was made for earlier Bi4Te3 junction devices or prior reports of gap asymmetry. Yamana et al. (1979) was not opened.
- Most background references were not record-checked.
