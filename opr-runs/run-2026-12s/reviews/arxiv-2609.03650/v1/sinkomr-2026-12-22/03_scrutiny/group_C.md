# Phase 3: Group C, Other devices and geometries

### C-01: double dot

**Claim (verbatim).** "Consistent noise levels are further observed in double QDs" (abstract; p. 5, Fig. 4(a,b))

**Internal evidence.** S1 = 0.76 µeV²/Hz, γ = 0.73, σδ = 3.53 µeV from one spectrum shown. 0.87 µeV/√Hz is inside the 0.41 to 2.24 band. σδ follows roughly from the fit.

**Literature.** Not needed.

**Alternatives.** Agreement by chance is likely with so wide a band; this limits the strength of the check, which is a compatibility check only.

**Standard practice.** Several spectra (P-19).

**Strongest reading.** The DQD value is compatible with the single-dot spread.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** The one DQD spectrum (0.87 µeV/√Hz) lies inside the single-dot distribution.

### C-02: resonator confirmation

**Claim (verbatim).** "confirmed using an independent superconducting resonator-based dispersive readout." (abstract; p. 5, Fig. 4(b-d))

**Internal evidence.** Fig. 4(b) shows a resonator spectrum with value at 1 Hz near the single-dot median. The calibration from resonator signal to detuning is not described. It is one spectrum on a different device, so it corroborates the order of magnitude and does not calibrate the transport method.

**Literature.** Ref. [44] [C-014] describes a BLG double dot coupled to a high-impedance resonator.

**Alternatives.** Coincidence within a band spanning a factor of 5 in amplitude.

**Standard practice.** Resonator calibration (P-5); same-device comparison.

**Strongest reading.** Two readout methods give noise of order 1 µeV/√Hz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-014
- **Summary:** A second device and readout give a value of the same order, inside the single-dot spread.

### C-03: agreement within uncertainty

**Claim (verbatim).** "agree well with those obtained from single and DQD transport measurements within experimental uncertainty" (p. 5)

**Internal evidence.** Text: S1 = 1.30 µeV²/Hz (1.14 µeV/√Hz). Vector reading: the diamond in Fig. 4(b) is at 1.48 µeV²/Hz and in Fig. 2 at 1.22 µeV/√Hz, which agree with each other and not with the text (14% in power). Exponents are 1.15 (resonator) and 0.73 (DQD). No uncertainty is stated for either.

**Literature.** Not needed.

**Alternatives.** A text or plotting error in one of the two values.

**Standard practice.** Uncertainties (P-3).

**Strongest reading.** Amplitudes agree within a factor of 2 in power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: Fig. 4(b); paper: Fig. 2
- **Would settle it:** Uncertainties on all three spectra and the correct resonator S1.
- **Summary:** No uncertainties are given, γ differs (1.15 against 0.73), and the plotted resonator point disagrees with the text value.

### C-04: weak correlation

**Claim (verbatim).** "The similarity in charge-noise amplitude of the DQD and the single QDs could indicate that the two individual QDs see only weakly correlated noise" (p. 5)

**Internal evidence.** Derivation: δ = µ1 - µ2 gives Sδ = S1 + S2 - 2ρ√(S1 S2). With S1 = S2 = 1.35 µeV²/Hz, ρ = 0 gives 2.7 µeV²/Hz. The measured 0.76 would correspond to ρ about 0.7 (resonator 1.30: about 0.5). Because single-dot values scatter over more than a factor of 10 in power and only one DQD spectrum is given, neither sign can be concluded.

**Literature.** Not needed.

**Alternatives.** Positive correlation; or two quieter dots than the median.

**Standard practice.** Simultaneous two-dot measurement, which the paper names.

**Strongest reading.** Correlation is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4(b)
- **Would settle it:** Simultaneous noise measurement on both dots and their cross-spectrum.
- **Summary:** Uncorrelated dots of median noise would double the detuning power; the measured value is about half the single-dot median.

### C-05: TMD, no measurable increase

**Claim (verbatim).** "reveals no measurable charge noise increase in weakly proximitized QDs." (abstract; p. 5, Fig. 4(f))

**Internal evidence.** Sixteen charge states in Fig. 4(f) have median S1 = 2.6 µeV²/Hz (vector reading), and the plotted TMD median star is 3.6 µeV²/Hz (1.9 µeV/√Hz, as in Fig. 2), against a pristine 1.35: a ratio of 1.9 to 2.6 in power, 1.4 to 1.6 in amplitude. The text gives no TMD number. The points lie mostly inside the pristine 10-90 band, and sweeps on the pristine device alone differ by a factor of up to about 9, so such a ratio cannot be resolved with one device each.

**Literature.** Not needed.

**Alternatives.** Device-to-device variation could hide or create a factor of 2. Authors could reply that "no measurable" is literally right: a rank test of the 16 TMD points against the 85 pristine points gives p about 0.2 (points not independent). The wording still states no resolution, and p. 7 says "significant".

**Standard practice.** Several devices per type or a stated upper bound (P-19, P-20).

**Strongest reading.** One weakly proximitized device shows noise within the pristine spread, with a median higher by up to about 2.6 times in power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f); paper: Fig. 2
- **Would settle it:** A stated TMD median with uncertainty and an upper limit on the ratio from several devices of each type.
- **Summary:** The TMD median is about 2 to 2.6 times the pristine value in power; the data exclude only larger changes.

### C-06: TMD does not inherently degrade

**Claim (verbatim).** "These measurements indicate that introducing a TMD layer does not inherently degrade the low-frequency charge stability of BLG quantum dots. The weakly proximitized BLG layer appears effectively decoupled from additional electrostatic disorder" (p. 5)

**Internal evidence.** Only the weakly proximitized layer of one device was measured, so layer decoupling is not compared with the strongly proximitized layer.

**Literature.** Refs. [7], [8] were not opened.

**Alternatives.** A moderate penalty below the resolution (C-05).

**Standard practice.** Measurement in both layers.

**Strongest reading.** A WSe2 layer need not raise the noise by an order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f)
- **Would settle it:** Noise in both layers of the same device.
- **Summary:** One device shows no order-of-magnitude penalty; decoupling is not tested.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
