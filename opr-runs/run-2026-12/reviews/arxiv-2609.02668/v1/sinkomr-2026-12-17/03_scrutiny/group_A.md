# Group A: Samples, structure and transport

### A-01: Nominal period

**Check.** A statement of design, not a measurement; it is not contradicted by anything in the paper, and the structure's actual period is dealt with in A-04. The nominal L and W follow from L/d and d = 2.97 nm: L = 1.31, 1.99, 2.32, 2.64 nm and W = 1.66, 0.98, 0.65, 0.33 nm for L/d = 0.44, 0.67, 0.78, 0.89, against a LSCO c-axis of about 1.3 nm, so the LSCO layer is a fraction of a unit cell in the three highest-L/d samples (Q-14); the paper does not say how this is built.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated design value; nothing contradicts it as a design statement.

### A-02: Effective doping

**Check.** x = 0.45(1 - L/d) recomputed: 0.252, 0.1485, 0.099, 0.0495, which match the printed values. It is the average Sr content of the nominal stack (the LSCO volume fraction times 0.45), so it is a composition and does not depend on whether charge transfers across the interface; no uncertainty is given because it is nominal. As a definition it stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic is right; the value is the nominal average Sr content.

### A-03: Origin of the effective doping

**Internal evidence.** Asserted. Nothing in the paper measures charge transfer; the O K-edge and Sr 3d trends (B-01, B-05) follow the LSCO volume fraction, which would be the same with or without transfer.

**Literature.** The paper cites no source at this sentence. The Introduction's [7] was opened in full [C-009]: it reports interface-confined superconductivity and a charge accumulation/depletion argument from a chemical-potential difference of about 0.5 eV, and it also lists oxygen non-stoichiometry and electronic reconstruction as possible causes it cannot exclude.

**Alternatives.** Oxygen non-stoichiometry or interdiffusion at the interfaces; a different hole distribution that still gives the same average. Nothing in this paper rules them out; none is needed for the paper's later arguments, which use the nominal x.

**Standard practice.** A spatially resolved probe (STEM-EELS, as in [C-009]) or resonant scattering; not done here (P-7). A missing optional control.

**Strongest reading.** The cited literature supports interfacial hole transfer as the accepted picture; this paper does not test it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 4 (no measurement); C-009
- **Would settle it:** cross-sectional spectroscopy of the hole distribution in one of these superlattices.
- **Summary:** Accepted picture from earlier work, but asserted here without a test.

### A-04: XRD reflections

**Internal evidence.** Fig. 1a, read at 300 dpi with the axis ticks located by pixel position: SL0 sits at 26.8 deg and the SL-1 marker at 23.15 deg (+-0.1 deg). The SL-1 bump is barely above the noise in the green curve and not distinguishable in the other three; the paper itself says SL-1 is weak. The thickness fringes and SL0 are clear in all four. Recompute: from SL-1 and SL0 by Bragg's law, sin(theta_0) - sin(theta_-1) = 0.2319 - 0.2007 = 0.0312, so the period is 1.5406 / (2 x 0.0312) = 24.7 A, about 2.5 nm, against the nominal 2.97 nm; for 2.97 nm the SL-1 peak would be at 23.76 deg. The fringe spacing gives a compatible figure: fringe maxima in the green curve are 0.35 deg apart in 2-theta (26.29, 25.93, 25.58, 25.23, 24.84, 24.51, 24.19), which for N = 10 corresponds to a stack thickness near 26 nm (period near 2.6 nm), against 29.7 nm nominal. Reading uncertainty about 0.05 deg on the fringe spacing, so the period is 2.5 to 2.7 nm, 10 to 17% below nominal.

**Literature.** None needed; Bragg's law.

**Alternatives.** A true period shorter than nominal (growth-rate calibration), or SL-1 mislabelled on a feature that is not the first-order satellite. Either way the period used for E_L in Fig. 3b needs stating.

**Standard practice.** An XRD period is normally quoted with the nominal one and the difference explained (P-31); here it is not.

**Strongest reading.** SL0 and eight thickness fringes are present in all four samples; SL-1 is marginal and implies a period of about 2.5 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; Sec. II p. 4
- **Would settle it:** the fitted period from a simulation of the XRD or X-ray reflectivity, with the nominal period shown.
- **Summary:** SL0 and fringes are clear; SL-1 is marginal and implies a period near 2.5 nm, not 2.97 nm.

### A-05: Number of fringes

**Check.** Maxima found in the green and red curves between SL-1 and SL0 number eight; labels 1 to 8 are on the green curve. Fringe visibility is modest near SL-1 (the lowest-angle fringes are near the noise). The N - 2 counting rule for a stack of N periods is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eight fringes are visible, as N = 10 predicts.

### A-06: High crystalline quality

**Internal evidence.** Fig. 1a only: specular fringes over a stack near 26 to 30 nm show coherence of the out-of-plane periodicity in all four films; the four patterns are similar. No rocking curve, reciprocal-space map, in-plane diffraction or reflectivity; interface sharpness (relevant for sub-unit-cell LSCO layers, A-01) is not measured.

**Alternatives.** Out-of-plane coherence is compatible with in-plane disorder or intermixing at interfaces.

**Strongest reading.** Out-of-plane coherent periodicity over N = 10 periods in all four samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** rocking-curve widths and in-plane or interface-sensitive data for each sample.
- **Summary:** Out-of-plane coherence is shown; 'high crystalline quality' goes beyond a specular scan.

### A-07: Tc and the maximum at L/d = 0.78

**Check.** Fig. 1b: the resistive drop is at about 44 to 46 K for L/d = 0.78 and 41 to 43 K for 0.67; zero resistance is at about 43 K (0.78), 40.5 K (0.67), 18 K (0.44) and 12 K (0.89). The Fig. 3b inset shows 43.5, 40.5, 21 and 16 K. The ordering of the four Tc values is the same under onset, midpoint and zero-resistance criteria, and the text's 43 K agrees with the zero-resistance reading. The Tc criterion is not stated and there is no uncertainty (the 0.67 and 0.78 samples differ by 2.5 to 3 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Tc ordering and the 43 K maximum hold; the criterion is unstated.

### A-08: Agreement with the BPV dome

**Internal evidence.** Fig. 3b inset: the dashed curve is drawn through all four points; it is "BPV-calculated" and reproduced from [16].

**Literature.** [15] [C-001], opened in full, states a Tc maximum near L/d = 2/3 from a calculation whose electron-phonon couplings and spin-orbit strength are chosen to give Tc near 40 K at the maximum, so the height of the dome is a fitted outcome and only the shape is a test. [16] [C-002] was read as abstract only: it says the Tc against L/d agrees with BPV in the form of a dome. The paper's own maximum (0.78) differs from 2/3 by 0.11 in L/d, which it explains as an offset of the maximum "toward lower doping" without a figure of the calculation for the actual period.

**Alternatives.** Any smooth dome-shaped model would pass through four points with the maximum between 0.67 and 0.78.

**Strongest reading.** Four Tc values fall on the calculated curve published in [16]; it is a consistency check with free parameters, not a test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b inset; C-001; C-002
- **Would settle it:** the calculated dome shown for the actual period with the parameters fixed from other data.
- **Summary:** Four points sit on a curve with free parameters; consistent, not a test.

### A-09: Interface superconductivity 2 to 3 nm

**Check.** [7] was opened in full [C-009]: "confined within 2-3 nm from the interface". Matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work reports the 2 to 3 nm interface thickness.

## Group A summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-07 (G-02), A-04 (the period feeds C-06)
- Registry changes made in this phase: none
