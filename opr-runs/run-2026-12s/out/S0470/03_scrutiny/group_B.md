# Group B: Observations

### B-01: Single mode above 200 nm

**Check.** One height (200 nm) is shown, not a range above it. Fig. 2a has the main pair at ±3.76 ± 0.1 rad/µm (read), harmonics that the caption explains, and weaker oblique spokes around the peaks and origin that indicate some scattered waves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** a lift-height series.
- **Summary:** One dominant mode at 200 nm, with weak other structure; no larger heights shown.

### B-02: Lift height filters high k

**Check.** Evanescent decay e^(−kd) is established [C-001]. Calculation: at k = 10 rad/µm the factor is 0.61 at 50 nm and 0.14 at 200 nm (excluding NV depth, which is not stated).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; C-001
- **Summary:** Known near-field filtering.

### B-03: Butterfly spectrum at 50 nm

**Check.** Fig. 2b shows four curved branches through the central region, clearly above the background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Visible in the FFT.

### B-04: Low-k signal "at frequencies with no propagating mode"

**Claim (verbatim).** "Scanning nitrogen-vacancy magnetometry of yttrium iron garnet reveals pronounced apparent low-wave-vector signals at frequencies for which no propagating spin-wave mode exists." (Abstract)

**Internal evidence.** The low-k signal is in Fig. 2b, taken at 2426 MHz (Fig. 1 caption), where a DE mode and a whole isofrequency contour exist; the paper analyses them. What has no mode is the wave-vector region near k = 0 at that frequency. The only frequency shown below the DE band is 1937 MHz (Fig. 3b), for which no FFT or low-k analysis is given, and backward-volume modes exist there by the paper's own inset. The introduction repeats the wording (p. 1).

**Literature.** Not needed.

**Alternatives.** Near-origin weight can also come from slow background variation, scan-line noise (the horizontal streak through ky = 0 in Fig. 2b), and contrast nonlinearity. The X-shaped branches through the origin are not explained by these; the unstructured central cluster could be, in part.

**Standard practice.** Processing and background removal before the FFT should be stated (P-8); they are not.

**Strongest reading.** At 2426 MHz the FFT has strong weight at wave vectors near zero, where the dispersion allows no mode at that frequency.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Fig. 1 caption; Fig. 2b
- **Would settle it:** rewording to "wave vectors", or an FFT of a map at a frequency with no modes at all.
- **Summary:** Holds for wave vectors, not for frequencies.

### B-05: High-k features follow the solid curve

**Claim (verbatim).** "While the high-k features broadly follow the analytical dispersion [27] [solid black line, Fig. 2(b)]" (p. 2)

**Internal evidence.** In Fig. 2b (400 dpi crop) the high-k branches lie on the dashed, shifted curve. At kx ≈ ±19 rad/µm the faint intensity ends near |ky| ≈ 10.6, on the dashed line; the solid line there is at 13.3 ± 0.2, and no ridge is visible along it. The text on p. 3 itself uses the dashed curve for the cross term.

**Alternatives.** A reading in which "follow" means "have the same shape" would hold.

**Strongest reading.** The branches have the shape of the analytical contour after a rigid shift of 2.7 rad/µm toward the origin. The absence of an unshifted contour suggests the antenna × scattered-wave term is weak and the cross term dominates.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** overlay-free FFT data with line cuts across both curves.
- **Summary:** The data follow the dashed curve, not the solid one.

### B-06: Anomalous k ≈ 0 signal

**Check.** The central weight and the branches crossing near the origin are plain in Fig. 2b. "Increase in curvature" is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Visible in the data.

### B-07: Contradiction with the single-mode contour

**Check.** The solid contour has no points with |ky| below about 3.3 rad/µm at kx = 0, so weight and crossing branches inside that gap are not propagating modes at this frequency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Follows from the contour.

### B-08: Holes act as scatterers producing caustics

**Claim (verbatim).** "Indeed, holes in the film resulting from the LPE growth process [arrows in Fig. 3(a)] act as point-like defects from which spin waves scatter, producing caustic beams" (p. 3)

**Internal evidence.** Fig. 3a shows bright localized features (three arrows) and two dashed lines along oblique beams that start near two of them. No topography or optical image identifies them as holes, and beam angles are not compared with the DE caustic angle. The map is median-column subtracted.

**Literature.** Zhou et al. show anisotropic DE scattering cones, but from a deposited 5 µm NiFe disk, not a growth defect [C-003]. Simon et al. attribute contour occupation to defect-enhanced scattering [C-001].

**Alternatives.** Dirt or surface particles, or antenna features; nothing excludes them.

**Strongest reading.** Oblique beams emanate from localized features in the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-003
- **Would settle it:** AFM topography of the same area and a calculated caustic angle.
- **Summary:** Beams from point features; "LPE holes" not demonstrated.

### B-09: Waves seen below the DE band

**Claim (verbatim).** "Yet NV imaging reveals persistent scattered spin waves [Fig. 3(b)]." (p. 4)

**Internal evidence.** Fig. 3b shows fine oblique wavefronts over the whole map. No FFT, wave vector or comparison with the backward-volume contour is given. Calculation (A = 3.7 pJ/m, µ0Ms = 170–180 mT): with the full 33.3 mT in plane the backward-volume band bottom is about 1.99–2.02 GHz, above 1937 MHz, so no mode would exist; with the 27.2 mT in-plane projection for a (100) probe the bottom is about 1.8 GHz and modes exist. This supports the reading only if the field tilt (A-02), or a different Ms, applies.

**Alternatives.** Scan artefacts would not give crossed oblique fringes.

**Strongest reading.** Coherent oblique wave patterns appear at 1937 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Patterns are visible; their wave vectors are not analysed.

### B-10: A perfect antenna could not excite anything

**Check.** True for an infinitely long straight stripline on a uniform film, whose field has wave vectors only along the DE direction. A real antenna has finite length, ends and feed bends, which supply other directions even without roughness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** stating antenna length and scan position, or simulating the finite antenna.
- **Summary:** Holds only for an infinite ideal line.

### B-11: The signal must come from antenna corrugations

**Claim (verbatim).** "Since no primary spin wave is emitted that could subsequently scatter off YIG defects, the signal must originate from direct emission by antenna corrugations through their inhomogeneous field distribution." (p. 4)

**Internal evidence.** The inference omits a route: a film defect or pit inside the antenna's near field is driven directly and can radiate at the drive frequency without any primary wave. Fig. 3b's own caption names "transducer corrugations and surface defects". No antenna micrograph or roughness measurement is shown, and Fig. 4 simulates the DE case, not 1937 MHz.

**Literature.** Simon et al. attribute similar standing patterns in backward-volume geometry to defect-enhanced scattering [C-001].

**Alternatives.** Defects driven by the antenna field; antenna ends and feeds. Nothing in the paper excludes them.

**Standard practice.** Compare antennas of different edge quality, or positions with and without film defects (P-7, P-11).

**Strongest reading.** Some non-uniformity coupled to the drive field, at the antenna or in the film, launches waves without a primary DE wave.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 and Fig. 3b caption; C-001
- **Would settle it:** the same map with a deliberately corrugated and a smooth antenna, with SEM images of both.
- **Summary:** Source not isolated to antenna roughness.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-09
- Registry changes made in this phase: none
