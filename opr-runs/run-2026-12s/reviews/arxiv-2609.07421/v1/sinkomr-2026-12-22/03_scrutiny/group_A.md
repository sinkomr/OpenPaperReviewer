# Group A

### A-01: time-resolution and bandwidth

**Check.** 1/(1900 ps) = 0.53 GHz and the 300 fs pulse width set the stated ends; consistent with the delay range in Fig. 2f. The upper limit is a nominal figure that no data here test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bandwidth follows from delay range and pulse length.

### A-02: calibrated direct access to the correlation function

**Claim (verbatim).** "With appropriate calibration [23], FemNoC directly probes the magnetization correlation function" (p2, Eq. 1)

**Internal evidence.** The conversion uses Cα,ave and C_M (Table I), the latter 'derived like in [23]' with no data for this film. The measured C(0) is also comb-filtered: SM Fig. 3 gives ψf = 0.127, so the raw signal is about one eighth of the thermal correlation amplitude.

**Literature.** Ref. [23] sets out the calibration chain for this setup at 40 MHz repetition rate on an orthoferrite [C-001]; ref. [22] the demodulation [C-002]. Neither calibrates this Bi:YIG film.

**Alternatives.** A common scale error in C_M or Cα would rescale all C values and every magnon number; Ψ cannot separate it from a model error.

**Standard practice.** The sample-specific calibration (rotation per unit magnetization) should be shown (P-5, P-17).

**Strongest reading.** FemNoC measures a comb-filtered magnetization correlation whose absolute scale rests on a calibration described elsewhere and not shown for this film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, SM Fig. 3; C-001
- **Would settle it:** Show the C_M determination (rotation and magnetization data) for this film.
- **Summary:** Calibration for this film is not shown and the raw signal is comb-filtered, so access is not direct.

### A-03: probe spot radius

**Check.** Stated with an uncertainty but no beam-profile data; the z dependence in Fig. 2c (half maximum near 5-6 µm) is compatible with a Rayleigh range of about 6 µm for R0 = 1.2 µm in air at 770 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Value is consistent with the measured z dependence.

### A-04: frequency correction factor

**Claim (verbatim).** "the correction factor ψf is independent of frequency, as it is only determined by the laser repetition rate and the applied demodulation settings." (SM, p12)

**Internal evidence.** SM Fig. 3 shows peaks about 5 MHz wide at 5.82 and 5.90 GHz in 40 MHz windows; area ratio 0.127(5). The 40 MHz window is one period of the sensitivity comb if f_rep = 40 MHz; the paper does not state f_rep, but refs. [22], [23] give 40 MHz [C-001, C-002]. 5.82 GHz/40 MHz = 145.5, matching the (m+0.5)f_rep rule, and the 0.04 GHz map step starting at 0.1 GHz lands on these points.

**Literature.** Demodulation at half the repetition rate is described in ref. [22] [C-002].

**Alternatives.** A frequency-dependent detector response would change the peak height, not the comb's duty fraction.

**Standard practice.** Two peaks near one frequency are shown (P-16); more frequencies would test the stated independence.

**Strongest reading.** ψf is a property of the demodulation and is measured near 5.86 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 3; C-002
- **Summary:** The duty fraction of the detection comb follows from the demodulation and was measured.

### A-05: probe heating is unimportant

**Claim (verbatim).** "while there is a small influence of local heating, the results shown in the main text are not significantly altered from the true thermal magnon background." (SM, p11)

**Internal evidence.** SM Fig. 2: from 0.5 to 3 mW, C(0) falls from about 22 to 18.7 A²/m² and f_center rises from 2.8 to 3.0 GHz; at the 1.5 mW used, C(0) is about 20.5, about 7 % below the 0.5 mW value and somewhat more below a zero-power extrapolation (read ±0.5).

**Literature.** No outside source needed.

**Alternatives.** Heating is the authors' explanation; an intensity-dependent detector response would look similar and is not separated.

**Standard practice.** A 10 % effect should appear in the amplitude budget (P-4); Table I has no heating or temperature entry.

**Strongest reading.** Heating shifts the thermal amplitude and frequency by about 10 % at the working power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 2
- **Would settle it:** Extrapolate C(0) and f to zero probe power and carry the difference into Table I.
- **Summary:** Heating is a roughly 10 % effect that the uncertainty budget omits.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
