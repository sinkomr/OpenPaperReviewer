# Group C: Junction uniformity and SQUID noise

### C-01: R(T) widths and tails

**Claim (verbatim).** "The normalized R(T ) characteristics of junctions J1–J3 exhibit distinct transition widths and resistive tails" (p. 4-5)

**Internal evidence.** Fig. 4a shows tails below each main step, extending to about 80-83 K, and onsets differing by about 1.5 K. The main-step widths look alike by eye and no width is quoted. The traces are offset with no resistance scale.

**Literature.** Not needed.

**Alternatives.** Differences in Tc between chips or films.

**Standard practice.** Quote widths by a stated criterion (P-3).

**Strongest reading.** All three have resistive tails; their transition temperatures differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** 10-90% widths from the data.
- **Summary:** Tails are visible; differing widths are not quantified.

### C-02: Ic(B) patterns

**Claim (verbatim).** "The present patterns are consistent with spatially heterogeneous supercurrent transmission" (p. 5)

**Internal evidence.** Fig. 4b patterns differ in first-minimum field (about ±3.5, ±4.8, ±5.5 G) and have side lobes that are uneven and, for J1, high relative to the central peak. The wording is "consistent with", and the paper lists other causes and says it does not reconstruct channels.

**Literature.** The Ic(B) to current-density relation is standard [C-017]. Flux focusing sets the field period in thin-film grain-boundary junctions, so differing periods can also reflect width [C-018].

**Alternatives.** Listed by the paper itself (flux focusing, misalignment, faceting, finite length).

**Standard practice.** Junction widths and zero baseline; optional for this weak statement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-017
- **Summary:** A cautious consistency statement that the traces allow.

### C-03: DC-bias excess noise

**Check.** Fig. 4c: all five spectra fall with frequency over most of 10 Hz-1.6 kHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in all five spectra.

### C-04: effect of AC bias

**Claim (verbatim).** "Alternating-current operation flattens the spectrum and suppresses the low-frequency contribution" (p. 5)

**Internal evidence.** At 100 Hz AC is lower than DC by about 1.5 to 3.7 times for S1-S5, and spectra are flat above about 50 Hz. At 10 Hz S1 is not lower (about 115 uPhi0/rtHz against about 105) and S5 is unchanged (about 240 against 250). At 1 kHz S5 is higher with AC (about 31 against 23).

**Literature.** Bias reversal against critical-current noise is established [C-007]. The abstracts of refs 24 and 25 concern cooling-field vortex noise and high-frequency ac-bias electronics [C-005, C-006].

**Alternatives.** The residual rise below 30 Hz may be vortex motion, a separate source from the critical-current noise that read-out schemes remove [C-007].

**Standard practice.** State ac-bias frequency and scheme (P-17).

**Strongest reading.** AC bias flattens and lowers the spectra between a few tens of hertz and several hundred hertz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, d
- **Would settle it:** spectra to 1 Hz with the bias scheme stated.
- **Summary:** True at mid frequencies; not at 10 Hz for two devices.

### C-05: 40 fT/rtHz

**Claim (verbatim).** "The best device reaches a field-noise level of 40 fT Hz−1/2 at liquid-nitrogen temperature." (p. 5)

**Internal evidence.** S1 under AC bias is flat at about 7 uPhi0/rtHz above about 40 Hz, which on the right axis is about 41 fT/rtHz. Below 40 Hz it rises to about 115 uPhi0/rtHz (about 0.7 pT/rtHz) at 10 Hz. The abstract and text give no frequency. From the two axes (100 fT at 17 uPhi0), the effective area is A = S_Phi^0.5 / S_B^0.5 = 17e-6 x 2.07e-15 Wb / 1.0e-13 T = 3.5e-7 m^2 = 0.35 mm^2. A bare micrometre-scale loop as drawn in Fig. 1c has an area of order 1e-5 to 1e-3 mm^2, so a large coupled pickup structure is needed; none is described, nor is how the field scale was calibrated (P-4, P-17). One effective area is applied to all five devices on a shared axis.

**Literature.** A directly coupled magnetometer with an 8.6 x 9.2 mm pickup loop has A_eff of 0.28-0.36 mm^2 and 44 fT/rtHz at about 78 K [C-001], so the value is achievable and not anomalous.

**Defence.** Fig. 4d shows the whole spectrum with a flux and a field axis, so the sentence is true of the plotted white level. The text gives no frequency, pickup geometry or calibration for it.

**Alternatives.** An error in the flux-to-field factor would rescale every field value; nothing in the paper checks it.

**Standard practice.** Give geometry, calibration, shielding, temperature, bias scheme and the frequency band (P-17, P-18).

**Strongest reading.** One device (S1) has a flux-noise floor of about 7 uPhi0/rtHz above about 40 Hz with AC bias; the 40 fT figure holds if the undisclosed effective area is right.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Methods
- **Would settle it:** SQUID and pickup-loop geometry, the measured effective area and spectra down to 1 Hz.
- **Summary:** A white-noise floor above about 40 Hz with unstated geometry and field calibration.

### C-06: junction variability linked to SQUID spread

**Claim (verbatim).** "Together, these measurements connect junction-level variability with the broader spread in circuit-level SQUID performance" (p. 5)

**Internal evidence.** Junctions J1-J3 and SQUIDs S1-S5 have no stated relation; no SQUID has junction parameters, widths or sites. The same sentence says a device-by-device correlation with wAFM remains to be established.

**Literature.** None.

**Defence.** The same sentence ends "while a direct device-by-device correlation with wAFM remains to be established" (p. 5), and the Conclusions do not use the junction-to-SQUID link. Dropping or weakening the sentence leaves every conclusion standing.

**Alternatives.** SQUID spread can come from inductance, film quality, vortices or readout.

**Standard practice.** Junction parameters of the same SQUIDs.

**Strongest reading.** Both junctions and SQUIDs vary from device to device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 and p. 5
- **Would settle it:** wAFM, Ic, Rn and noise for the same SQUIDs.
- **Summary:** No measurement joins the junctions to the SQUIDs.

### C-07: competitive noise

**Claim (verbatim).** "The noise achieved is competitive with established low-noise HTS SQUIDs" (p. 5)

**Internal evidence.** Only S1 (C-05).

**Literature.** The review by Koelle et al. gives magnetometer white noise as low as 10 fT/rtHz, increasing typically to 30 fT/rtHz at 1 Hz [C-007], far below S1's level at 10 Hz. A YBCO magnetometer with bias reversal reached 32 fT/rtHz white with a 2 Hz 1/f corner (abstract; temperature not stated there) [C-002]; at about 78 K, 44 fT/rtHz averaged over 1-10 kHz [C-001]; about 100 fT/rtHz on a small chip [C-009]. Refs 27, 28 and 30 report devices at 4.2 K, which are not comparable [C-008, C-010, C-011]; the text of ref 29 was not available (metadata gives an rf SQUID). So the white level is in the published range, but S1's low-frequency rise begins near 40 Hz against 2 Hz in [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Compare at the same temperature and frequency, with chip size.

**Strongest reading.** S1's white level above 40 Hz is comparable with published liquid-nitrogen-range magnetometers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-001; C-002; C-007
- **Would settle it:** a table comparing 1 Hz-1 kHz noise, temperature and pickup size.
- **Summary:** Comparable only in white noise, not at low frequency; several references are 4.2 K devices.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
