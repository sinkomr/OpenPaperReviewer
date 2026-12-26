# Group C: Dissipative channel

### C-01: Dip depth as predicted from setpoint

**Claim (verbatim).** "whereas the junction resistance changes its depth in the magnitude of the S parameters as predicted from the DC setpoint." (Abstract; Sec. IV, Fig. 3a)

**Internal evidence.** Fig. 3a, read from the plot (±0.03 dB): 220 nH data/model -2.97/-2.82 dB at the highest RJ and -5.72/-5.43 at the lowest (spans 2.75/2.61 dB). 180 nH: -2.11/-2.38 and -4.69/-4.45 (spans 2.58/2.07 dB). No free parameters are adjusted, which is a real strength. A simple lumped estimate of mine reproduces the direction and size of the loading.

**Literature.** Reznik's model of another instrument found the microwave junction resistance to differ considerably from the DC one [C-001, abstract only].

**Alternatives.** Offsets may come from reference normalization (uncalibrated VNA), from the fixed internal loss, or from a microwave RJ differing from DC.

**Standard practice.** P-2, P-3.

**Strongest reading.** With circuit parameters fixed off sample, the model predicts how the dip depth varies with RJ to within about 0.3 dB.

**Defence check.** The VNA is uncalibrated (Sec. II), and Fig. 4f agrees to about 10 % (Sec. V). A constant error in the reference level would shift every point by the same number of dB, but on the 180 nH chip data minus model runs from +0.27 to -0.24 dB with RJ, so it does not explain the span. Fig. 4f tests only the 220 nH chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** A one-port calibration at the chip and a plot of data minus model against RJ.
- **Summary:** Trend and saturation are predicted; absolute values differ by 0.15-0.3 dB and the 180 nH span by about a quarter.

### C-02: Microwave resistance equals DC value

**Claim (verbatim).** "that its microwave resistance equals the DC value RJ = VDC /Itun , which holds for the nearly ohmic Au(111) junction at the small biases used here" (Sec. IV, p. 4)

**Internal evidence.** Data are taken at Pin = 0 dBm (Fig. 3a inset caption). Lumped estimate (mine) with LM = 220 nH and Cstr = 516 fF: the tip node reaches about 0.22 V peak per 1 uW incident on the chip, i.e. 0 dBm minus 30 dB; cable loss between VNA and chip, not stated, lowers this (0.07 V at 10 dB loss). This is far above the 0.5-10 mV bias. Fig. 3b shows no power dependence at RJ = 0.5 MOhm, which supports a junction that is linear over the swing on Au(111).

**Literature.** None needed.

**Alternatives.** A linear I-V over ±0.2 V would give the same result.

**Standard practice.** P-9: the RF amplitude is not stated.

**Strongest reading.** On Au(111) the measured dip does not depend on power within the error bars, so using the DC RJ is adequate there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 3b
- **Would settle it:** State the loss to the chip and the RF amplitude at the tip.
- **Summary:** The RF swing at full power is far above the mV biases; the assumption rests on power independence, not on small bias.

### C-03: Cts change negligible in tunneling

**Claim (verbatim).** "Cts grows by only 3.6 aF between RJ = 100 MΩ and 0.1 MΩ, which moves the phase by at most 2.1 × 10−4 rad and the magnitude by at most 1.6 × 10−4 dB." (Sec. IV, p. 4)

**Internal evidence.** 3.6 aF x 5.8e-5 rad/aF = 2.09e-4 rad. A logarithmic law with r = 100-200 nm gives 5.6-11 aF per e-fold of distance, so a few aF over a few tenths of a nm is reasonable.

**Literature.** None.

**Alternatives.** Atomic-scale tip apex capacitance is not in the model but would be smaller still.

**Standard practice.** P-10.

**Strongest reading.** As written, as a model estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 2d, 2e
- **Summary:** Consistent with the fitted slopes and with a logarithmic capacitance law.

### C-04: Saturation at high RJ

**Check.** Visible directly in Fig. 3a for both chips.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both data sets and model flatten above a few MOhm.

### C-05: Independent of bias/current choice

**Check.** Fig. 3a overlays 0.5, 1 and 3 mV points; where they overlap they agree to about 0.1 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Points at different bias fall on one curve within about 0.1 dB.

### C-06: Independent of input power

**Claim (verbatim).** "nor on the microwave input power Pin between -55 and 0 dBm (Fig. 3b)" (Sec. IV, Fig. 3b)

**Internal evidence.** Fig. 3b: error bars about ±0.5 dB at -55 dBm, a few hundredths of a dB above -25 dBm. The whole change from RJ = 100 MOhm to 0.5 MOhm in Fig. 3a is about 0.3-0.5 dB.

**Literature.** None.

**Alternatives.** A small nonlinearity at low power would be hidden in the noise.

**Standard practice.** P-8: 20 repeats and standard deviations are given.

**Strongest reading.** No power dependence is seen; above about -30 dBm it is excluded at the few-hundredths dB level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Longer averaging at low power.
- **Summary:** Below about -40 dBm the error bars are as large as the effect of RJ, so independence is tight only at higher power.

### C-07: Quantitative interpretation of S11

**Claim (verbatim).** "for both circuits we can predict its sensitivity and interpret a change in S11 quantitatively as a change in tip–sample impedance, once the stray capacitance has been determined off sample." (Sec. IV, p. 4)

**Internal evidence.** Step changes 0.229/0.066 dB against predictions 0.209/0.060 (about 10 %). Absolute |S11| differs from the model by 0.15-0.3 dB (C-01), and the herringbone contrast is well below the expected size (D-02).

**Literature.** None.

**Alternatives.** As for C-01.

**Standard practice.** P-2.

**Strongest reading.** Differential changes in RJ can be interpreted at roughly the 10-25 % level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4f
- **Would settle it:** Calibration at the chip.
- **Summary:** Small changes are predicted to about 10 % at the step; absolute values carry 0.15-0.3 dB offsets.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
