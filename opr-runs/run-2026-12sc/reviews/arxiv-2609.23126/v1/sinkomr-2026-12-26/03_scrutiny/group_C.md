# Group C: Compression and probe-power dependence

### C-01: 1 dB compression at −101 dBm

**Claim (verbatim).** "…a 1 dB compression point of -101 dBm…" (p. 3)

**Internal evidence.** Fig. 2c, path: G^B is 1 dB below its low-power value at −99.8 dBm and 1 dB below its maximum at −100.6 dBm, so the curve agrees with the number. How the power axis was referred to the S-TWPA input (line attenuation, its uncertainty) is not described. The low-power G^B in Fig. 2c is 27.5 dB at 5.503 GHz, while Fig. 2a gives 29.3–29.6 dB at 5.50–5.505 GHz.

**Literature.** A 1632-SNAIL device from the same programme compresses at −100 dBm input for 20 dB gain [C-001]; [29] finds output power at compression roughly constant with gain [C-003]. Near 5.5 GHz G^L ≈ 16 dB, so the L-TWPA input compression would be near −96 dBm. With G^S ≈ 14 dB there (Fig. 2a) and 2–3 dB assumed interstage loss, the cascade input point would be near −107 to −108 dBm. The paper's −101 dBm is about 6 dB higher. This is an estimate: the devices, bias and frequency of [8] may differ, and it shifts dB for dB with each assumption.

**Alternatives.** Power calibration offset of several dB; an L-TWPA with much higher compression power than [8]; larger interstage loss. None is measured.

**Standard practice.** State the input-line calibration and measure each stage's compression alone (P-3, P-14).

**Strongest reading.** On the paper's power scale the cascade gain is 1 dB down near −100 dBm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2c; C-001; C-003
- **Would settle it:** the input-line attenuation calibration, and compression of the L-TWPA alone at this bias.
- **Summary:** The curve gives the number, but the absolute power scale is undocumented and sits awkwardly with the second stage's expected compression.

### C-02: initial gain rise under 0.5 dB

**Check.** Path: G^B rises 0.3 dB. [40] (Fig. 6) shows a rise of transmission with power with the TWPA pumped, about 0.6 dB as read from the plot, attributed there to two-level systems [C-008]; the paper's "∼1 dB" is generous, but the comparison keeps its direction. The text calls the plotted G^B "GS".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-008
- **Summary:** The rise is as stated.

### C-03: SNR keeps improving past the gain maximum

**Check.** Path: ΔSNR^B rises from 18.55 to 19.47 dB, peaking at −105 dBm, a few dB above where G^B turns over (about −108 dBm). Single trace, no uncertainty given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 2c.

### C-04: non-reciprocal noise transfer hypothesis

**Claim (verbatim).** "we hypothesize non-reciprocal noise power transfer around the probe frequency against the noise around the pump frequency, which leads to apparent improvement in TSSys…" (p. 8–9)

**Internal evidence.** None beyond Fig. 2c. No model, predicted size or spectrum. The text names T^S_Sys while Fig. 2d plots T^B_Sys.

**Literature.** None cited.

**Alternatives.** Compression of the amplified noise at the second stage, so that the output noise floor drops faster than the probe gain; bias or pump change under a strong tone. Neither is excluded.

**Standard practice.** A stated mechanism with a distinguishing measurement (P-5).

**Strongest reading.** The SNR rise is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8–9
- **Would settle it:** noise spectra around the probe and across the band against probe power, with an estimate of the effect.
- **Summary:** Too vague to test as written; offered as a hypothesis.

### C-05: two-level-system saturation

**Claim (verbatim).** "Partially, this improvement can also be assigned to the saturation of the two-level systems present in the device medium at the strong applied monochromatic tone frequencies [42]." (p. 9)

**Internal evidence.** None; no temperature or detuning dependence.

**Literature.** In another TWPA setup, [40] reports that the amplifier saturated before the two-level systems could be saturated while keeping optimal gain [C-008], which argues for testing rather than assuming this.

**Alternatives.** Noise compression (C-04).

**Standard practice.** Temperature and tone-detuning dependence (P-5).

**Strongest reading.** It is one possible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-008
- **Would settle it:** the probe-power dependence at several temperatures.
- **Summary:** No measurement isolates it.

### C-06: system noise approaches the quantum limit at −103 dBm

**Claim (verbatim).** "Fig. 2 d), which shows how the system noise approaches the quantum limit close to Pprobe = −103 dBm." (p. 9)

**Internal evidence.** Fig. 2d, path: T^B_Sys falls from 0.415 K to 0.30 K near −104 dBm. It should follow from ΔSNR^B in Fig. 2c as T_off/ΔSNR^B with a constant pumps-off noise T_off. It does not. At −100 dBm ΔSNR^B equals its low-power value (18.48 against 18.55 dB), yet T^B_Sys is 0.330 K against 0.415 K. The product T^B_Sys × ΔSNR^B is 29.8 K at low power, 25.5 K at −103 dBm and 21.2 K at −96 dBm, a change of 1.5 dB. The dashed line labelled ħω + T_HEMT/G implies T_HEMT rising from 4.2 to 10.3 K across the sweep. The text says the value comes from Eq. 2, whose probe-power-dependent inputs are not shown.

**Literature.** Not needed for the inconsistency.

**Alternatives.** A different formula or data set behind Fig. 2d; the paper gives none. Also, noise inferred under a tone that is compressing the amplifier is not its small-signal noise temperature.

**Standard practice.** State the formula and inputs (P-6, P-9).

**Strongest reading.** The measured SNR improvement is about 1 dB larger near −105 dBm than at low power, which would lower an inferred noise from about 0.41 K to about 0.34 K, not 0.30 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 2d, p. 8–9
- **Would settle it:** the formula and the probe-power-dependent inputs used for Fig. 2d.
- **Summary:** Fig. 2d cannot be obtained from Fig. 2c.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
