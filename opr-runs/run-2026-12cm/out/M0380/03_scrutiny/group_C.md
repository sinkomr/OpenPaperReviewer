# Group C: experimental observations

### C-01: Most bubbles are Type-I or Type-II

**Check.** Fig. 2(b) shows several bright closed-circulation rings and Fig. 3(a,c) clear examples; no count of Type-I bubbles is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3a, 3c
- **Summary:** Ring-like Type-I patterns are clear in Fig. 2(b).

### C-02: Subset with a core stream

**Claim (verbatim).** "a subset contains a discernible core induction stream connecting the two Bloch lines." (Sec. IV.A, p. 4)

**Internal evidence.** One experimental example is shown (Fig. 2; Fig. 3(e) appears to be the same bubble). A two-arc pattern with a central stream is seen in both Fig. 2(e) (-114 mT) and 2(f) (-120 mT), where a stripe had been. In the rendered Fig. 2(b) (brightness as max of RGB, arrows median-filtered out), the 90th percentile within about 70 nm of its centre is 142, against a median of 82-98 for equal discs away from the bright rings; 0-5% of those are brighter (10% at 90 nm radius). Bright rings reach about 240. So the feature is above typical background, but within reach of its brighter patches.

**Literature.** None needed.

**Alternatives.** Background phase noise amplified by SITIE and shaped by a bandpass filter gives arcs and streams of similar size (visible throughout Fig. 2b); the location was followed by eye.

**Standard practice.** Noise floor, unfiltered image, more than one example, filter variation (P-11, P-12).

**Strongest reading.** The authors identified 11 features with a ring-plus-stream appearance; the one shown is faint, persists over two frames and sits where a stripe collapsed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 2f; Fig. 3e
- **Would settle it:** All 11 crops with raw Fresnel images and a noise floor from saturation.
- **Summary:** One faint example of 11 is shown, above typical background; without raw images or a noise floor its distinctness is not established.

### C-03: Inconsistent with skyrmions or trivial bubbles

**Claim (verbatim).** "Experimentally, we observe bubble domains whose projected induction patterns are inconsistent with skyrmions or trivial bubbles" (Abstract)

**Internal evidence.** The patterns plainly lack the single closed circulation of Fig. 3(a). For trivial bubbles the paper itself says 'The projected Type-III bubble structure appears similar to the projected Type-II bubble in LTEM' (Sec. II) and calls projection alone ambiguous (Sec. V). The only Type-II references are one experimental and one simulated example (Fig. 3c,d).

**Literature.** Loudon et al. show that a Néel-capped Type-II bubble viewed at about 10° to its axis gives counter-rotating vortices in projected B [C-002] (MnNiGa, 200 nm). This sample is tilted 4°; neither tilt nor caps are forward-modelled. The paper cites this work and says projection alone can obscure the distinction (Sec. V), but the abstract still says "inconsistent".

**Alternatives.** Tilted or capped Type-II bubble; defocus and filter artefacts; noise. None is excluded by a measurement or a simulated Fresnel series.

**Standard practice.** Forward simulation of Fresnel images from Type-II and Type-III magnetizations with stray field, tilt, defocus, noise and the same filter, then the same reconstruction (P-21).

**Strongest reading.** Some bubbles look different from the idealized Type-I and Type-II maps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 3; C-002; C-006
- **Would settle it:** That forward simulation, showing a core stream for Type-III and none for Type-II at the measured noise.
- **Summary:** Difference from skyrmion rings is visible; exclusion of trivial bubbles is not shown.

### C-04: Consistent with mixed-topology bubbles

**Claim (verbatim).** "and are instead consistent with mixed-topology bubbles." (Abstract)

**Internal evidence.** Sec. III.A and V state that the classifications are projected signatures and not measurements of topology. The abstract adds 'instead', which asserts a preference over the alternatives.

**Literature.** In Fe3Sn2 the reported Type-III LTEM signature is a skyrmion-like central dot inside arch-shaped contours [C-006], not the stream used here; material and geometry differ.

**Alternatives.** As C-03.

**Standard practice.** A second, depth-sensitive method (tilt series, vector tomography, surface-sensitive imaging) or a quantitative forward model.

**Strongest reading.** Some observed patterns are not incompatible with a Type-III bubble.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; Sec. V; C-006
- **Would settle it:** A tilt series or forward model that favours Type-III over Type-II for the same object.
- **Summary:** Compatible in a weak sense; the data do not discriminate Type-III from other readings.

### C-05: Stripe to candidate Type-III

**Check.** Fig. 2(c,d) show a strong stripe and (e,f) a faint two-arc feature at the same place. Its faintness is judged under C-02; the in-plane field direction is not marked on the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-f
- **Summary:** The stripe is clear and a faint two-arc feature appears at the same position.

### C-06: Simulation reproduces the signature

**Claim (verbatim).** "Type-III bubbles were identified by a discernible core induction stream connecting two Bloch lines, a feature reproduced by simulated Type-III bubble projections." (Sec. IV.B, p. 4)

**Internal evidence.** Fig. 3(e) and (f) both show two opposed arcs with a central stream of opposite hue. In (e) the arcs are elongated, diagonal and faint, among bands of comparable strength, so the resemblance is qualitative. Fig. 3(f) is at -242.5 mT and the data at -120 mT. How the simulated maps were computed (thickness average of M, B with stray field, or a simulated Fresnel image) is not stated.

**Literature.** None needed.

**Alternatives.** Any pair of opposed arcs, including a tilted Type-II, can look similar at this resolution.

**Standard practice.** Simulated images passed through the experimental resolution, noise and processing (P-21).

**Strongest reading.** The simulated Type-III map has a faint core feature that the simulated Type-II map in Fig. 3(d) lacks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d-f; Fig. 5c-d
- **Would settle it:** A quantitative similarity measure against both Type-II and Type-III templates for all 11 objects.
- **Summary:** One qualitative example with matching hue order; no quantitative or Fresnel-level comparison is made.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
