# Phase 3: group F, Pseudo-S21 measurement

### F-01: Source harmonics probe the device linearly

**Claim (verbatim).** "Every harmonic is therefore an additional probe of the transfer function, a direct consequence of linearity and superposition." (App. B)

**Internal evidence.** App. B applies 14 dBm (25 mW) to the launching transducer. Peak current on a matched line of impedance Z is sqrt(2P/Z): 32 mA at 50 Ohm, about 4 mA at 3 kOhm (estimated from L_k, a ~0.26 um width read from Fig. 4b and the quoted epsilon_eff). Fig. 4c switches near 18 uA. Staying below it at 3 kOhm needs less than about -33 dBm at the chip, 47 dB under the stated level; no attenuation is reported. The wire would then be resistive (megaohms, Fig. 4c compliance), and the response power-dependent.

**Literature.** Not needed.

**Alternatives.** Unreported loss of more than 45 dB between source and chip, or 14 dBm being a source setting before attenuators; the text says applied to the transducer.

**Standard practice.** Response versus drive power, with the chip-plane power stated.

**Strongest reading.** The sweep records what reaches the analyser from the assembly at high drive; it is not a linear superconducting-state transfer function.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B; paper: Fig. 4c
- **Would settle it:** Power sweep from well below -40 dBm, with the line attenuation measured.
- **Summary:** The stated 14 dBm drive far exceeds what an 18 uA nanowire can carry while superconducting.

### F-02: Pseudo-S21 agrees with VNA S21

**Claim (verbatim).** "which shows excellent agreement with the VNA-measured S21 measurement." (Sec. V, App. B)

**Internal evidence.** Fig. 7 peaks near 3.2, 5.6, 8.0, 12.0, 15 and 18 GHz. Fig. 5c has strong peaks at 3.14, 8.13 and 11.99 GHz and a weaker one at 5.56 GHz, so all four Fig. 7 peaks in the VNA range match within 0.2 GHz; the Fig. 5c peak at 10.7 GHz is missing in Fig. 7, and 15 and 18 GHz lie outside the VNA range. The scores are peak votes spread with sigma = 0.4 GHz, and are not overlaid on S21.

**Literature.** Not needed.

**Alternatives.** Both measurements share cables, board, bonds and tapers, so agreement cannot separate acoustic from electrical features. The drive level (F-01) differs from the VNA's unstated one.

**Standard practice.** Overlay of unsmoothed data and a null measurement.

**Strongest reading.** Four transmission features appear in both measurements (App. B, Fig. 7; Fig. 5c). That agreement in position stands; 'excellent' is not quantified. That neither measurement separates acoustic from electrical features is carried by G-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Fig. 5c
- **Would settle it:** Overlay the two on one axis with a control.
- **Summary:** Four peak positions match; amplitudes are not compared and one VNA peak is missing.

### F-03: Harmonic agreement identifies true transmission

**Claim (verbatim).** "agreement across harmonics is used to identify true transmission." (App. B)

**Internal evidence.** Each harmonic is normalized to its own maximum; source harmonic levels versus frequency and the chain response are not divided out. No noise floor or through trace is shown.

**Literature.** Not needed.

**Alternatives.** Cable, board or analyser structure is correlated across harmonics by construction.

**Standard practice.** Run the same scoring with a through line.

**Strongest reading.** The score marks frequencies where the whole chain passes harmonics well.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B
- **Would settle it:** Apply the scoring to a through or dummy device.
- **Summary:** Fixed features of the setup also recur at the same absolute frequency in every harmonic.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
