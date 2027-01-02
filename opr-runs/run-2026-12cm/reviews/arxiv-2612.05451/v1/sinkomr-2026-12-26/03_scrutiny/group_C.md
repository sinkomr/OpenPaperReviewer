# Phase 3: Group C, Structure of the activated material

### C-01: XRD changes after activation

**Check.** Fig. 3a shows broad features under the sharp layered peaks and merged doublets compared with Fig. 1a; the plotted range does not allow the peak splitting to be judged in detail.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The activated pattern differs from the pristine one with added broad components.

### C-02: Spinel pockets in a disordered layered matrix

**Check.** Fig. 3c shows extra TM columns and regions with spinel-type contrast, absent in the pristine image (Fig. 3b), and the broad Fd-3m-type features in XRD (Fig. 3a) give an independent bulk signature. Only one image of each state is shown (P-5).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c
- **Summary:** STEM contrast and broad XRD features together support spinel-like nanoregions in a disordered layered matrix.

### C-03: Li at 8a sites

**Claim (verbatim).** "faint signals from Li ions occupying tetrahedral 8a sites become visible"

**Internal evidence.** Fig. 3g overlays a LiMn2O4 model on slice 6; features at the model Li positions are not separable by eye from other weak maxima. Fig. 3h does not label Li.

**Literature.** Refs. 49–51 report Li imaging by ptychography in other materials; they were not opened, and detection elsewhere does not show it here.

**Alternatives.** Residual noise, probe artefacts, partially occupied TM or the deep-image-prior regularization can give faint maxima; no image simulation of the structure with and without Li is shown.

**Standard practice.** Light-element assignment in ptychography is normally backed by multislice simulation at matching thickness and dose (P-11).

**Strongest reading.** Faint intensity is present near positions where 8a Li would sit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Would settle it:** Simulated reconstructions with and without 8a Li at the same thickness and dose.
- **Summary:** Faint features are asserted as Li without simulation or a noise level.

### C-04: Ordered core and disordered shell

**Claim (verbatim).** "the spinel domains adopt a three-dimensional core-shell morphology, with an ordered spinel core (LiMn2O4-type) enclosed by a disordered, spinel-like shell that gradually merges into the surrounding disordered layered matrix"

**Internal evidence.** The evidence is one ~57 Å line in slices 4, 5 and 6 (Fig. 3h) from one ~7.5 × 7.5 nm field. The boxed 16c positions in slice 4 lack peaks, but other 16c positions on the same trace do not, and the slice-4 trace has visibly more fine noise than the other two. In slice 6, which holds the boxed spinel region and Fig. 3g, the 16c position near 31 Å carries a small peak. The three slices span 105 Å, several times the 3.1 nm coherence length from XRD.

**Literature.** No cited source bears on this specimen.

**Alternatives.** Depth resolution at 30 mrad and 300 kV is of order λ/α² ≈ 2.2 nm (λ = 1.97 pm), a reviewer estimate, so neighbouring 3.5 nm slices can mix intensity. Projection overlap of spinel and layered volumes, reconstruction noise, regularization, and beam-induced TM motion (C-07) can each give graded 16c intensity.

**Standard practice.** A morphology claim normally maps 16c/16d intensity over the area and depth, with error estimates, for several domains, and checks it against simulation (P-10, P-11).

**Strongest reading.** Spinel-like ordering varies laterally and with depth within the one reconstructed volume; a segment of slice 4 shows weak 16c intensity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d-h; Methods pp. 29-33
- **Would settle it:** Maps of 16c/16d intensity ratio with uncertainty over several domains and fields, validated on simulated data.
- **Summary:** The core–shell gradation rests on one line per slice in one field, near the noise and the depth resolution.

### C-05: Two-phase Rietveld model

**Check.** The fit reproduces the pattern broadly, with visible residual spikes near the (003), (104) and ~4.3 Å⁻¹ reflections. The 29.6% has no uncertainty and correlates in principle with the spinel phase fraction, which is not stated. Refinement guidelines ask for standard uncertainties and fit indices [C-012]. The narrower statement: a two-phase model with roughly 30% mixing describes the pattern.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-012
- **Would settle it:** Phase fractions, uncertainties, R factors and tests of alternative models.
- **Summary:** The fit is model-dependent; no phase fraction, R factor or uncertainty is in the main text.

### C-06: Spinel coherence length

**Check.** Stated as a refinement result with Scherrer shape factor 0.9; it is a model-dependent coherence length without uncertainty, and STEM regions in Fig. 3c are of comparable size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Methods p. 26
- **Summary:** A Scherrer coherence length of about 3 nm from the refinement.

### C-07: No beam damage at this dose

**Claim (verbatim).** "we assume this electron dose does not result in the beam damage to the material"

**Internal evidence.** The stated dose is ~1.4 × 10^5 e−/Å². No before/after comparison is shown.

**Literature.** The sections of refs. 66 and 67 searched (both full text) give FIB preparation precautions but no statement on damage at this dose [C-004, C-005]. Ref. 68 reports STEM-HAADF at about 4 × 10^4 e−/Å², lower than here [C-006].

**Alternatives.** Beam-driven TM migration into vacant octahedral sites would change exactly the 16c intensity used in C-04.

**Standard practice.** A dose series or repeat scan of one area is the usual check (P-10).

**Strongest reading.** No change was noticed by eye in the authors' acquisitions, as reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 29; C-004; C-005; C-006
- **Would settle it:** Sequential scans of one area with 16c intensity compared.
- **Summary:** Cited works opened here do not report damage tests at this dose.

### C-08: Preferential 16d occupancy

**Check.** The refined values are not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** Supplementary Table 4 with uncertainties.
- **Summary:** Occupancies are in the supplement, and the text says broad peaks complicate them.

### C-09: SLX differs from conventional degradation

**Check.** No structural data for cycled N20 or another conventional LMR are shown, and the comparison literature (refs. 12–23) is missing from the list. Spinel-like domains in layered LMR after cycling are widely reported, so the distinction needs a side-by-side measurement. The observation that C20 contains embedded spinel-like domains stands (C-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 3
- **Would settle it:** The same STEM and ptychography on pulsed or cycled N20.
- **Summary:** No conventional degraded LMR is imaged, and the surface and rocksalt distribution is not examined.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
