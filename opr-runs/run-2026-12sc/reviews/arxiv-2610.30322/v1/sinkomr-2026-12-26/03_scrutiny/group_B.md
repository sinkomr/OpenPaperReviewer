# Group B: Uncoupled resonator

### B-01: Four-wave mixing and frequency pulling

**Check.** Fig. 2h shows an idler at 2 fpump − fprobe (4.3407 GHz for 4.3403 and 4.3399), Fig. 2d,e the crossed probe and idler lines, and Fig. 2b,i a pull of about 1.5 MHz. Fig. 2g is the off-condition without idler (P-4).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Idler at the expected frequency, pulling, and an off-condition without idler.

### B-02: 7 dB gain as defined

**Claim (verbatim).** "The gain, defined as the peak difference of the transmitted probe signal between the on-resonance and off-resonance cases, is maximized to 7 dB at fpump = 4.3403 GHz" (p. 4)

**Internal evidence.** Fig. 2b: peaks of −93 dBm (case 2, at 4.3399 GHz) and −100 dBm (cases 1 and 4, at 4.3414 GHz). The difference reads 7 dB (± 1). "Maximized" covers the two pumped settings shown (7 and 3 dB).

**Literature.** The resonant KIPA used as benchmark states its insertion loss (about 7 dB in transmission) and calibrates its line losses [C-001]; this paper's reference is the pump-off resonance peak, with no through level.

**Alternatives.** Pulling alone moves a peak without raising it, unless a background interferes with it. The idler in Fig. 2h lies above the pump-off peak (about −95 against −100 dBm), which pulling and interference do not produce. From the idler, the signal gain expected for a degenerate-band parametric amplifier, 1 + 10^0.5 ≈ 4.2 (6 dB), agrees with 7 dB within the reading error. At the probe frequency of 4.3399 GHz the pump-on/off ratio is about 25 dB, mostly from pulling, so the peak-to-peak definition is the more conservative one.

**Standard practice.** Gain referred to a calibrated input or through level (P-10), a probe-power series (P-14) and an uncertainty (P-2). The paper gives its definition openly.

**Strongest reading.** With the stated definition, the pumped peak is 7 dB above the pump-off peak. This is not net gain of the device (see D-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The peak-to-peak difference reads 7 dB, and the idler level is consistent with parametric gain of that order.

### B-03: Gain independent of probe power

**Check.** No probe power is stated and no series is shown (P-14).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** gain against probe power, with the power at the chip.
- **Summary:** No data or probe power is given.

### B-04: Gain saturates above −22 dBm

**Check.** No gain against pump power is shown below or above −22 dBm at the uncoupled resonator. Fig. 4 is at H = −1.3021 kOe and has no gain measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 4
- **Would settle it:** gain and pull against pump power up to the onset of self-oscillation at H = 0.
- **Summary:** The pump-power dependence is described but not shown.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
