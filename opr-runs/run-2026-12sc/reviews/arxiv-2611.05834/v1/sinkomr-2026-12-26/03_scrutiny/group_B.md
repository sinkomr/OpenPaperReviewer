# Group B: Radiation and output power

### B-01: AC Josephson lines

**Check.** n = 1: 8.7 +/- 0.3 uV at 4 GHz and 17.2 +/- 0.3 uV at 8 GHz against h f/2e = 8.27 and 16.54 uV. The 4-5% offset is common to both and likely a voltage-gain or axis calibration; it should be stated. The colour bar (-250 to -230 dBm/Hz) does not match the Fig. 2 PSD values (2.5 fW/MHz = -176 dBm/Hz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Lines are linear and pass through the origin from 4 to 8 GHz; voltage scale reads 4-5% high.

### B-02: Harmonics to fourth order

**Check.** Fig. 1c shows n = 1-4; n = 4 is faint and intermittent but follows the expected slope on the positive branch.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Four lines at V = hf/2ne are visible.

### B-03: Harmonics attributed to non-sinusoidal CPR

**Claim (verbatim).** "The strong higher-harmonic content reflects the highly non-sinusoidal current–phase relation of the junction" (p. 4)

**Internal evidence.** No harmonic amplitudes are reported.

**Literature.** Refs. 22, 27-29 concern the current-phase relation in graphene and other junctions; they were not opened here.

**Alternatives.** Sinusoidal resistively shunted junction: v(t) = R(I^2 - I_c^2)/(I + I_c cos wt), whose n-th harmonic has amplitude 2V r^n with r = I_c R/(IR + V). For R = 0.9 Ohm, I_c = 2.6 uA and f1 = 1.25 GHz (V = 2.6 uV, the n = 4 line at 5 GHz), IR = 3.5 uV, r = 0.38 and the fourth harmonic is 20 log10(r^3) = -25 dB below the first. Nothing in the paper separates this from a skewed current-phase relation. The expression is derived here, not taken from a source.

**Standard practice.** P-9: compare measured harmonic power ratios with the sinusoidal prediction.

**Strongest reading.** Harmonics are observed; a skewed current-phase relation is possible but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Calibrated power of harmonics 1-4 against the sinusoidal-RSJ ratios r^(n-1) at the same bias.
- **Summary:** An overdamped junction with a sinusoidal current-phase relation also gives strong harmonics at these biases.

### B-04: Power scales as Ic squared

**Claim (verbatim).** "its radiation power scales with source current" (Abstract; p. 5; Fig. 2c)

**Internal evidence.** P/I_c^2 is about 5.9 at the lowest point, 8.1 near I_c^2 = 1.8 uA^2 and 6.55 at the top, against a line slope of about 7.1 fW/uA^2: within about 20% overall and 10% above 2 uA^2.

**Literature.** Voltage amplitude of an overdamped junction near I_b >> I_c is about I_c R. With R = 1 Ohm, I_c = 2.65 uA into 50 Ohm this gives about 65 fW, the same order as the 46 fW measured.

**Alternatives.** None competing.

**Standard practice.** P-21: no error bars.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** P follows a line through the origin in Ic^2 to within about 20% (10% above 2 uA^2).

### B-05: Power against impedance follows lumped model

**Claim (verbatim).** "and impedance as expected from a lumped-element circuit model" (Abstract; p. 5; Fig. 2f)

**Internal evidence.** Fig. 2f rises from 72 fW (0.9 Ohm) to 116 fW (3.0 Ohm), a factor 1.6. The fit is close to P = 68 fW + 5 fW/Ohm^2 x R^2. P at 0.9 Ohm (72 fW) also exceeds every value in Fig. 2c (at most 46 fW; other frequency and unstated shunt setting).

**Literature.** A current source I_c shunted by R and loaded by Z = 50 Ohm delivers P = I_c^2 R^2 Z / (2 (R + Z)^2), which goes to zero with R and grows about 10x from 0.9 to 3.0 Ohm (about 8.5x with the sinusoidal-RSJ amplitude at fixed frequency).

**Alternatives.** A series reactance X in the shunt branch would give P proportional to R^2 + X^2; the fit then needs X near 3.7 Ohm (about 0.12 nH at 5 GHz). That would be a lumped model, but the main text does not mention it, and X larger than R would matter for the circuit description. A linear estimate with I_c = 2.5 uA (I_c for Fig. 2f is not stated) gives P = I_c^2 (R^2 + X^2)/(2 Z) of about 900 fW at 0.9 Ohm, far above the 72 fW measured, so this explanation would also need a much smaller current or a further loss. A background or calibration offset is the other ordinary explanation.

**Standard practice.** P-2, P-23.

**Strongest reading.** Power increases smoothly with R_total by a factor of 1.6.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** The circuit model and parameter values of SI Fig. S2, with the fitted reactance checked against the layout.
- **Summary:** The model is only in missing supplement; the plotted fit keeps 68 fW at zero resistance, which a resistive model cannot.

### B-06: Linewidth depends on R, not Ic (spectra)

**Check.** Fig. 2e widths are about 22, 47 and 71 MHz at 0.9, 1.8 and 2.7 Ohm (digitized twice, agreeing to about 2 MHz); Fig. 3a changes only from 9.7 to 11.5 MHz with I_c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2e; Fig. 3a
- **Summary:** Spectra show the stated asymmetry.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
