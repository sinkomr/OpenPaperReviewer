# Scrutiny, group B: Reflectivity and extraction

### B-01: Measured stopband

**Claim (verbatim).** "The measured relative reflectivity reaches about 99% at 1533 nm, and the stopband is centered near 1542 nm with a width of roughly 70 nm (Figure 2(a))." (p. 4, Fig. 2a)

**Internal evidence.** Fig. 2a shows a maximum near 1.53 µm and R > 0.9 over about 1.50-1.56 µm (±0.005).

**Literature.** No outside source needed. A transfer-matrix calculation made for this review, using the stated indices, thicknesses and 20.5 pairs, gives R > 0.9 from 1.510 to 1.558 µm, close to the data, but a maximum of 0.94 seen from air (0.956 for the best possible cap thickness). The DBR seen from inside InP reflects 0.87.

**Alternatives.** The excess of 0.99 over 0.94 is what the silver reference (R below 1) and normalization would produce: the figure is a relative value, as the text says.

**Standard practice.** Absolute calibration of the silver reference (P-5).

**Strongest reading.** The relative signal and stopband position are as stated. It should not be read as a 99% DBR reflectivity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Stated as relative reflectivity; absolute R of the stated stack is at most about 0.94.

### B-02: Simulation against measurement

**Claim (verbatim).** "The measured reflectivity spectrum is closely reproduced by the simulated multilayer response, taking into account refractive indices obtained from the ellipsometry analysis at room temperature (Figure 2(b))." (p. 4, Fig. 2a-b)

**Internal evidence.** Read from the 300 dpi panels, R > 0.9 spans about 1.503-1.562 µm in the measurement (about 60 nm) and about 1.500-1.611 µm in the simulation (about 110 nm), an uncertainty of about ±5 nm on each edge. The paper mentions only a 15 nm offset.

**Literature.** An independent transfer-matrix calculation with the stated indices and thicknesses gives a width of 48 nm and a maximum of 0.94 (the simulation plots about 1.0). The infinite-stack stopband for this index contrast is 79 nm.

**Alternatives.** A spectral offset from thickness error does not change the width. A different pair count, index contrast or incidence condition in the simulation would; none is stated.

**Standard practice.** Overlay of model and data on one axis (P-28).

**Strongest reading.** The simulation reproduces the existence and rough position of the stopband. The measurement itself agrees better with a plain transfer-matrix model than with the plotted simulation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, p. 4
- **Would settle it:** The FDTD input stack and an overlay of simulated and measured spectra.
- **Summary:** Simulated stopband is about twice as wide as the measured one.

### B-03: Peak extraction and enhancement

**Claim (verbatim).** "The DBR redirects emission propagating toward the substrate into the upper half-space, producing a calculated maximum upward photon extraction efficiency (PEE) of roughly 13% at 1573 nm, around four times the value obtained for an equivalent dipole in bulk-like InP" (p. 4, Fig. 2d)

**Internal evidence.** Fig. 2d peaks at 0.127 at 1.574 µm. The bulk curve is in the SI.

**Literature.** The review's transfer-matrix dipole calculation gives 13.5% (peak at 1556 nm) into the full air hemisphere and 2.6% for the same InP surface without the DBR (ratio 5). Into NA 0.7, the objective used, it gives about 5% at 1550 nm.

**Alternatives.** Not applicable.

**Standard practice.** State the collection angle (P-28). It is not stated.

**Strongest reading.** As written, for upward emission. The value is not the fraction the objective collects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Magnitude reproduced independently; collection angle is not stated.

### B-04: Above 10% across 40 nm

**Claim (verbatim).** "with simulated upward light-extraction efficiency exceeding 10% within the 40 nm spectral band." (Abstract)

**Internal evidence.** Fig. 2d is at or above 0.10 from about 1.550 to 1.598 µm, about 48 nm.

**Literature.** The review's own calculation gives a comparable magnitude; its band sits about 20 nm lower.

**Alternatives.** Layer errors shift the band. The claim is labelled simulated.

**Standard practice.** A measured extraction efficiency would be stronger (P-13); the claim does not assert one.

**Strongest reading.** As written, for the simulated structure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 4
- **Summary:** Simulated curve supports it; not measured.

### B-05: Near-unity Purcell factor

**Check.** The calculation is in the SI, which was not supplied. A low-finesse planar cavity is not expected to change the lifetime much, and the measured 1.2 ns is in the range reported for InAs/InP dots without cavities [C-001, C-002].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-002
- **Would settle it:** SI Fig. S1c.
- **Summary:** The calculation is in missing SI; lifetime is consistent with it.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
