# Phase 3: Group B, Switching behaviour and mechanism

### B-01: Phase escape as the switching mechanism

**Claim (verbatim).** "The switching mechanism itself is the junction’s stochastic phase escape." (Sec. II A, p. 2; also p. 3 and Discussion)

**Internal evidence.** Switching is stochastic (Figs. 1(b), 3, 4). Its identification as phase escape is asserted: no rate is computed or fitted. Review calculation with Eq. (2), EJ/kB = ħIc/2ekB = 16,000 K, C = 0.1 to 10 pF (assumed; the paper gives none): for 0.5 ms pulses P = 0.5 falls at 0.671 mA at 100 mK and 0.668 mA at 700 mK, with a 10-90% width of 0.1 to 0.4 µA, almost independent of C. At the quoted 0.351 mA the barrier is about 10^4 K, so escape at 0.1 to 0.7 K does not occur. An excess noise temperature of about 500 to 600 K would give escape at 0.351 mA, but with a 10-90% width near 35 µA; Fig. 3(a) shows about 8 µA. The observed pulsed switching spans about 0.008 to 0.02 mA and moves 0.076 mA with temperature; the sweep histogram is about 35 µA wide (Fig. 1(b)).

**Literature.** Narrow underdamped junctions give distributions of nanoampere width at millikelvin temperatures [C-004], in a different junction.

**Alternatives.** Self-heating or a hotspot in Al wiring or a constriction, several series weak links (Fig. 1(a) shows several return steps), external electrical noise, or a current calibration error (B-09). Nothing in the paper excludes them. Al's transition near 1.2 K also makes Ic itself temperature dependent.

**Standard practice.** A measured C, a fit of the switching distribution to escape theory with an escape temperature, and a comparison device (P-10).

**Strongest reading.** The element switches stochastically between a low-voltage and a high-voltage state under pulsed bias. Which physical process does this is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (2), Ic = 0.672 mA, Table I, Fig. 1(b); C-004
- **Would settle it:** Measure switching distributions against temperature and ramp rate, fit with independently measured Ic and C, and image the device.
- **Summary:** With the stated Ic, escape theory predicts switching within 1% of Ic and a spread below 1 µA; neither is observed.

### B-02: Distribution matches an ideal junction

**Claim (verbatim).** "in 10,000 repeated switching measurements (Fig. 1(b)), the switching-current distribution showed a stable, broad width and was indistinguishable from that expected for an ideal junction [24, 25]" (Sec. II A, p. 2)

**Internal evidence.** Fig. 1(b) has no theory curve or goodness of fit. It has a long tail to about 0.45 mA and a spike near 0.532 mA. Peak 0.643 mA, FWHM about 35 µA. Review calculation: thermal escape at 0.168 A/s gives a standard deviation of 0.06 µA at 100 mK and 0.2 µA at 700 mK.

**Literature.** [25] [C-008] is a numerical simulation of a detector for a different junction; it gives no expectation for this device.

**Alternatives.** Noise or heating would broaden the distribution.

**Standard practice.** Overlay the predicted distribution (P-10). The temperature of Fig. 1(b) is not stated.

**Strongest reading.** Switching currents are spread over tens of microamperes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Eq. (2); C-008
- **Would settle it:** The predicted distribution for this device plotted over the histogram.
- **Summary:** No expected curve is shown, and the width is far larger than escape theory gives for the stated Ic.

### B-03: No drift, fatigue or hysteresis

**Claim (verbatim).** "We observed no fatigue, no hysteresis, and no drift." (Sec. II A, p. 2; repeated p. 4)

**Internal evidence.** No time series or repeat is shown. Table I gives P = 0.4980 at 500 mK, 1 kHz; the 2 h record in Table II gives 0.7153 (binomial standard error about 0.0002 at N = 7.2 million). 100 mK, 0.5 kHz moves from 0.4910 to 0.4053. The p. 2 sentence follows the sweep measurement, but the p. 4 repeat is about the raw bit records.

**Literature.** None cited.

**Alternatives.** A threshold or bias-source drift, rather than the device, would also move P. The paper does not say whether the bias was reset before each 2 h record.

**Standard practice.** A P(1) versus time record.

**Strongest reading.** The device kept switching over all runs; its switching probability was not constant between calibration and acquisition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Table II, Sec. II B p. 4
- **Would settle it:** P(1) in time windows across each 2 h record.
- **Summary:** At the same settings P(1) was 0.498 in calibration and 0.715 over the 2 h record.

### B-04: Transition width of 0.1 µA

**Claim (verbatim).** "a change of δIpulse ≈ 0.1 µA swept Psw from near zero to near unity." (Sec. II A, p. 2)

**Internal evidence.** In Fig. 3(a) P rises from 0.1 to 0.9 over about 8 µA, and from 0.03 to 0.97 over about 20 µA; Fig. 4 curves are similar or broader.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Quote the 10-90% width.

**Strongest reading.** The transition is about 8 µA (10-90%) wide at 100 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), Fig. 4
- **Would settle it:** A corrected width.
- **Summary:** Fig. 3(a) shows a 10-90% width of about 8 µA; 0.1 µA is the scan step.

