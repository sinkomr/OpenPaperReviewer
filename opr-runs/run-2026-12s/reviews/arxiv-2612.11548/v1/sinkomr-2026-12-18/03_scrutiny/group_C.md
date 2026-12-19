# Phase 3: Group C (gain measurements)

### C-01: Gains at three loads

**Check.** Fig. 3 and caption: 7.7 ± 0.4, 9.8 ± 0.4 and 11.4 ± 0.8 dB for 11, 12.5 and 14 kΩ at 1 µV peak, 25 mK; the text repeats them. Recomputed with Eq. 1, Vq ≃ 42 µV and |rd| ≃ 19.2 kΩ (x = 0.609, 0.688, 0.766): Gdiff = 8.16, 10.10 and 12.60 dB. The measured values lie 0.5, 0.3 and 1.2 dB below the differential prediction, the sign expected from compression of a nonlinear characteristic (LTHD falls as the gain rises: 33, 30, 23 dB). The ± are standard deviations over ten cycles of one setting (the unit of replication is the cycle, not an independent device), so they do not include calibration (see B-03). The traces in the three Fig. 3 panels have different noise and shape, so they are separate measurements. P-3, P-20, P-23.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Numbers are as in Fig. 3 and follow Eq. 1 within the expected compression; statistical uncertainty only.

### C-02: Construction against measurement for 11 kΩ

**Check.** Fig. 1(d): 4.90 µV peak-to-peak output for 2 µV peak-to-peak input gives 20 log10(4.90/2) = 7.78 dB, as stated; the measured value is 7.7 ± 0.4 dB. The construction uses the measured DC characteristic and the measured gain uses the current response of the same junction, so the agreement checks quasi-static consistency and is not independent of B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 7.78 dB recomputes; consistent with 7.7 ± 0.4 dB.

### C-03: Gain follows the differential prediction

**Internal evidence.** Fig. 5(a): the points rise with x along Gdiff = −20 log10(1 − x). Read from the plot: below x ≈ 0.7 the scatter about the line is ≈ ±1 dB; above x ≈ 0.8 the 25 mK points reach ≈ 15 dB at x ≈ 0.86 against ≈ 17 dB predicted, and one 100 mK point at x ≈ 0.88 is ≈ 11.5 dB against ≈ 18 dB (reading uncertainty ≈ 0.5 dB); a few 25 mK points at x ≈ 0.75–0.8 lie 1 to 2.5 dB above the line (up to ≈ 15 dB against ≈ 13 dB). The paper says "general agreement" and gives the reason (nonlinear portion of the characteristic, App. A4). The data are single-device, ten-cycle averages for many operating points; how many points were measured and left out is not stated (P-22). The data points inherit B-03's reconstruction.
**Alternatives.** Finite-amplitude compression, drift of rd between the DC sweep and the modulated acquisition, and operating-point choice. The paper's explanation is compression, which the amplitude dependence (1 versus 2.5 µV, Fig. 5a) is compatible with.
**Strongest reading.** The load dependence of the gain follows the sign and trend of Eq. 1 to within about ±1 dB for x ≲ 0.8 and falls progressively below it above that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), App. A4
- **Summary:** Trend and values follow Eq. 1 with deficits at high x that the paper attributes to compression.

### C-04: Gain above 10 dB for 1 µV peak input

**Claim (verbatim).** "we obtain voltage gains that exceed 10 dB for an input with a maximum amplitude of 1 µV." (Abstract)

**Internal evidence.** Fig. 3: 11.4 ± 0.8 dB at 14 kΩ and 1 µV peak. Fig. 5(a): several 1 µV (circle) points between ≈ 11 and ≈ 15 dB at x ≈ 0.7–0.86. Device B: 12.8 dB (15 kΩ) and 14.2 dB (15 kΩ) at 1 µV (Fig. 8c,d). "Maximum amplitude" means peak amplitude, consistent with "1 µV (peak)" in the text. The 14 kΩ point exceeds 10 dB by 1.4 dB, which is 1.75 of the ten-cycle s.d. (0.8 dB) and several times the systematic margin I estimate in B-03 (±0.3 dB for 5 % calibration error; 10 dB is crossed at a 20 % error). The "gain" is the gain of the junction voltage relative to the source voltage behind RL + Rseries, with RL = 14 kΩ: this is how the paper defines it (Eq. 1, A3) and how [24] defines it. The distortion at these gains is substantial (LTHD 23 dB at 11.4 dB gain, i.e. harmonics at 7 % of the fundamental in amplitude, calculation: 10^(−23/20) = 0.071).
**Literature.** [24] predicts ≈ 20 dB at its design point (C-001); the measured gains are lower; [24]'s design point has x = RL/|rd| = 1.8/2.0 = 0.9 (calculation from its stated RL = 1800 Ω and 20 dB), while the paper's loads give x = 0.61–0.77 in Fig. 3.
**Alternatives.** None for the number itself beyond B-03.
**Standard practice.** Gain with a distortion figure is given (Eq. 2, Fig. 3). Noise, compression point and bandwidth are not (P-24), which limits what "gain" means for use but not whether the stated gain was reached.
**Strongest reading.** In the quasi-static, current-reconstructed measurement, the junction voltage change exceeds the source voltage change by more than 10 dB at 1 µV peak input for suitably chosen loads, in two devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5(a), Fig. 8(c),(d)
- **Summary:** 11.4 ± 0.8 dB (Fig. 3) and up to ≈ 15 dB (Fig. 5a) at 1 µV; margin exceeds the estimated systematic error.

