# Group E: Quantitative analysis of decoupled and dressed resonances

Re-read before this group: Sec. 5 pp. 13-15, Fig. 6 (page image viewed and enlarged at 220 dpi), Eq. (7), Table 3; references [44] and [45].

Values read from the enlarged Fig. 6 (approximate, ±5% of the axis span): Fig. 6a decoupled Δf/f0 peaks at ≈+0.065 × 10⁻⁵ near 600-700 mK, falls to ≈+0.04 × 10⁻⁵ at 1 K, ≈−0.04 and ≈−0.07 × 10⁻⁵ at ≈1.2 and ≈1.4 K; decoupled Δ(1/QL) ≈+0.04 × 10⁻⁵ up to 1 K, then ≈−0.15 to −0.19 × 10⁻⁵ at 1.2-1.6 K. Fig. 6b dressed Δf/f0 ≈ −0.99 × 10⁻⁵ at ≈1.0 K and ≈−1.37 × 10⁻⁵ at ≈1.25 K (last point); dressed Δ(1/QL) ≈ −2.2 × 10⁻⁵ at ≈1.0 K and ≈−2.95 × 10⁻⁵ at ≈1.25 K. The dressed data in Fig. 6b end at about 1.25 K.

### E-01: Circle fits for frequency and loaded Q

**Check.** The circle-fit method of [44] is an established algebraic fit of complex S21 for notch-type resonators, with calibration of cable delay and environment [C-011]. Using it for both data and simulation (S3) is consistent. The fit gives loaded and internal Q; the paper reports QL changes, which is appropriate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: −60 dBm corresponds to 4-8 photons

**Claim (verbatim).** "The readout power is −60 dBm at the output of the vector network analyser, corresponding to a resonator occupancy of approximately 4–8 photons." (Sec. 5, p. 13)

**Internal evidence.** No derivation. The input line has 60 dB of attenuators (S1) plus unstated cable loss and the power combiner (S2). With QL = 6.4 × 10⁴ and Qi = 1.45 × 10⁶ (Table 3), the coupling Q is about 6.7 × 10⁴, so n = 2QL²P/(Qc ħωr²) would be ≈880 photons for −120 dBm at the chip and ≈9 photons for −140 dBm. The quoted 4-8 photons therefore implies ≈80-83 dB of total loss between VNA and chip (−140 to −143 dBm at the chip), about 20-23 dB more than the attenuators. That is plausible but not stated: the number rests on an unstated line loss. No ac-Stark-shift calibration is shown.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Photon number is usually calibrated from the qubit's ac Stark shift or from a measured line attenuation (P-32).

**Strongest reading.** The dressed resonance was measured at low power, well below the punchout power (≈−13 dBm at 50 mK); the photon number is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 13, S1, Table 3
- **Would settle it:** an ac-Stark-shift calibration of n against VNA power, or the measured input-line attenuation.

### E-03: Decoupled changes an order of magnitude smaller

**Check.** At ≈1 K the dressed |Δf/f0| (≈0.99 × 10⁻⁵) is ≈25 times the decoupled (≈0.04 × 10⁻⁵), and the dressed |Δ(1/QL)| (≈2.2 × 10⁻⁵) ≈50 times the decoupled. At ≈1.2-1.25 K the ratios are ≈20-35 for frequency and ≈15-20 for loss. "Approximately an order of magnitude" holds or understates.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Resonator-qubit interaction dominates the dressed response

**Claim (verbatim).** "We therefore identify the temperature dependence of the resonator-qubit interaction as the dominant contribution to the observed response in the dressed resonance." (Sec. 5, p. 13)

**Internal evidence.** E-03. The decoupled resonance is the natural control for the bare resonator (P-7), measured in the same sweep.

**Literature.** Not needed.

**Alternatives.** The decoupled resonance is measured at 0 dBm, where two-level-system loss is saturated, while the dressed one is at −60 dBm, where it is not. So TLS loss that is present only at low power is missing from the control. But unsaturated TLS loss falls with temperature (as tanh(hf/2kT)), so it would make Δ(1/QL) positive, the opposite sign to the observed increase in loss. TLS frequency shifts are largely power-independent and are therefore in the control. Neither alternative can produce the observed size or sign.

