# Group B: Phase-sensitive detection

### B-01: interference term observed

**Check.** Fig. 2b and Fig. 3a show a clear sinusoid in φ_w whose size grows with n_w, as Eq. (1) predicts. The phase shifters' insertion loss could vary with voltage, but an amplitude artefact would not follow the sinusoid in phase so cleanly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b, Fig. 3a
- **Summary:** The Ramsey phase oscillates sinusoidally with the weak-tone phase.

### B-02: rotating spots in the I-Q plane

**Check.** Fig. 2d shows four well-separated spots on a circle at n_w = 1. This is the linear sum of the two tones at the output and needs no non-linearity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Four separated spots lie on a circle.

### B-03: circle radius scales as the square root of n_w

**Claim (verbatim).** "The radius of the circle described is directly proportional to √nw ." (Sec. III, p. 4)

**Internal evidence.** The upper branch of Fig. 3c follows the dashed √n_w law over about two decades. But its axis gives d_IQ = 8.8e-4 mV at n_w = 0.14, while the inset circles have diameters up to about 0.8 mV and Fig. 2d a diameter of about 0.8 mV at n_w = 1: a factor of several hundred. The inset rings shrink by less than a factor of three across colours that its bar assigns to very different n_w, and the same rings carry a different colour scale in Fig. 12b.

**Literature.** Proportionality to the input amplitude is the linear-response expectation; no citation is needed.

**Alternatives.** A unit error on the d_IQ axis (V for mV) would explain the thousandfold scale but not the ring ratios or the two colour scales.

**Standard practice.** P-19 and P-18: insets should be consistent with the main axis.

**Strongest reading.** Above the floor, the fitted d_IQ grows as √n_w.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3c, 12b
- **Would settle it:** Plot the radius against n_w from the same data as the insets, with one voltage unit.
- **Summary:** The fitted large-signal branch follows √n_w, but the absolute radii across figures disagree.

### B-04: spot size matches HEMT noise

**Claim (verbatim).** "The size of these spots is consistent with the noise temperature of our High-Electron-Mobility-Transistor (HEMT) amplifier noise which corresponds to an addition of about 10 photons in each measurement" (Sec. III, p. 4)

**Internal evidence.** Fig. 2d spots have a radius of order 0.06 mV against a signal radius of 0.4 mV at n_w = 1, after N = 5000 averages. Converting this to added photons needs the definition of the spot width and the mode matching, neither stated. Fig. 11 gives a threshold 'around 10 photons' for one 4 µs sequence, which is a detection threshold and not the added noise.

**Literature.** A phase-preserving amplifier adds at least half a quantum [C-010].

**Alternatives.** Not applicable.

**Standard practice.** P-5: the noise calibration should state temperature and bandwidth.

**Strongest reading.** The spots are set by the output noise; the figure of 10 photons is not derived.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 11
- **Would settle it:** Quote the HEMT noise temperature, the integration bandwidth and the fitted spot variance.
- **Summary:** No noise temperature, bandwidth or spot width is given from which to check it.

### B-05: protocol B oscillations down to n_w = 0.1

**Check.** Fig. 3a shows a smooth sinusoid at the smallest n_w, with scatter well below its amplitude. The averaging time of this panel is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The n_w = 0.1 trace is a clear sinusoid.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