### B-05: Optimal bias falls with temperature

**Check.** From 0.3512 mA at 100 mK to 0.2760 mA at 700 mK (1 kHz), and similarly at 0.5 kHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Table I is monotonic at both frequencies.

### B-06: Quantitative agreement with Kramers theory

**Claim (verbatim).** "in quantitative agreement with Kramers’ theory of thermal escape [27]." (Sec. II A, p. 3)

**Internal evidence.** No theoretical curve, fit or parameter is given. Review calculation with Eq. (2) (see B-01): the P = 0.5 current moves 2.8 µA from 100 to 700 mK; Table I moves 75 µA, 27 times more, and sits at 52% of Ic where the barrier is far too high for thermal escape.

**Literature.** [27] [C-004] reports a narrow (4.5 nA) distribution in another junction; it cannot supply agreement for these data.

**Alternatives.** A temperature dependence of Ic itself is the best reply available: review estimate, a BCS Ic(T) with Tc = 1.2 K (assumed) falls to 0.79 of its 100 mK value at 700 mK, as the optimal bias does (0.79). The paper does not invoke it, it is not Kramers escape, and it explains neither the bias level (52% of Ic) nor the widths. Heating or an effective escape temperature are others.

**Standard practice.** A fit with stated parameters (P-10).

**Strongest reading.** The optimal bias falls with temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Table I; C-004
- **Would settle it:** A Kramers fit with stated Ic, C and escape temperature.
- **Summary:** No calculation is shown; Eq. (2) with the stated Ic and Ic held constant predicts a shift of about 3 µA, not 75 µA.

### B-07: Tuning to P near one half

**Claim (verbatim).** "Using a square-wave pulsed-bias scheme, we tune the switching probability to P ≈ 0.5." (Abstract; Sec. II A, IV D)

**Internal evidence.** Table I: all 14 settings within 0.02 of 0.5. Table II (2 h records): 100 mK 0.5 kHz 0.4053; 500 mK 0.5 kHz 0.4404; 500 mK 1 kHz 0.7153; the others within 0.025.

**Literature.** None.

**Alternatives.** Drift of bias, temperature or device between calibration and acquisition; the paper does not discuss the difference.

**Standard practice.** Report when calibration was done and whether bias was held; a feedback loop is drawn (Fig. 8) but not described as used.

**Strongest reading.** P near 0.5 can be set at calibration; it was not held in all records.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Table II
- **Would settle it:** P(1) versus time for each record.
- **Summary:** Tuning succeeded in the short calibration, but three of 14 long records ended at 0.41, 0.44 and 0.72.

### B-08: Time trace shows independence

**Claim (verbatim).** "The time-domain waveforms (Fig. 3(b)) confirm that the switching events are unpredictable and independent." (Sec. II A, p. 2)

**Internal evidence.** Fig. 3(b) shows 50 pulses. Table II at the same setting: ρ(1) = 0.3195 over 7.2 million bits, so successive events are dependent.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Independence needs the whole record (P-12).

**Strongest reading.** The trace shows that both outcomes occur. The paper reports ρ(1) itself (Sec. II B) and hashes the bits, so correcting this sentence changes no result; the effect on entropy is judged in C-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, ρ(1) = 0.3195 at 100 mK, 1 kHz
- **Would settle it:** Autocorrelation at several lags on the full record.
- **Summary:** About 50 pulses cannot show independence, and the full record at this setting has ρ(1) = 0.32.

### B-09: Threshold below the voltage state

**Claim (verbatim).** "A threshold Vth = 50 mV, well below IcR = 61.25 mV, provided reliable discrimination between the two voltage states." (Sec. II A, p. 2; Sec. IV D)

**Internal evidence.** The voltage state is assigned IcR, but a junction biased at Ipulse shows about Ipulse × R: 25 to 32 mV for Table I, below 50 mV. Fig. 1(a) shows no 50 mV state at 0.35 mA. Fig. 3(b), captioned as the optimal amplitude, shows current pulses of about 0.68 mA and voltage pulses of 57.5 mV (0.68 mA × 91.5 Ω = 62 mV). So either Table I and the S-curve currents are about half the true currents, or Fig. 3(b) is mislabelled.

**Literature.** None.

**Alternatives.** A factor of about two between set and delivered current (for example a generator load-impedance setting) is a hypothesis the reviewer cannot test. It would not by itself reconcile the data with escape theory (B-01).

**Standard practice.** State RL and measure the current at the sample (P-11).

**Strongest reading.** Readout separates two states in Fig. 3(b); the current scale of the paper is not consistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), Fig. 3(b), Table I
- **Would settle it:** A calibration of the pulse current and a corrected Table I or Fig. 3(b).
- **Summary:** At the quoted 0.276 to 0.352 mA, I×R is 25 to 32 mV, below the threshold; Fig. 3(b) shows pulses near 0.68 mA.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-07
- Registry changes made in this phase: none
