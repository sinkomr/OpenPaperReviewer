# Group B: Transmission-line measurements

### B-01: Qi above 1e6 at the single-photon level

**Claim (verbatim).** "we measure internal quality factors exceeding Qi = 10⁶ at the single-photon level." (Abstract)

**Internal evidence.** The Fig. 2c fit gives Qi = (1.65 ± 0.32) × 10^6 at <n> ≈ 0.01. In Fig. 6 (read to about ±15%) the highest values are about 1.0, 1.5, 0.75, 2.0 and 1.05 × 10^6 for the five resonators, all at the lowest powers; the 4.08 GHz one never reaches 10^6, and many low-power points lie at 0.4-0.8 × 10^6. At <n> = 1 (-153 dBm) the 4.32 GHz resonator reads about 1.1 × 10^5; the paper attributes this to Kerr broadening (B-06). So "single-photon level" means <n> well below 1, which the text says.

**Literature.** With Qi/Qc ≈ 19 the fit is strongly over-coupled. Fano interference with an unknown background path gives a systematic uncertainty on Qi that grows with Qi/Qc, is largest for symmetric line shapes, and can exceed the value itself [C-001]. The circle fit used [C-002] returns a single estimate. A leakage amplitude of only 5% would shift 1/Qi by about (1/Qc) × 0.05 ≈ 6 × 10^-7, equal to 1/Qi itself (order-of-magnitude estimate).

**Alternatives.** Background interference could raise or lower every fitted Qi; nothing in the paper bounds it. The paper notes that over-coupling increases the uncertainty, but quotes fit errors only.

**Standard practice.** Bound or calibrate the background (P-24), or measure near critical coupling.

**Strongest reading.** Fits, with statistical errors only, give Qi of about 10^6 at <n> ≪ 1 in several of five resonators, the best 1.5-2 × 10^6. The long time-domain lifetimes of other devices (C-02) make low array loss plausible but do not calibrate these fits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 6; C-001
- **Would settle it:** the same resonators measured near critical coupling, or with the Fano background calibrated.
- **Summary:** Fit values reach 1e6 at very low power, but the over-coupling systematic is unbounded and not every resonator gets there.

### B-02: match with coplanar waveguide resonator

**Claim (verbatim).** "matches conventional coplanar waveguide resonators fabricated on the same chip (Appendix E 1)" (Sec. III A)

**Internal evidence.** Fig. 6 shows one CPW resonator (7.26 GHz, Qc ≈ 3 × 10^5) at 1.3-2.2 × 10^6 at all powers. JAR values reach that range only at the lowest powers, with large error bars, and several stay below it.

**Literature.** The coupling differs (Qc 3 × 10^5 against about 9 × 10^4), so the fit systematics differ [C-001].

**Alternatives.** Different frequency and power dependence mean the two need not share a loss mechanism.

**Standard practice.** Compare at matched frequency, coupling and photon number (P-21).

**Strongest reading.** The best JAR values at the lowest powers are comparable to one CPW resonator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** a comparison at matched coupling with several CPW resonators.
- **Summary:** Holds only for the best low-power points against a single CPW.

### B-03: linear frequency shift

**Check.** Fig. 2b shows a linear shift up to <n> = 1, about -18.5 kHz per photon; low-power points scatter by a few kHz about zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The panel shows the trend.

### B-04: anharmonicity of a few tens of kHz

**Claim (verbatim).** "we measure the anharmonicity of the JARs to be in the order of few tens of kHz, confirming their weakly nonlinear nature." (Sec. IV)

**Internal evidence.** The fitted slope is -18 ± 1 kHz (text: ≈ -20 kHz) for one resonator. It scales inversely with the assumed photon number, which comes from an attenuation budget partly based on nominal component values (App. C). No calibration uncertainty is carried into ±1 kHz. Eq. (1) predicts -90 kHz; a 7 dB power error would account for the difference.

**Literature.** Self-Kerr is normally used as, or checked against, a photon-number calibration [C-006].

**Alternatives.** Wrong photon-number scale; nothing excludes it. The bosonic devices have an independent calibration (Fig. 7) but no K_J is reported for them.

**Standard practice.** P-4, P-27.

**Strongest reading.** The mode is weakly nonlinear, with K_J of order 10-100 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Eq. (1), App. C; C-006
- **Would settle it:** K_J measured by photon-number-resolved methods on a bosonic device.
- **Summary:** Weak nonlinearity stands; the value rests on an unquantified power calibration and one resonator.

### B-05: why K_J is below the estimate

**Claim (verbatim).** "likely because the simplified model [Eq. (1)] neglects the capacitance of the junctions to the ground and self-capacitance, which can reduce the Kerr nonlinearity of the fundamental mode [38]." (Sec. III A)

**Internal evidence.** No calculation. From the paper's numbers, the array's series self-capacitance is C_J/N ≈ 0.15-0.18 fF against C ≈ 90 fF, about 0.2%.

**Literature.** [38] analyses plasma modes of a 200-junction chain where ground capacitance shapes the mode profiles [C-006]. Here one lumped capacitor dominates: even 0.1 fF to ground per island would total about 5 fF, a few per cent of C, and the current stays nearly uniform (my estimate).

**Alternatives.** Photon-number calibration error (B-04); series stray inductance that dilutes the junction participation; a different C or N. None is examined.

**Standard practice.** Compute the Kerr coefficient from a circuit model with the device's values (P-17).

**Strongest reading.** Stray capacitances may give a small correction; a factor of about five is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A, Eq. (1), App. D; C-006
- **Would settle it:** a numerical circuit model including the capacitances, compared with a calibrated K_J.
- **Summary:** The named capacitances look far too small to explain a factor of five.

### B-06: Kerr broadening lowers fitted Qi at higher power

**Check.** At <n> = 1 the Kerr shift per photon (18 kHz) is several times the internal linewidth (f/Qi ≈ 2.6 kHz), so number fluctuations distort a linear fit; the direction and onset agree with Figs. 2a and 6. No simulation of the distorted line shape is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude fits the observed fall of Qi.

### B-07: single-photon power

**Check.** With the quoted f0, Qc and Qi, -153 dBm gives <n> = 2 Q_l² P / (Q_c ω0 ħω) = 1.01. The accuracy of the power itself is a separate matter (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the stated values.

### B-08: tenfold poorer Qi without shielding

**Check.** No data, setup description or device identification is given for the unshielded measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. E 1
- **Would settle it:** the unshielded data for the same devices.
- **Summary:** Stated from unshown measurements.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
