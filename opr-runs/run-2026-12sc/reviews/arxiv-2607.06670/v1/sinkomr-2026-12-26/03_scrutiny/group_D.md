# Phase 3: Group D: Validation against qubit and MXC thermometry

### D-01: Simultaneous measurement

**Claim (verbatim).** "We additionally perform simultaneous measurements of the Dayem bridge thermometer and qubit excited-state population" (Abstract, p. 1)

**Internal evidence.** p. 3: "Following the thermometry measurements, standard microwave pulse sequences are used to measure … the excited-state population." p. 4 says the same for coherence. Only the test of Fig. 5 is concurrent.

**Literature.** Not needed.

**Alternatives.** Sequential readings at a stabilised setpoint are still comparable if nothing drifts, and do not capture the bridges' own heating of the qubits.

**Standard practice.** Correct the abstract (P-15).

**Strongest reading.** Same cooldown and setpoint, sequential.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (Methods); p. 4
- **Would settle it:** A timing diagram, or rewording to 'sequential at the same setpoint'
- **Summary:** The methods say qubit sequences were run after the bridge sweeps.

### D-02: Agreement validates the method

**Claim (verbatim).** "show agreement over the relevant temperature range, validating the method against established qubit thermometry." (Abstract, p. 1)

**Internal evidence.** Median qubit T_eff minus bridge reading (mK) at 75, 85, 90, 95, 100 mK: Thermometer 1: 18, 18, 20, 22, 18. Thermometer 2: 17, 18, 18, 22, 16. Thermometer 3: 8, 5, 5, 8, 4. At 60 mK the three are 7–10 mK below the qubit value, whose box has almost no width. At 15 and 30 mK the bridges read 44–49 mK and the qubits 14–16 mK. For Thermometers 1 and 2 the offset is about 17–24 % of the qubit value (18–31 % of the reading), far outside the qubit boxes. No uncertainty is given for the bridges and no agreement criterion is stated.

**Literature.** In Jin et al. the measured qubit effective temperature saturates near 35 mK [C-001]; see D-04.

**Alternatives.** Agreement of one bridge out of three could be coincidental choice of a shared Ic(0) that happens to fit it.

**Standard practice.** Residuals with uncertainties for every device (P-3, P-12).

**Strongest reading.** Thermometer 3 agrees with a two-qubit reference to within about 8 mK between 45 and 120 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 (vector coordinates)
- **Would settle it:** Per-device calibrated bridges compared with a qubit thermometer of stated uncertainty on common axes, with residuals
- **Summary:** Two of three bridges read 15–22 mK below the qubits from 75 to 100 mK; only Thermometer 3 stays within about 8 mK from 45 to 120 mK.

### D-03: Bridges capture the correct temperature

**Claim (verbatim).** "it can be seen that the DB thermometer also agrees with both the qubits and the MXC thermometer, showing that the DB thermometers indeed capture the correct temperature." (III, p. 4)

**Internal evidence.** Thermometer 1 minus MXC at 75–105 mK: −16, −17, −17, −16, −14, −11 mK; Thermometer 2: −15, −17, −16, −15, −12, −8 mK. At 150 mK all three are about 20 mK low. The p. 4 text notes 'variation between the thermometers' and the Discussion an order-10 mK deviation, but the sentence quoted and the conclusion still assert agreement.

**Literature.** Not needed.

**Alternatives.** A real on-chip temperature below MXC is not physically expected at these setpoints, so the offsets are calibration or measurement error.

**Standard practice.** Show residuals (P-17).

**Strongest reading.** Thermometer 3 is within about 6 mK of MXC from 45 to 120 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Same as D-02
- **Summary:** Thermometers 1 and 2 read 11–17 mK below MXC from 75 to 100 mK.

### D-04: Qubits match MXC; package thermalizes well

**Claim (verbatim).** "the selected qubits’ excited state temperature matches well with the MXC temperature, showing that the standard package used by Rigetti for these chips does well to thermalize the chip." (III, p. 4)

**Internal evidence.** Fig. 4 medians: 16.1, 14.5 mK at MXC 15, 30 mK. Calculation, assuming f = 3–6 GHz (not stated): Pe/Pg = exp(−hf/kBT) at 15 mK is 7×10⁻⁵ to 5×10⁻⁹, i.e. under one expected excited shot in 10,000. With fidelity near 75 %, binomial noise on the misassigned fraction (assume 0.125) is about 33 counts in 10,000, so the smallest resolvable Pe is of order 5×10⁻³, a floor of roughly 25–55 mK. The result is insensitive to the assumed fraction (floor scales with 1/ln Pe).

