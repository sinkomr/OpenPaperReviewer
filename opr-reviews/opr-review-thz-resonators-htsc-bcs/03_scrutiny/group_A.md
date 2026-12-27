# Group A: Device fabrication and measurement methods

### A-01: Monolithic YBCO/sapphire/YBCO resonator

**Check.** Sec. II.A gives full growth conditions (P-27) and Fig. 1 the geometry; the regular interference pattern with a mode spacing of ≈ 3.6 cm-1 (Fig. 4; App. B) is what a 0.45-mm plate with n ≈ 3.1 gives (1/(2 × 3.1 × 0.045 cm) = 3.58 cm-1), so the mirrors are parallel to the precision of the substrate. Film thickness is from XRD on a control sample, not on the device (P-28), which is routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: First film restored after second deposition

**Claim (verbatim).** "The possible modification of the first YBa2Cu3O7−δ film during deposition of the second film is largely reversed during subsequent cooling in an oxygen atmosphere." (Sec. II.A)

**Internal evidence.** No measurement on the device's two films is shown: no Tc, resistance or THz response of each film separately. The control sample is a single-sided film. The Fresnel inversion (Sec. II.B) and the Appendix B phase calculation assume identical films ("For identical films", Fig. 9 caption), so the extracted ε′ and σ are averages if the films differ.

**Literature.** Supported only by citation of oxygen-annealing studies [19], [20] and double-sided PLD films [21]; the paper itself notes "recovery is not universal for all types of degradation". These references were not opened (records match).

**Alternatives.** The first film may have a lower Tc, a broadened transition or higher residual σ than the second; this would add loss and could contribute to the low peak transmittance (C-09). Nothing in the paper excludes it, although the single sharp transition near 89 K in Fig. 3 suggests no large Tc difference.

**Standard practice.** Characterizing each face, or measuring a single-sided film taken through the same second-deposition cycle, is the usual control (P-36, P-29).

**Strongest reading.** The growth procedure was designed to limit damage to the first film and both films superconduct with a transition near 89 K; that the first film is restored is not shown for this device.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Fig. 9 caption
- **Would settle it:** THz or transport characterization of a single-sided film that went through the second-side deposition cycle, compared with an as-grown film.

### A-03: dc and THz normal-state conductivity agree

**Claim (verbatim).** "The dc and the THz conductivities in the normal state coincided within experimental uncertainties." (Sec. II.A)

**Internal evidence.** The THz normal-state σ is shown (Fig. 3b: about 2–5 × 10^3 S/cm between 300 and 90 K), but the dc data, their uncertainty and the THz uncertainty are not shown. The dc data come from a separate control sample.

**Literature.** None cited.

**Alternatives.** A control-sample film may differ from the device films (different substrate side history; see A-02).

**Standard practice.** Overlaying dc points on Fig. 3b would make this checkable (P-11). Optional for the headline.

**Strongest reading.** The paper states the agreement; the reader cannot check it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Fig. 3b
- **Would settle it:** dc conductivity values (with uncertainties) plotted with the THz σ(T) of Fig. 3b.

### A-04: BWO resolution far below the linewidth

**Check.** δν/ν = 10^-5–10^-6 at 7.2 cm-1 (216 GHz) is 0.2–2 MHz, three orders below 1.3 GHz (0.043 cm-1 × 30 GHz/cm-1 = 1.29 GHz). The Fig. 4b inset shows the BWO peak much narrower than the TDS envelope (TDS resolution ≳ 0.3 cm-1). The frequency step of the BWO scans is not stated (P-34), but source linewidth is not a limit here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Measured ranges

**Check.** Fig. 4 spans ≈ 5–55 cm-1, Fig. 3 and Fig. 7 span 5–300 K (Fig. 7 to ≈ 150 K for resonances); BWO-resolved resonances at 5 K run from ≈ 7 to ≈ 33 cm-1 (Fig. 4b). TDS peaks at 5 K above 33 cm-1 are visible in Fig. 4b but were not characterized (see E-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (C-02), A-01
- Registry changes made in this phase: none