### C-05: Amplification up to 200 mK

**Internal evidence.** Fig. 4: 4.3 dB at 200 mK (13 kΩ), 5.8 dB at 100 mK, 8.6 dB at 25 mK, for a 2.5 µV peak input; Fig. 5(a) shows a cluster of 200 mK (green triangle) points at x ≈ 0.1–0.45 with gains 1–4.5 dB that follow the curve. The 200 mK traces are lower in gain because x is smaller (the loads chosen are small compared with |rd|), not because the NDR vanishes; the paper does not say how |rd| changes with bath temperature. The text says "gains of about 4 to 9 dB" for "comparable estimated hot-electrode heating powers of approximately 70 pW" (the estimate is made with the same assumption as A-04). One device only.
**Strongest reading.** Positive gain from the same mechanism persists at 200 mK, at lower gain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5(a)
- **Summary:** Gain of 4.3 dB at 200 mK is shown on one device; the statement is the weak form.

### C-06: Gain–linearity interpretation

**Internal evidence.** Fig. 5(b): LTHD falls from ≈ 40 dB at G ≈ 4 dB to ≈ 16–18 dB at G ≈ 15 dB, for the points shown. Only points whose harmonics exceed five times the noise are included (stated), so the high-LTHD (low-distortion) end is truncated by construction, and the apparent trend is partly shaped by that selection (the low-gain points that fall below the noise are omitted). The explanation, "larger amplified signals explore a wider portion of the nonlinear current–voltage characteristic", is physical and follows from the quasi-static transfer function, but it is not tested: LTHD could be computed from the measured DC characteristic and the load line alone, without any acquisition, and compared with Fig. 5(b). The phase-folded stepped data are samples of a static transfer curve, so LTHD is a measure of the static nonlinearity.
**Alternatives.** Noise-selection effects (above); amplitude dependence (1 versus 2.5 µV points in 5b overlap).
**Strongest reading.** Distortion rises with gain in the measured points, consistent with a nonlinear static characteristic; that the "extent and uniformity of the NDR branch" limits usable gain is plausible and untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), p. 4 (selection rule)
- **Would settle it:** LTHD computed from the DC characteristic and load line for each operating point, compared with the measured values.
- **Summary:** The trend is shown; the attribution to the NDR branch is not tested and the plot is noise-selected.

### C-07: Power delivered and voltage amplified at the same operating point

**Check.** Fig. 1(c) gives IT VT ≈ (−1.3 nA)(42 µV) = −55 fW < 0 at the operating point of Fig. 3 (calculation), and Fig. 3 gives the gain there. The statement is a conjunction of A-06 and C-01 at one point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both facts are shown at the same operating point (Vq ≃ 42 µV).

### C-08: Device B shows load-dependent gain

**Internal evidence.** Fig. 7 shows Device B gains from ≈ 6.5 dB (x ≈ 0.5) to ≈ 17 dB (x ≈ 0.89) following the circuit curve with ±1–2 dB scatter at high x; Fig. 8 gives waveforms with G = 3.5 to 14.2 dB. These data are consistent with the claim. What is missing for Device B is everything that the x axis rests on: the DC characteristic and rd values, the gaps, the heater power and the operating voltages are not shown (Q-8). The Fig. 8 panels (c) and (d) have the same load (15 kΩ) and input (1 µV) and different gains (12.8 and 14.2 dB), so they are different operating points; the same holds for (e) and (f), both at 17 kΩ and 1 µV, with G = 12.9 and 3.5 dB. This is not stated for the panels. The abstract and text treat a single device.
**Strongest reading.** A second junction of the same nominal design shows gain that increases with load, with the gains in Figs. 7–8, but its characterization is not provided, so x for Device B cannot be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 7–8, App. C (no DC characteristic for Device B)
- **Would settle it:** Device B's DC characteristic at the heater power used, with rd at the operating points of Figs. 7–8.
- **Summary:** Gain data are shown; the characterization that defines x is not.

### C-09: Second device as evidence for the circuit mechanism

**Check.** The load dependence of gain follows from the circuit law and any NDR characteristic; a second device with the same behavior supports that the effect reproduces on another junction. It does not test the thermoelectric origin of the NDR (A-07). The claim is about the "circuit mechanism" and is limited to it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Replication of load-dependent gain on a second junction; it says nothing about thermal origin and does not claim to.

## Group C summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
