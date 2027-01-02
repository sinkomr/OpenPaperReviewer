# Scrutiny: Group B, Second-harmonic signal

### B-01: linearity in I and B

**Claim (verbatim).** "The second-harmonic longitudinal resistance is linear in both current and magnetic field." (Abstract; Fig. 2a,b)

**Internal evidence.** Fig. 2a: nine currents, all linear in By over ±1 T after antisymmetrization. Fig. 2b: R2ω(1 T) from 1 to 5 µA lies on a line through the origin, with one point (4.5 µA) off by about 0.3 Ω.

**Alternatives.** Linearity in I and B is shared by intrinsic bilinear magnetoresistance and by a Nernst-type thermoelectric voltage, so it establishes the symmetry, not the mechanism (D-01).

**Standard practice.** No uncertainties and one bias point; neither changes the linearity.

**Strongest reading.** As written, at (−2 V, 2 V), 20 K, ≤5 µA, ≤1 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a,b show field- and current-linear antisymmetrized R2ω at 20 K.

### B-02: frequency independence

**Claim (verbatim).** "the second-harmonic voltage Vxx as a function of current overlaps well under different frequencies, ruling out the possible spurious capacitive coupling effect" (p.4, Fig. 2c)

**Internal evidence.** Traces at 19–91 Hz overlap, which argues against capacitive pickup over that range. The axis reads V_xy^2ω while the caption and text say V_xx. At 5 µA it shows −29 ± 1 µV; Fig. 2a implies an antisymmetrized V_xx of 3.3 Ω × 5 µA = 16.5 µV. Raw data including field-even parts could explain the difference, but the paper does not say which voltage is plotted.

**Literature.** Ref. 34 is cited here; its preprint concerns gate-induced signals and contains no frequency test [C-004].

**Alternatives.** Frequency independence does not exclude thermal or self-gating signals, which are also flat at these frequencies.

**Strongest reading.** The plotted second-harmonic voltage is frequency independent from 19 to 91 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 2a; C-004
- **Would settle it:** State which voltage and field processing Fig. 2c shows; show the antisymmetrized V_xx and its phase at each frequency.
- **Summary:** Frequency independence is shown, but the plotted axis is labelled V_xy and the test addresses only capacitive pickup.

### B-03: reversal and contact checks

**Claim (verbatim).** "The measurements with reversed current and magnetic-field directions, as well as different contact configurations, are provided in Fig. S3 in the Supplementary Information." (p.4)

The checks would bear on contact and geometry artefacts. The supplement was not obtained.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** Fig. S3.
- **Summary:** Fig. S3 was not available.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
