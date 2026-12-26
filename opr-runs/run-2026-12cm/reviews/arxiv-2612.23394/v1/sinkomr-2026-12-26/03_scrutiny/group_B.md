# Group B: Spectrum and two-colour method

### B-01: Measured Kerr spectrum

**Claim (verbatim).** "At 310 K there is no detectable Kerr rotation, whereas at 70 K an energy-dependent Kerr angle of up to 50 mdeg is present." (Wide-field magneto-optical imaging, p. 5; Fig. 1c)

**Internal evidence.** Read at 600 dpi: −42 ± 2 mdeg at 2.15 eV, +50 ± 2 mdeg at 2.31 eV; 310 K flat within about 1 mdeg. The value is antisymmetrised between +0.5 T and −0.5 T field cools, which removes even contributions.

**Alternatives.** Faraday rotation in optics is excluded because the field is switched off before measurement (p. 11); the 310 K trace is the null.

**Standard practice.** No uncertainty is quoted and the single-domain state is assumed rather than imaged; a mixed state would only lower the amplitude, so 'up to 50 mdeg' stands (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c shows +50 and −42 mdeg extrema at 70 K and a flat trace at 310 K.

### B-02: Two-colour differential snapshots

**Claim (verbatim).** "Tuning illumination to opposite-sign extrema of the polar magneto-optical spectrum yields differential contrast snapshots of microscopic altermagnetic states across a wide field of view." (Abstract)

**Internal evidence.** 540 nm = 2.30 eV and 578 nm = 2.15 eV match the extrema of Fig. 1c. Order of magnitude: with the analyser β = 5° from crossed, I ∝ sin²(β + θ), so ΔI/I ≈ 2θ/β. For θ(540) − θ(578) up to 92 mdeg this is 2 × 0.092/5 = 3.7 %; band averaging lowers it. Fig. 2d, e show about 1 %, within that bound.

**Literature.** Difference imaging with multiplexed illumination is established [C-008].

**Alternatives.** Non-magnetic contrast is addressed under B-05.

**Standard practice.** Each 'snapshot' needs a reference recorded above TN; the claim as worded does not exclude that.

**Strongest reading.** As written, for the patterned gratings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2d
- **Summary:** The filter bands sit on the measured extrema and Fig. 2d shows reversing domain contrast over about 250 µm.

### B-03: Broadband gives no contrast

**Claim (verbatim).** "Whereas broadband illumination yields negligible contrast across the 50 μm × 50 μm area of Fig. 1e (left) due to spectral self-cancellation" (Wide-field magneto-optical imaging, p. 5)

**Internal evidence.** Fig. 1e left has visibly weaker texture than the right image. It is computed as a difference of intensities, the right as a difference of ratios (p. 12), and neither has a grey scale, so the two contrasts cannot be compared in size.

**Alternatives.** Weaker contrast could also reflect the missing differential step or different exposure. Spectral cancellation is plausible from Fig. 1c, where the positive and negative lobes partly offset.

**Strongest reading.** Broadband imaging showed little texture under the display used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Methods p. 12
- **Would settle it:** Both images in the same normalised units with one colour bar, plus single-band 540 nm and 578 nm images of the same area.
- **Summary:** The left image looks flat, but it uses a different formula, no grey scale is given and the cause is not tested.

### B-04: Common-mode suppression

**Claim (verbatim).** "this operation enhances the magnetic signal while suppressing common-mode variations in illumination, reflectivity and throughput." (Methods, p. 12)

**Internal evidence.** If each ratio is g(1 + m_i), the difference is g(m1 − m2): a common factor g multiplies the signal and its offset is removed to first order. Variations between the sequential frames are not common and are not removed. No measured noise or contrast figure compares one band with two.

**Strongest reading.** The operation removes wavelength-independent offsets; the achieved gain is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 12
- **Would settle it:** Signal-to-noise of single-band and two-band images of one area from the same frames.
- **Summary:** The algebra suppresses common factors to first order, but no single-band against two-band comparison shows the gain.

### B-05: Normalisation isolates magnetic contrast

**Claim (verbatim).** "Although thermal normalisation does not eliminate non-magnetic temperature-dependent effects, such as differential thermal-contraction strain (which can itself modulate the magneto-optical response40), it cleanly isolates the magnetic domain contrast." (Wide-field magneto-optical imaging, p. 5)

**Internal evidence.** In unpatterned regions of Fig. 2a-c the fine texture is visibly the same in all three panels (pixel correlation r about 0.4-0.8 after high-pass filtering; 0.2 or less in magnitude at a 9-pixel offset). These are three thermal cycles: zero field, +80 mT and −80 mT. Time-reversal-odd domain contrast that followed the cooling field would not repeat with the same sign. The odd combination (Fig. 2e) and the Kerr formula of Fig. 2d largely remove it (bare-region correlation between d and e 0.04 to 0.18). In single images its spread (15 to 21 grey levels) is comparable to that inside the gratings (17 to 32).

**Literature.** Ref. 40 [C-011] predicts strain-activated magneto-optical response; it does not test this normalisation.

**Alternatives.** The repeating part may be (i) noise or structure of a shared above-TN reference image, (ii) topography that normalisation or registration does not cancel, (iii) temperature-dependent non-magnetic optics, or (iv) strain-pinned domains, seen through the even (Voigt) response or through h domains that 80 mT does not reorient. The paper excludes none, and does not say whether one reference set served all three panels; if it did, its noise alone could repeat, which would still be non-magnetic contrast in each single image.

**Standard practice.** A null ratio of two above-TN images, taken with the same pipeline, is the usual test (P-12).

**Strongest reading.** Normalisation removes most static background and the field-odd combination isolates reversible Kerr contrast; a single normalised image contains a field-independent part of unestablished origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c
- **Would settle it:** A T>TN / T>TN image pair through the same pipeline, and correlation maps between repeated cool-downs using independent reference frames.
- **Summary:** Unpatterned regions carry a texture that repeats under ZFC and both field polarities, so single images are not cleanly magnetic-domain contrast.

### B-06: Spatial resolution

**Check.** 0.61 λ/NA = 0.61 × 0.56 µm / 0.7 = 0.49 µm. A measured edge response is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 12
- **Summary:** 0.61 × 560 nm / 0.7 = 0.49 µm, the diffraction value; it is not separately measured.

### B-07: Images orientational and time-reversed domains

**Claim (verbatim).** "we demonstrate a symmetry-resolved wide-field optical microscopy technique to image orientational and time-reversed domains in thin-film α-MnTe." (Abstract)

**Internal evidence.** Fig. 2d shows time-reversed domains. Every region whose axis is discussed has its axis imposed by grating direction; no image shows domains of different L axes in a film or within one structure.

**Alternatives.** The orientation-dependent offsets of Fig. 2f follow the lithography, as non-magnetic grating optics would (see D-07).

**Strongest reading.** Wide-field imaging of 180° (time-reversed) domains in gratings, plus an orientation-dependent even signal between gratings.

**Standard practice.** Imaging unknown orientational domains, checked against PEEM or two polarisation angles (P-11).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, f
- **Would settle it:** An image of a structure with coexisting L axes, at two or more polarisation angles.
- **Summary:** Time-reversed domains are imaged in gratings; orientational domains are only set by the lithography, never imaged as unknown domains.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06, B-07
- Registry changes made in this phase: none
