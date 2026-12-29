# Group E: Self-oscillation

### E-01: Comb-like sidebands at higher power

**Check.** Fig. 4b: none at −20 dBm, evenly spaced lines at −18 dBm (about 8 MHz) and −16 dBm (about 12.4 MHz), probe off. Fig. 4a shows them for two of four pump frequencies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Evenly spaced sidebands appear above a power threshold.

### E-02: kHz linewidths and a 1 Hz pump line

**Claim (verbatim).** "The peaks have finite linewidths in the kHz range, different from the peak at fpump whose linewidth is equal to the microwave source of around 1 Hz." (p. 7)

**Internal evidence.** The methods fix the SA resolution bandwidth at 1 kHz, so no width below about 1 kHz can be measured; no narrow-span trace is shown (P-8).

**Literature.** Not needed.

**Alternatives.** "1 Hz" may be a source specification.

**Standard practice.** A narrow-span, low-RBW trace.

**Strongest reading.** The sidebands are broader than the pump line at the settings used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Methods
- **Would settle it:** narrow-span spectra of pump and sideband.
- **Summary:** A 1 Hz width cannot be resolved with the stated 1 kHz resolution bandwidth.

### E-03: Self-oscillation confirms power gain in the kinetic-inductance resonator

**Claim (verbatim).** "The self-oscillation phenomena confirms the existence of power gain in the nonlinear kinetic inductance superconducting resonator even when the resonator mode is hybridized with the magnon mode." (p. 7)

**Internal evidence.** An oscillation needs gain exceeding loss at some frequency. Its origin is not identified, and the paper leaves the quantitative analysis out of scope.

**Literature.** The paper's reference 41 attributes self-sustained modulation in an NbN stripline resonator with a microbridge to a thermal instability [C-005].

**Alternatives.** Thermal (hot-spot) self-modulation; a magnon instability. Neither is excluded; no H = 0 data above −22 dBm are shown.

**Standard practice.** Power and frequency maps against a Kerr model and a thermal model; time-domain data (P-5).

**Strongest reading.** The pumped hybrid system has an instability that feeds sidebands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 4; C-005
- **Would settle it:** the same measurement at H = 0 and a comparison of thresholds and spacing with Kerr and thermal models.
- **Summary:** An instability is shown; its origin in kinetic-inductance gain is not separated from thermal effects.

### E-04: Probe-induced mixing lines

**Check.** Read from Fig. 4c: the extra lines sit at the probe frequency plus or minus multiples of the sideband spacing (for example 4.3222 and 4.3465 GHz at −16 dBm, 4.3263 and 4.3422 GHz at −18 dBm) and at mirror positions about the pump, within about 0.3 MHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The added lines fit mixing of the probe with the sidebands.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