**Literature.** Jin et al. found the excited population saturating near 0.1 % (T_eff ≈ 35 mK) below 35 mK, with a dedicated protocol and error bars of about 0.04 % [C-001].

**Alternatives.** Values near 15 mK may come from a fit, offset subtraction or clipping that returns the set temperature without sensitivity to it.

**Standard practice.** Describe the protocol and floor (P-25), give frequencies (P-26). What the boxes distribute over, with two qubits, is also unstated.

**Defence.** The bridge comparison is made only where the bridges respond (p. 4), and there the qubit medians follow the MXC. The package statement at 15–30 mK needs a caveat; the conclusion (Sec. V) does not repeat it, and no headline claim rests on those two points.

**Strongest reading.** Above about 45 mK the two qubits' T_eff tracks MXC within about 8 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** Qubit frequencies, the population protocol, SPAM correction and the raw counts at 15–45 mK
- **Summary:** Match within about 8 mK from 45 to 120 mK is shown; the 15 and 30 mK values cannot be resolved with the stated shots and fidelity.

### D-05: Readout demands

**Claim (verbatim).** "accurate estimation of Teff via the Boltzmann distribution demands high readout fidelity (> 75%) and substantial statistical sampling (10, 000 shots per point)" (IV, p. 5)

**Internal evidence.** 75 % is the cut used to select 2 of 10 qubits; 10,000 shots was chosen to balance time. No scan is shown.

**Literature.** Jin et al. measure populations near 0.1 % by a different protocol based on Rabi oscillations on the e–f transition, which does not rest on single-shot fidelity [C-001].

**Alternatives.** Other protocols relax the fidelity requirement.

**Standard practice.** Not needed for the thermometer itself.

**Strongest reading.** Qubit thermometry as implemented here used those values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4; C-001
- **Would settle it:** T_eff bias and scatter against fidelity and shot number
- **Summary:** The threshold and shot number are choices; no result shows they are required or sufficient.

### D-06: Why Thermometer 3 does better

**Claim (verbatim).** "This can be attributed to a closer fit of the Ic (0) used in the conversion curve (Fig. 2b) to the actual Ic (0) of the device, and is plausible, as the room-temperature resistance of Thermometer 3 deviates" (Fig. 4 caption, p. 5)

**Internal evidence.** Resistances are 608.86, 608.98 and 609.57 Ω: Thermometer 3 differs by 0.6–0.7 Ω, 0.1 %. Calculation: if Ic scales as 1/R, ΔIc ≈ 0.015 µA; with |dIc/dT| ≈ 0.18 µA/mK near 82 mK this is 0.1 mK. Explaining 13 mK needs Ic to differ by about 15 %. Even if the whole 0.7 Ω were in a bridge of 170 Ω (the plateau of the similar device), the shift is under 0.5 mK. A constant Ic(0) error would also not give offsets of 3 mK at 60 mK, 15 mK at 90 mK and −23 mK (reversed sign) at 135 mK.

**Literature.** Not needed.

**Alternatives.** Differences in Tc, switching statistics, bias-line noise or readout between channels.

**Standard practice.** Fit each bridge (P-7).

**Defence.** The Discussion (p. 5–6) states the spread as a limitation, calls Ic(0) or Tc variation only likely, and also offers fabrication repeatability as a remedy. The caption explanation must be withdrawn; the failures of agreement are counted under D-02 and D-03.

**Strongest reading.** Thermometer 3 does read closer to MXC from 75 to 105 mK; the reason is not known.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 resistances; Fig. 4
- **Would settle it:** Ic(T) and fitted Ic(0), Tc for each bridge
- **Summary:** A 0.1 % resistance difference gives about 0.1 mK; the observed offset is 13–15 mK and varies with temperature.

### D-07: Size and cause of device spread

**Claim (verbatim).** "the large (on the order of 10 mK) deviation between the nominally identical thermometers. These are likely caused by variations in Ic (0) or Tc between the devices" (IV, p. 5–6)

**Internal evidence.** Spread is 2–5 mK at 15–60 mK, 11–15 mK at 75–105 mK, 23 mK at 135 mK, 2 mK at 150 mK.

**Literature.** Not needed.

**Alternatives.** Calibration constants, switching noise, or bias/readout channel differences.

**Standard practice.** A limitation the paper states; Minor here, with its effect on agreement claims counted under D-02 and D-03.

**Strongest reading.** Device-to-device spread is of order 10–20 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Individual calibrations of the three bridges
- **Summary:** The spread reaches 23 mK, and its change with temperature is not explained by one constant offset in Ic(0).

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