**Standard practice.** A low-power bare-resonator reference (for example a resonator with no qubit on the same chip) would remove the power difference; it is optional here given the sign argument.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-b

### E-05: Decoupled Q drop at 1-1.2 K from Al bondwires going normal

**Claim (verbatim).** "The decoupled Q-factor exhibits a sharp decrease between 1 K and 1.2 K. This behaviour is likely the result of Al bondwires transitioning to their normal state, thereby introducing additional loss into the system." (Sec. 5, p. 13)

**Internal evidence.** Fig. 6a shows the step in Δ(1/QL) from ≈+0.04 to ≈−0.15 × 10⁻⁵ between ≈1 and ≈1.2 K, and the decoupled frequency drops at the same place. The coincidence with the Tc of Al (1.2 K, Table 1) is real. No test of the bondwire hypothesis is shown (for example a device bonded differently, or the feedline transmission baseline).

**Literature.** Not needed.

**Alternatives.** Any Al in the circuit (bondwires, or Al in the package) would show the same coincidence; the Al layers of the junction are proximitised and would not. Nothing distinguishes bondwires from other Al.

**Standard practice.** Hedged wording ("likely") is appropriate for an untested attribution.

**Strongest reading.** The decoupled loss steps up near the Tc of Al, consistent with some Al part of the circuit going normal; that it is the bondwires is a plausible guess.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Table 1
- **Would settle it:** the same measurement with Nb or Cu bonds, or the off-resonance feedline transmission across 1.2 K.

### E-06: Decoupled turnover from TLS plus quasiparticle contributions

**Claim (verbatim).** "This behaviour is consistent with the frequency-shift model of Ref. [45], which decomposes the total detuning into TLS-induced and quasiparticle-induced contributions ... The observed turnover is attributed to the interplay between these two mechanisms, with the quasiparticle-induced contribution becoming increasingly important at elevated temperatures." (Sec. 5, p. 13)

**Internal evidence.** Fig. 6a shows the rise and turnover; no fit to the model of [45] is shown and no parameters are given. The resonator material is not stated explicitly; the device description implies Nb. For Nb (Δ ≈ 1.40 meV), thermal quasiparticle effects scale as e^(−Δ/kT): e^(−16.2) ≈ 9 × 10⁻⁸ at 1 K. Even with a kinetic-inductance fraction of 1 that is two to three orders of magnitude short of the ≈2.5 × 10⁻⁷ fall in Δf/f0 that has already happened between ≈650 mK and 1 K.

**Literature.** [45] does decompose the shift into a TLS term and a quasiparticle term (their Eqs. 4-6) [C-012]; its resonators are tantalum, measured at temperatures where quasiparticles in Ta matter.

**Alternatives.** The rising part is the familiar TLS frequency shift. For the turnover below 1 K, Nb quasiparticles are too few; Al in the circuit (E-05), or residual dressing by the thermally excited qubit at 0 dBm, are not excluded.

**Standard practice.** A fit of the [45] model with physically reasonable parameters (P-34, P-40).

**Strongest reading.** The rise below ≈650 mK is consistent with a TLS shift; the turnover is observed but its cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; C-012
- **Would settle it:** a fit of Eqs. (4)-(6) of [45] to Fig. 6a with the fitted gap and kinetic-inductance fraction reported.

### E-07: Bose-Einstein fit, R² = 0.991, ffit = 9.3 GHz

**Claim (verbatim).** "the fit provides a good description of the frequency detuning data with an R2 value of 0.991, with a best-fit frequency ffit = 9.3 GHz. Constraining ffit to the resonator frequency fr = 5.77 GHz still yields R2 = 0.985." (Sec. 5, p. 15)

**Internal evidence.** In Fig. 6b the dashed curve passes through the blue crosses from 50 mK to ≈1.25 K with no systematic deviation visible; the reported R² values cannot be recomputed without the data (P-1) but are consistent with the figure. No uncertainty on ffit or A is given (P-46), residuals are not shown (P-43), and the fit is unweighted least squares (P-42). The data used stop at ≈1.25 K, not 2 K.

