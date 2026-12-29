# Review of "Spatial resolution and point spread function of high-resolution scanning SQUID microscopy probes"

| | |
|---|---|
| Paper | arXiv:2607.17414v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper simulates the response of a SQUID-on-lever (SOL) probe to point dipoles, deconvolves that response into a point spread function (PSF), and compares simulations with a flux map of one skyrmion. The simulation is sound: the review's own London calculation reproduces the paper's flux per dipole, its PSF peak values (0.59 and about 0.3) and, approximately, its widths. The main limits are that the deconvolved map, convolved with the skyrmion field, recovers the direct simulation only to 22 % in peak, and that the experiment tests the forward simulation rather than the extracted PSF. No finding is Critical.

**In plain language.** The authors compute how sharply a very small magnetic sensor can see, and an independent estimate agrees. Their method of reconstructing the full blur pattern loses some signal, and the one experiment shown supports the underlying simulation more than the pattern itself.

## 2. What the paper establishes

- Coupling a dipole to the probe through the field of a circulating supercurrent is an established method (A-01, A-02); the response kernel is a property of the probe, linear in the source, with integral equal to the effective area (A-05, A-06, C-03).
- The quoted flux per Bohr magneton and PSF peak are what a London calculation with a 50 nm film gives (A-04, A-09).
- For the 50 nm model, the deconvolved width is stable with height up to about 100 nm, weakly affected by 10° tilt and λ_L, and anisotropic (C-01, C-02, C-06, C-08, C-09).
- Flux profiles broaden with height, smaller holes give narrower signals, and the two-dipole criteria of Fig. 3 are correctly evaluated (B-03, B-04, B-05).
- The effective diameter of the digitised device agrees with the measured one (C-07, D-03). A skyrmion flux feature is measured and the coupling-factor simulation matches it to about 10 % on one cut (D-01, D-08, E-01).
- The model of the measured device has PSF widths of about 60-70 nm, and resolution below 100 nm is supported together with the earlier probe paper (D-04, E-04, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The extracted PSF does not fully reproduce the model it comes from (A-08, D-06)

Convolving the PSF with the skyrmion field and summing coupling factors are two evaluations of one linear model. In Fig. 7(j) they give 1.89 and 2.43 mΦ0, with widths of 135 and 158 nm. The paper says so and attributes it to low-frequency components lost in the extraction, but still calls the PSF validated, and the abstract calls it a full description of sensitivity and resolution. The review's own kernel, taken directly from a London solution and averaged over the film thickness, gives 2.34 mΦ0, which points to the deconvolution. The widths themselves look sound.

![Line cuts of measured, directly simulated and PSF-convolved skyrmion flux](figures/fig7j.png)

*The blue curve (PSF convolved with the field) should coincide with the green one (direct simulation). From Fig. 7(j) of Ullmann et al., arXiv:2607.17414v1; cropped.*

What would resolve it: take the PSF from the stream function of the existing 3D-MLSI solution, averaged over the film thickness [C-004, C-005], or show that the deconvolution converges to it.

#### I-2: The skyrmion data test the forward simulation, not the extracted PSF (E-02)

The coupling-factor simulation agrees with the measurement to about 9 % in peak and width, within what the height uncertainty of ±10 nm allows. The prediction made with the PSF itself is 29 % low in peak. No probe width or resolution is extracted from the data, and no alternative widths are compared. In the review's rough convolutions the signal height changes strongly with the kernel's size, so the data could bound it. The narrower statement that stands: the measurement is consistent with the forward model from which the PSF follows.

## 4. Minor and cosmetic points

- Eq. 4 has Φ and B_z exchanged; as printed it converges to the inverse of the PSF (A-07).
- The DMI constant is printed as 0.89 µJ/m²; the 62 nm helix period requires about 89 µJ/m² (D-02).
- The colour bar of Fig. 5(d)-(f) reads fT; a Bohr magneton at 50 nm gives 14.8 nT (C-04, cosmetic).
- Fig. 2(a) draws junctions about 39 nm wide; the caption says 50 nm (C-11).
- Saturation "close to d_SQ" does not hold for small holes, which are limited by other lengths (B-02).
- "Such measures begin to fail" is not demonstrated (B-01); the single-dipole plateau alone does not show the width is complete (C-05).
- Sheet-number convergence is asserted (A-03); the third-cut origin of the anisotropy is not isolated (D-05); the low-frequency and missing-reference explanations are untested (D-07, D-09).
- "Far below 70 nm" overstates widths of 63 and 58 nm (D-10).
- PSF width as a resolution measure is not new (E-03); film removal as the best improvement is untested (E-07); "highest resolution to date" has no comparison (E-08).
- λ_L is 100 nm in the text and 108 nm in Fig. 8; by Fig. 9 this does not matter for widths.
- The paper should say that h is measured to the sample-facing side of the film (C-10).

## 6. References

[11] supports its use. [30] supports the device, effective diameter and sub-100 nm resolution; its preprint shows skyrmion data at 35 nm, not the 50 nm map, and claims no record resolution. [39] supports the Amperian-loop method and the solver agreement; the stated time saving was not found in the preprint. All three were read as arXiv v1 only. The reference list omits the Clem and Brandt result, which relates the response to the stream function without deconvolution.

## 7. Methods

Sound: the use of reciprocity with London current densities, the λ_L sweep, the two-way check of effective diameter, and the flux scale on the review's check. Gaps: no known-answer test of the deconvolution; no sheet or mesh convergence data; iteration count, initial estimate and measured-data processing are not stated; one measured feature with free offsets; data only on request.

## 8. What would settle the open questions

1. Average the stream function of the existing 3D-MLSI runs over the film thickness and convolve it with B_sim: it should equal Φ_sim. (Settles I-1.)
2. Fit the measured map with predictions for several probe widths and heights, on several skyrmions, with residual maps. (Settles I-2.)
3. State iteration count, ω, padding, the sheet positions relative to h and the mesh; correct Eq. 4 and the units.
4. Deposit geometry, maps and scripts.

Items 1 and 2 are the smallest set for the Major findings; there are no Critical ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: mathematical, full description of the SOL PSF | established in part |
| C-01: PSF width invariant with height | established |
| C-02: PSF width is an intrinsic metric | established |
| D-04: PSF widths 63 and 58 nm verify earlier claims | established |
| D-08: coupling-factor simulation matches the measurement | established |
| E-01: excellent agreement with simulations | established |
| E-02: experiment confirms PSF and resolution | established in part |
| E-04: resolution well below 100 nm | established |
| E-05: PSF below 70 x 60 nm | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Amperian-loop reciprocity | 1 | Supported |  | High |
| A-02 | London matches Ginzburg-Landau | 1 | Supported |  | Medium |
| A-03 | Sheet-number convergence | 1 | Unsupported | Minor | High |
| A-04 | Absolute flux per Bohr magneton | 1 | Supported |  | High |
| A-05 | PSF independent of sample distance | 1 | Supported |  | High |
| A-06 | PSF integral is the effective area | 1 | Supported |  | High |
| A-07 | Landweber update rule | 1 | Contradicted | Minor | High |
| A-08 | A full description of sensitivity and resolution | 2 | Partially Supported | Major | Medium |
| A-09 | PSF maximum of 0.59 | 2 | Supported |  | High |
| B-01 | Optical criteria fail in the near field | 1 | Partially Supported | Minor | Medium |
| B-02 | Resolution saturates at a limit set by the hole size | 2 | Partially Supported | Minor | High |
| B-03 | Smaller holes give narrower signals | 1 | Supported |  | High |
| B-04 | Two-dipole criteria of Fig. 3 | 1 | Supported |  | High |
| B-05 | Flux profiles broaden with height | 1 | Supported |  | High |
| C-01 | PSF width invariant up to 100 nm | 2 | Supported |  | Medium |
| C-02 | PSF width is an intrinsic metric | 2 | Supported |  | Medium |
| C-03 | Same PSF for three dipole orientations | 1 | Supported |  | High |
| C-04 | Dipole field units in Fig. 5 | 1 | Contradicted | Cosmetic | High |
| C-05 | One dipole carries enough frequencies | 2 | Partially Supported | Minor | Medium |
| C-06 | Tilt has little effect | 1 | Supported |  | High |
| C-07 | Effective diameter from the PSF integral | 1 | Supported |  | Medium |
| C-08 | Width insensitive to λ_L | 1 | Supported |  | Medium |
| C-09 | Anisotropic PSF | 1 | Supported |  | High |
| C-10 | Height and tilt of the model | 1 | Supported |  | Medium |
| C-11 | Junction width of the model | 1 | Contradicted | Minor | Medium |
| D-01 | Skyrmion flux map | 1 | Supported |  | Medium |
| D-02 | Micromagnetic DMI constant | 1 | Contradicted | Minor | High |
| D-03 | Simulated and measured effective diameter | 1 | Supported |  | Medium |
| D-04 | PSF widths of the measured device | 2 | Supported |  | Medium |
| D-05 | Better resolution along y from the third cut | 2 | Partially Supported | Minor | Medium |
| D-06 | PSF validated by convolution | 2 | Partially Supported | Major | High |
| D-07 | Deficit blamed on low frequencies | 2 | Unsupported | Minor | Medium |
| D-08 | Coupling-factor simulation matches the measurement | 2 | Supported |  | Medium |
| D-09 | Width excess blamed on missing reference | 1 | Unsupported | Minor | High |
| D-10 | Width verified far below 70 nm | 2 | Partially Supported | Minor | Medium |
| D-11 | Skyrmion field too smooth to deconvolve | 1 | Supported |  | High |
| E-01 | Excellent agreement with simulations | 2 | Supported |  | Medium |
| E-02 | Experiment confirms PSF and resolution | 2 | Partially Supported | Major | Medium |
| E-03 | PSF width introduced as a metric | 2 | Partially Supported | Minor | Medium |
| E-04 | Resolution well below 100 nm | 1 | Supported |  | Medium |
| E-05 | PSF below 70 and 60 nm | 2 | Supported |  | Medium |
| E-06 | Flux focusing limits resolution | 1 | Supported |  | Medium |
| E-07 | Removing film is the best improvement | 2 | Unsupported | Minor | High |
| E-08 | Highest resolution to date | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Linek et al. 2024 | full_text | confirmed |
| C-002 | Weber et al. 2025 | full_text | confirmed |
| C-003 | Marchiori et al. 2024 | full_text | confirmed |
| C-004 | Clem and Brandt 2005 | full_text | confirmed |
| C-005 | Kirtley et al. 2016 | full_text | confirmed |
| C-006 | Combettes and Pesquet 2011 | full_text | confirmed |

## Appendix C: Limits of this review

- All six full texts were read as arXiv versions; published versions were not opened. The publisher page of [30] refused an automated fetch.
- [37], [38], [47], [48] were not opened.
- No simulation files or data were available. 3D-MLSI was not run; the review used a different London solver on outlines read from figures, assumed a current uniform over the thickness, and did not include tilt.
- The review's kernels and skyrmion convolutions carry perhaps ±15 % and are used as checks, not measurements.
- Values read from plots carry the reading uncertainties stated in the extraction.
