# Group D

### D-01: No texture change in NF below 3 Vrms

**Check.** Asserted without images or a detection limit; the accompanying "dc change in φ is unmeasurably small, as predicted [27]" also has no Idc data here, and [27] could be read only as an abstract, which speaks of thresholdless reorientation by a normal field [C-006].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Show Idc versus V and micrographs in NF.
- **Summary:** Microscopy is stated but no images or numbers are shown.

### D-02: ω dominates in NF

**Internal evidence.** ω/2ω = 43 at 61 Hz and 63 at 101 Hz; Fig. 7 and 3 show the opposite ordering in SmZA and N (P-4). At high frequency both approach the floor.

**Alternatives.** An ω signal needs a linear torque and a static tilt (see D-09); the observation itself does not depend on that.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ω exceeds 2ω by 40 or more at low frequency in Fig. 4.

### D-03: Eq. 6 sufficient for NF

**Internal evidence.** A small 2ω indicates that the dielectric torque is weak relative to the linear one. It does not show that Eq. 6 with a uniform field V/d describes the data: its amplitude and phase disagree with Fig. 4 (D-05, D-07), and it gives no optical ω signal without a static tilt (D-09).

**Alternatives.** A screened, capacitance-limited rotation (B-02) is also linear in V.

**Strongest reading.** The dielectric torque is weak compared with the linear one, so Eq. 7 is not needed to explain which harmonic dominates. This does not show that Eq. 6 describes the measured amplitude and phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Eqs. 6, 8
- **Would settle it:** Fit amplitude and phase of one model to Figs. 4 and 5 with stated parameters.
- **Summary:** Weak dielectric torque is shown; that Eq. 6 describes the response is not.

### D-04: 2ω at least 100x below ω

**Check.** Digitised from the vector figure: at 61 Hz ω = 6.12e-3, 2ω = 1.44e-4 (43). At 10 kHz ω = 2.3e-5 with 2ω at the floor (about 2.5e-6, ratio about 9, noise-limited). At 981 Hz the ratio is 82. The 2ω points near 60 Hz scatter and may carry mains pickup, but the ratio is below 100 at 101 Hz and near 1 kHz too. The dominance of ω stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 and caption
- **Would settle it:** State the ratio with the noise floor.
- **Summary:** Ratio is 43 at 61 Hz and 63 at 101 Hz.

### D-05: φω decreases as 1/ω

**Internal evidence.** Fig. 4 alone does follow 1/f: f·φω = 0.37-0.39 rad·Hz from 46 Hz to 1 kHz (falling faster above about 3 kHz). Fig. 5, the same quantity in the same phase, gives slopes 1.11e-3, 0.98e-3 and 0.51e-3 rad/V at 100 Hz, 2.5 kHz and 15 kHz (1 : 0.88 : 0.46). Fig. 4 gives 1 : 0.039 : 0.0031. They differ by factors of about 23 and 150. A single voltage cannot reconcile them: the voltage implied by Fig. 4 / Fig. 5 slope is 3.4 V at 100 Hz (above the stated 3 Vrms maximum), 0.15 V at 2.5 kHz and 0.02 V at 15 kHz (P-12).

**Alternatives.** Different cell, temperature or voltage protocol between the figures; an extra 1/f factor in one processing chain (f·φω of Fig. 4 falls with frequency much as Fig. 5 and the phase inset do); mislabelled frequencies. The paper says frequency scans were made at constant V (p. 6) and that DIO followed the same process (p. 7), so a voltage varied along Fig. 4 is not an explanation the text offers; it gives no voltage or temperature for Fig. 4. Independently of Fig. 5, a causal linear response that falls as 1/f over more than a decade should lag by about 90° (gain-phase relation), against 0-20° in the inset.

**Strongest reading.** One of the two figures does not show the frequency response of the NF cell at fixed voltage; which one cannot be told from the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** Release the raw lock-in X, Y and Idc for Fig. 4 and re-plot Fig. 5 slopes at the same frequencies and conditions.
- **Summary:** Fig. 5 shows 0.88 of the 100 Hz response at 2.5 kHz; 1/f needs 0.04.