**Literature.** Not needed for a fit result.

**Alternatives.** Not applicable to the fit result itself; what it means is E-08 and E-09.

**Standard practice.** Parameter uncertainties and residuals are expected (P-43, P-46); they do not change that the fit describes the data.

**Strongest reading.** As written, over 50 mK to ≈1.25 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b, Eq. (7)

### E-08: The detuning follows the thermal occupation of a bosonic mode

**Claim (verbatim).** "The close agreement between the measured points and the best-fit curve indicates that the temperature dependence of the extracted dressed detuning follows the thermal occupation of a bosonic mode." (Sec. 5, p. 15)

**Internal evidence.** Eq. (7) has two free parameters for a smooth, monotonic data set. The paper's own test shows weak discrimination: with ffit fixed at 5.77 GHz R² falls only from 0.991 to 0.985. No other functional form (a Boltzmann factor e^(−hf/kT), a two-level population 1/(e^(hf/kT)+1), a transmon multilevel population) is compared (P-44). Above ≈1 K these forms differ, but with a free amplitude and data ending at 1.25 K the fit cannot tell them apart without residuals and uncertainties.

**Literature.** Not needed.

**Alternatives.** Any thermally activated process with an energy scale of ≈0.3-0.45 K (hf/kB for 5.77-9.3 GHz) fits equally. The physical candidates (resonator photons at fr, transmon excitation at fq) are both bosonic or near-bosonic, which is why the conclusion is not wrong in spirit, but it is not singled out by the fit.

**Standard practice.** A model comparison criterion and parameter uncertainties (P-41, P-44).

**Strongest reading.** The dressed detuning follows a thermally activated form with a characteristic frequency of several GHz; that it is specifically a Bose-Einstein occupation of one bosonic mode is not established by the fit.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 15, Fig. 6b
- **Would settle it:** fits of competing forms over the full range to 2 K, with residuals and a stated comparison criterion.

### E-09: ffit is close to fq

**Claim (verbatim).** "The fitted value of ffit is close to the measured qubit transition frequency fq = 8.755 GHz." (Sec. 5, p. 15)

**Internal evidence.** 9.3 GHz is 6% above 8.755 GHz. No uncertainty on ffit is given, and the paper's own fixed-frequency fit at fr = 5.77 GHz gives R² = 0.985, so values from below 6 to above 9 GHz describe the data nearly equally well. The simulation gives 9.97 GHz (F-03), 14% above fq. "Close" is numerically true but its significance, which the paper uses to link the response to the qubit, is not shown.

**Literature.** Not needed.

**Alternatives.** ffit is a free parameter correlated with A; closeness to fq may be coincidence within a broad minimum.

**Standard practice.** A confidence interval on ffit (P-41, P-46).

**Strongest reading.** The best-fit value lies within 6% of fq, but the fit does not exclude ffit = fr.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 15, Fig. 6b, Fig. 6c
- **Would settle it:** the profile of R² (or χ²) against ffit, giving a confidence interval.

### E-10: Δ(1/QL) follows the same Bose-Einstein curve, R² = 0.976

**Claim (verbatim).** "the change in the inverse Q-factor of the dressed resonance likewise closely follows the Bose-Einstein occupation with an R2 value of 0.976 with respect to ffit = 9.3 GHz from the detuning data." (Sec. 5, p. 15)

**Internal evidence.** Red circles in Fig. 6b lie on the dashed curve when read against the right-hand axis (scaled so that −3.0 on the right matches about −1.45 on the left). Only the amplitude is free once ffit is fixed, so R² = 0.976 is a real shape test. Abstract wording ("Bose-Einstein-like") matches.

**Literature.** Not needed.

**Alternatives.** As E-08 for the meaning; the observation stands.

**Standard practice.** As E-07.

**Strongest reading.** As written, over 50 mK to ≈1.25 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04 (H-09), E-07 and E-10 (F-01, F-05, H-06)
- Registry changes made in this phase: none
