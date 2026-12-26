# Group B: Micromagnetics and field estimates

### B-01: transverse stray-field modulation

**Check.** Fig. 2b shows a near-sinusoid of about +180/-165 mT with 128 nm period. The cell size (4 nm) matches the exchange length (4.0 nm, recomputed). The SI gives a relaxation field of 0.8 T and then a ramp 'from 0.3 T', an inconsistency that should be corrected; superconducting screening is excluded, as stated. The simulated period differs from MFM by 16%, also stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The simulation shows the modulation; stated limits do not change it.

### B-02: edge enhancement

**Claim (verbatim).** "asymmetric field enhancement near their ends at the bridge edges." (Abstract; p. 5, Fig. 2c, d)

**Internal evidence.** Fig. 2c shows extrema near 280 mT at one edge for each path and Fig. 2d gradients near 8 mT/nm in the outermost cells. The signs agree with a magnetostatic check: M along -x puts positive magnetic charge on the left face and negative on the right, giving Bz < 0 below the left edge and > 0 below the right edge, as plotted.

**Literature.** Edge fields from in-plane remanence are the established picture in SC/FM bridges [C-017].

**Alternatives.** The peak values and gradients depend on perfectly vertical edges, the 4 nm mesh and the evaluation height; milled edges would soften them.

**Standard practice.** A mesh and height dependence would show how robust 280 mT and 8 mT/nm are (P-21). This is optional for the qualitative claim.

**Strongest reading.** The model has an asymmetric enhancement at the edges.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, d
- **Summary:** Sign and location of the edge enhancement follow from the magnetization.

### B-03: quality factor

**Check.** 2 Ku/(µ0 Ms^2) = 3.8e5 / (4πe-7 × (1.08e6)^2) = 0.26, as stated. Ku1 is an input chosen, not fitted to a shown curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees.

### B-04: self-field

**Check.** Thin-strip scale µ0I/(2πw) = 0.04 mT/mA, raised by a factor of order ln(2w/d) ≈ 6 to 7 at the edge, about 0.3 mT/mA; at 4 mA about 1 mT. This is two orders below the calculated 160 to 280 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The order of magnitude holds.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
