# Group C: Amplification measurements

### C-10: Output reconstructed through the circuit law

**Claim (verbatim).** "The circuit law gives VT = Vin − RL,eff IT," (App. A4, Eq. A2)

**Internal evidence.** Kirchhoff's voltage law for the series loop, with RL,eff = RL + Rseries and Rseries = 0.70 kΩ for filters and cables. The law itself is exact. Its use makes every reported gain depend on three calibrations: the 10⁻⁵ divider (Vin), RL,eff, and the transimpedance gain (IT). None has a stated uncertainty (P-22, P-23), and the divider's output resistance is not mentioned (it would add to Rseries). The setup also records VT directly (App. A2), but the gains are not taken from it and no comparison is shown (Q-4).

**Sensitivity (recomputed).** With gV = 1 + RL,eff |δIT/δVin|, a gain of 11.4 dB (gV = 3.72) implies RL,eff|δIT/δVin| = 2.72. A 5 % error in RL,eff changes gV by ±0.14, i.e. ±0.3 dB. A calibration error of this size does not remove gains above 10 dB but is not included in the quoted uncertainties.

**Alternatives.** None for the law; the risk is calibration.

**Standard practice.** Reporting the directly measured δVT, or showing that it agrees with Eq. A2, is the natural independent check (P-11, P-24). It is good practice rather than a requirement for the gain claim.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. A2, App. A2

### C-11: Stability window and gain greater than one

**Check.** For a series loop with rd < 0, the small-signal gain is rd/(rd + RL,eff) = 1/(1 - x); it is positive and above one for 0 < x < 1 and diverges as x → 1. With the junction capacitance C across the junction, linearizing C dδV/dt = -δV (1/RL,eff + 1/rd) shows the operating point is stable when 1/RL,eff + 1/rd > 0, i.e. 0 < RL,eff < |rd| (the paper's "positive local restoring conductance"). This is standard and matches [24] [C-001]. The paper also notes that local stability does not guarantee a unique intersection; for the Fig. 1(c) load line (Vin ≈ 26.8 µV recomputed from 42 µV + 11.7 kΩ × 1.3 nA), the line lies above the curve at 0 µV and below it beyond about 85 µV, with one crossing in between (AH-2).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 1(c); C-001

### C-03: Operating point Vq ≃ 42 µV, |rd| ≃ 19.2 kΩ

**Check.** Fig. 1(c)/(d) place the star at about 42 µV, -1.3 nA. Reading the 68 pW curve in Fig. 6(a) between 20 µV (≈ -0.4 nA) and 80 µV (≈ -3.6 nA) gives an average slope of 3.2 nA / 60 µV, i.e. |rd| ≈ 19 kΩ. Consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 6(a)

### C-02: Gains 7.7, 9.8 and 11.4 dB at 11, 12.5 and 14 kΩ

**Claim (verbatim).** "For RL = 11, 12.5, and 14 kΩ, the respective gains are 7.7 ± 0.4, 9.8 ± 0.4, and 11.4 ± 0.8 dB" (Fig. 3 caption)

**Internal evidence.** Fig. 3 (2 µV scale bar, 1 µV peak input) shows output amplitudes of roughly 2.4, 3.1 and 3.7 µV, i.e. about 7.6, 9.8 and 11.4 dB. The differential prediction with |rd| = 19.2 kΩ is x = 0.609, 0.688, 0.766 → 8.2, 10.1 and 12.6 dB; measured values lie 0.3-1.2 dB below, increasingly with gain, as finite-amplitude compression would produce. The uncertainties are the scatter of ten single-cycle gains only; calibration uncertainty (C-10) is not included (P-22).

**Literature.** The compression trend matches the proposal's prediction of microvolt-level saturation [C-001].

**Alternatives.** Drift of the operating point during the stepped acquisition would change gain; the adjacent-reference scheme (App. A4) subtracts slow drift.

**Standard practice.** Statistical uncertainty and the waveforms are shown; systematic uncertainty is missing (optional for the claim).

**Strongest reading.** The claim as written, with statistical uncertainties only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3

### C-01: Gains exceeding 10 dB for 1 µV peak input

**Claim (verbatim).** "Changing the load at 25 mK, we obtain voltage gains that exceed 10 dB for an input with a maximum amplitude of 1 µV." (Abstract)

**Internal evidence.** 11.4 ± 0.8 dB at 14 kΩ (Fig. 3); Fig. 5(a) shows more than ten Device A points above 10 dB at 25 mK, up to about 15 dB; Device B reaches 12.8-14.2 dB at 1 µV (Fig. 8c, d; recomputed from Fig. 8c: ≈ 4.4 µV / 1 µV → 12.9 dB). The 14 kΩ waveform is visibly distorted (LTHD 23 dB), which the paper states.

**Literature.** No outside source needed.

**Alternatives.** Calibration of RL,eff and the divider (C-10) could shift gains by a few tenths of a dB; the many points above 11 dB make the "exceed 10 dB" statement robust to this.

**Standard practice.** Reproduced on a second device (P-11). Gain is quasi-static; the abstract says so.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 5(a), Fig. 8

### C-04: Load-line construction gives 7.8 dB

**Check.** Fig. 1(d): 4.90 µV output for 2 µV input → 20 log10(2.45) = 7.78 dB, against 7.7 ± 0.4 dB measured. Agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), Fig. 3