### D-06: High-frequency drop-off modelled by Eqs. 3 and 6

**Internal evidence.** For Eq. 6 the amplitude is flat below ωτd = 1 and ∝1/f only above, where the lag is near 90°. In Fig. 4 the 1/f range (46 Hz-1 kHz) has lags of 0-20°, and above 6 kHz f·φω falls (0.32 to 0.10), steeper than 1/f. In 5CB a 1/f tail is seen above about 6 kHz (C-02).

**Strongest reading.** Response falls at high frequency; the 1/f form is supported for 5CB only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Figs. 2, 4; Eq. 6
- **Would settle it:** Overlay calculated curves with stated τd on Figs. 2-4.
- **Summary:** Both fall at high f, but the NF spectrum does not follow Eq. 6.

### D-07: Phase lag as demonstration of Eq. 6

**Internal evidence.** The end points match a lagging response. A single relaxation has lag arctan(f/fc) and amplitude ∝ cos(lag). The lag implies fc from 0.5 kHz (101 Hz) through 2.7 kHz (1 kHz) to about 6 kHz (6-15 kHz), with a plateau near 20° from 300 Hz to 1 kHz. By the gain-phase relation a sustained lag of about 20° goes with amplitude falling roughly as f^-0.2 (about 0.6 per decade), not tenfold per decade as in Fig. 4 from 100 Hz to 1 kHz. Fig. 5 agrees with a single pole near 6 kHz (predicted 0.93 and 0.37; observed 0.88 and 0.46). The inset matches that pole above about 3 kHz, but not below, where its 10-20° lag exceeds the 1-10° the pole gives.

**Alternatives.** Two processes (for example ionic at low f, capacitance-limited polarisation rotation near kHz) would give a plateau. Eq. 6 itself, with τd = d²γ1/(π²K), gives τd near 1 s for d = 10 µm, γ1 = 1 Pa·s, K = 10 pN (assumed values), so a lag of 90° at all measured f.

**Strongest reading.** The optical response lags increasingly, reaching 90° near 40 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Eq. 6
- **Would settle it:** Fit phase and amplitude jointly with a stated τ and independent d, γ1, K.
- **Summary:** Lag runs 0 to 90°, but plateau and amplitude contradict Eq. 6.

### D-08: Linear voltage dependence in NF

**Check.** Nine voltages from 0.14 to 0.71 Vrms at 100 Hz, 2.5 kHz and 15 kHz lie on straight lines through the origin (the 100 Hz points scatter slightly). One cell; no repeats stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 is linear through the origin at three frequencies.

### D-09: Eq. 6 predicts linear optical response

**Internal evidence.** Eq. 8 depends on sin²θ and cos²θ, so for small angles φ(θ) = φ0 − a⟨θ²⟩. Eq. 6 gives θ = A(t) cos(πz/d) with A ∝ E0 sin(ωt − δ) and no static part. Then φ(t) ∝ A² ∝ E0² [1 − cos 2(ωt − δ)]/2: quadratic in the field and at 2ω. A signal at ω, linear in E, needs a static tilt θ0: θ² = θ0² + 2θ0θ1 + θ1². The model, the text and Eqs. 4-7 contain no θ0 (P-13).

**Alternatives.** Pretilt from rubbed polyimide, a dc bias, or an in-plane or twisted director state would each produce the observed ω signal. The paper measures none. Its remark that surfaces are never perfect (p. 6) is offered for the ω signal of 5CB only; a pretilt would rescue linearity, but it is not part of Eq. 6 or of the NF argument.

**Strongest reading.** The director amplitude in Eq. 6 is linear in E0; the measured optical linearity (D-08) is not predicted by the model as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 6, 8; p. 9-10
- **Would settle it:** Measure pretilt and add θ0 to the model; check that φω scales with θ0 and reverses when the rubbing or bias reverses it.
- **Summary:** Eq. 8 is even in θ, so Eq. 6 alone gives a signal ∝ E² at 2ω.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-09
- Registry changes made in this phase: none
