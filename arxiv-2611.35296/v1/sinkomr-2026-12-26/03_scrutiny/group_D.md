# Group D: Frequency offsets and spatial patterns

### D-01: Frequency scatter value

**Claim (verbatim).** "Frequency scatter has a mean value of 3.43 ± 0.92% across the full focal plane." (Sec. 5.2, p. 10; Abstract)

**Internal evidence.** The 11 Table 1 values average 37.8/11 = 3.44% with population standard deviation 0.92%, so "± 0.92%" is the network-to-network spread, not resonator scatter; without network 6 it is 3.16 ± 0.31%. "Scatter" is defined only as "the normalized fractional offset between measured and designed resonance". Read from Fig. 7 (network 1), (as made − designed)/designed is about −7% at (0.23, 0.215), −7% at (0.30, 0.278), −6% at (0.50, 0.468), −11% at (0.70, 0.625) and −16% at (0.90, 0.752) GHz, each uncertain by about 1-2 percentage points (0.6-2 from ±5 MHz reading). Every one is at least twice the 2.9% listed for network 1. A standard deviation of these offsets about their mean (about 4% for these five points) would be of the right size, so the listed number is probably a dispersion, not an offset. Fig. 8 has each pixel type's median subtracted, which removes such a mean offset.

**Literature.** The companion paper refers to this paper for an offset difference between shorted and unshorted resonators [C-005].

**Alternatives.** The Fig. 7 designed axis may use a different design model from Table 1; the paper does not say.

**Standard practice.** An uncertainty and a definition for each summary number (P-2).

**Strongest reading.** Some per-network measure of fractional frequency departure from design is about 3% on most networks and 6% on network 6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 7; paper: Sec. 5.2
- **Would settle it:** State the formula; give the median offset and the dispersion per network from the resonator list.
- **Summary:** It is the mean and spread of 11 per-network values of a statistic whose stated definition does not match the offsets in Fig. 7.

### D-02: High fabrication fidelity

**Claim (verbatim).** "This tight distribution indicates high fabrication fidelity, though localized variations are present." (Sec. 5.2, p. 10)

**Internal evidence.** 3% against a design spacing of about 0.13% is about 25 channel spacings. No histogram is shown.

**Literature.** 280 GHz spread about 20% [C-001].

**Alternatives.** Smooth gradients can give a large global spread with good local fidelity; the local residual is the relevant number and is not given.

**Standard practice.** Show the distribution.

**Strongest reading.** The departure from design is smaller than in the earlier 280 GHz array.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.2; C-001
- **Would settle it:** Histogram of offsets and residual scatter after a smooth spatial fit, in units of channel spacing.
- **Summary:** A few percent is small beside the 20% of the 280 GHz array but is many channel spacings, and no distribution is shown.

### D-03: Network 6 outlier

**Check.** Table 1: network 6 is 6.2%; the others are 2.9-4.0%. The statistic itself is addressed in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table 1 lists 6.2% against 2.9-4.0% elsewhere.

### D-04: Spatial gradients and stripes

**Check.** Fig. 8 shows smooth variation over each rhombus (more negative toward the wafer centre), bands and diagonal stripes, well above pixel-to-pixel noise. The map has each pixel type's median subtracted, which the text does not mention.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Fig. 8 plainly shows coherent gradients, bands and diagonal stripes.

### D-05: Cause of the intra-network gradient

**Claim (verbatim).** "This variation is driven by frequency-dependent geometric non-uniformities in the interdigital capacitors, where the finger and gap dimensions were deliberately varied during design optimization to balance performance across the band." (Sec. 5.2, p. 11)

**Internal evidence.** No plot of offset against finger or gap size and no model. The text notes rhombic profiles aligned with the network layouts, and Fig. 8 shows bands following pixel rows. In Fig. 7 (network 1) the offset grows from about −6% to −16% with design frequency. Both tie part of the pattern to the design layout. Fig. 8 also shows offsets more negative toward the wafer centre in all three rhombi (by eye).

**Literature.** None cited.

**Alternatives.** A wafer-radial film (sheet inductance, Tc, thickness) or etch variation may contribute; design frequency is correlated with position, and only one network is shown against design frequency. An error in the design-frequency model would also give a frequency-dependent offset.

**Standard practice.** A fit separating radial and design-frequency terms (P-4).

**Strongest reading.** The gradient is related to the frequency layout within each network; the finger-and-gap mechanism is not identified. Neither the abstract nor the conclusion states this cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.2; paper: Fig. 7; paper: Fig. 8
- **Would settle it:** Plot offset against designed capacitor geometry and against wafer radius; measure film thickness, sheet resistance or Tc across the wafer.
- **Summary:** The pattern follows the network layout, supporting a design-linked dependence, but capacitor geometry is not shown to be the cause and a wafer-scale contribution is not excluded.

### D-06: Cause of diagonal striping

**Claim (verbatim).** "Conversely, the diagonal striping pattern is a fabrication artifact, likely resulting from subtle geometric inductance disparities between shorted and unshorted detectors." (Sec. 5.2, p. 11)

**Internal evidence.** Stripes are visible in Fig. 8. The paper does not show which pixels are shorted.

**Literature.** The companion paper reports a measurable offset difference between shorted and unshorted designs but cites this paper for it [C-005], so it is not independent support.

**Alternatives.** Film or etch striping; a residual of the per-type median subtraction.

**Standard practice.** Overlay the type layout on the map.

**Strongest reading.** A striped pattern exists; shorted versus unshorted is a plausible cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 8; C-005
- **Would settle it:** Map and histogram of offsets split by shorted and unshorted type.
- **Summary:** Stripes are visible; the shorted/unshorted origin is offered as likely and is not demonstrated.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