### C-05: Amplification up to 200 mK

**Claim (verbatim).** "Figure 4 shows that amplification persists up to 200 mK, with gains of about 4 to 9 dB for a common nominal peak input of 2.5 µV" (Sec. II, p. 4)

**Internal evidence.** Fig. 4: 8.6, 5.8 and 4.3 dB at 25, 100 and 200 mK, with output amplitudes visibly larger than the 2.5 µV input; Fig. 5(a) has many 100 and 200 mK points with positive gain. Any gain above 0 dB in this circuit requires rd < 0, so these points also show NDR persists at 200 mK.

**Literature.** Not needed.

**Alternatives.** The bath temperature is the refrigerator reading; the thermometer and calibration are not described (P-26, P-27). At 100-200 mK, a calibration offset of a few mK would not change the claim.

**Standard practice.** DC characteristics at 100 and 200 mK are not shown (the |rd| values used for x are therefore not displayed); optional.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 5(a)

### C-06: Heating powers ≈ 70 pW at all three temperatures

**Claim (verbatim).** "comparable estimated hot-electrode heating powers of approximately 70 pW." (Sec. II, p. 4)

**Internal evidence.** No values or heater currents are given for the 100 and 200 mK data; Fig. 4's caption lists loads but not powers.

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-21.

**Strongest reading.** Asserted; plausible given the 68 pW used at 25 mK.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption, Sec. II p. 4
- **Would settle it:** The heater current, voltage and PH for each Fig. 4 trace.

### C-07: Gain follows 1/(1 - x)

**Claim (verbatim).** "the measured finite-amplitude gain increases as the normalized load x = RL,eff/|rd| approaches unity, in general agreement with the differential prediction of Eq. 1." (Sec. II, p. 4)

**Internal evidence.** In Fig. 5(a), about 100 points from three temperatures, two input amplitudes and many operating points follow Gdiff = -20 log10(1 - x) from x ≈ 0.05 to 0.8 within about ±1-2 dB. Above x ≈ 0.8 the measured gain falls below the curve (e.g. ≈ 14.8 dB at x ≈ 0.85 against 16.5 dB predicted; ≈ 11.5 dB at x ≈ 0.88 against 18.4 dB), which the paper attributes to finite amplitude. x carries no error bar, although rd comes from local cubic smoothing (P-16). The two quantities are obtained independently: G from the current modulation, rd from a separate DC sweep.

**Literature.** The formula is that of [24] [C-001].

**Alternatives.** A common calibration error in the current would scale both rd and the reconstructed gain; it would not reproduce the 1/(1 - x) form over x = 0.05-0.8 unless small. Selection of shown points is not described (P-19).

**Standard practice.** Horizontal error bars from the rd extraction would be good to have.

**Strongest reading.** The claim as written; agreement is good to x ≈ 0.8 and the gain falls short of the differential value beyond.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a); C-001

### C-08: Device B also shows increasing gain with x

**Check.** Fig. 7: Device B gains rise from about 6.6 dB at x ≈ 0.52 to 13-17 dB at x ≈ 0.75-0.89; Fig. 8 waveforms show 3.5-14.2 dB. Several points near x ≈ 0.76 sit about 2 dB above the curve. The trend is as stated. Device B's DC characteristic and heating power are not shown (A-05, Q-9).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8

### C-09: Device B as further evidence for the circuit mechanism

**Claim (verbatim).** "The observation of load-dependent gain in a second device provides further evidence for the proposed circuit mechanism." (Sec. III, p. 5)

**Internal evidence.** Fig. 7 shows the 1/(1 - x) dependence in a second device, which supports the circuit (load-line) mechanism. It does not by itself show that Device B's NDR is thermoelectric, since no Device B I-V, heater-off control or heating power is shown; the claim is about the circuit mechanism only.

**Alternatives.** Not applicable to the circuit statement.

**Standard practice.** P-43, P-44: the number of devices made and measured, and whether B is from the same chip, are not stated.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7

### C-12: Quasi-static thermoelectric amplification at 25 mK

**Claim (verbatim).** "We demonstrate quasi-static thermoelectric voltage amplification using an asymmetric aluminum-based superconducting tunnel junction at a bath temperature of 25 mK." (Abstract)

**Internal evidence.** Gain above 0 dB at 25 mK (Fig. 3, 5a, 7, 8) on an operating point inside the heater-induced NDR region (Fig. 1c); the NDR is absent without heating (Fig. 6a). The word "thermoelectric" rests on E-01. "Quasi-static" is accurate: signals are stepped, filtered at 3 Hz.

**Literature.** Consistent with [C-001], [C-003].

**Alternatives.** Covered under B-02 and E-01.

**Standard practice.** Two devices, controls on heating, circuit-model agreement (P-7, P-11).

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 3, Fig. 6(a)

## Group C summary

- Verdicts: 11 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-10, C-12
- Registry changes made in this phase: none
