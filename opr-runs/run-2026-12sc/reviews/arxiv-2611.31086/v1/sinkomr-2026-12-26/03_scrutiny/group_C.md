# Group C: Pulse-shape results

### C-01: configuration matters

**Claim (verbatim).** "Different pulse configurations can significantly affect the required piezo pulse amplitude, with variations reaching several tens of percent." (Results, p. 2-3)

**Assessment.** At 275 Hz the read amplitudes run from 9.6 V (C2) to 19.3 V (C); among single-period pulses at their own best frequencies from 15.5 to 18.7 V (20 %). Fig. 4 gives no error bars and names no cavity, but the spread is far above the ±0.2 V reading error and the curves are smooth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows differences from tens of percent to a factor of two.

### C-02: optimal frequency is piezo independent

**Claim (verbatim).** "While the optimal excitation frequency may vary depending on the pulse shape and timing, it shows minimal dependence on the specific characteristics of individual piezos." (Results, p. 3)

**Assessment.** Fig. 4 shows one curve per pulse shape and Fig. 5 shows energies, not optimal frequencies. Cavity responses to piezo and Lorentz force are reported to differ individually [C-002], so this needs to be shown. The dependence on pulse shape is visible in Fig. 4; the independence of the individual piezo is not. The claim is the stated reason for using 275 Hz everywhere.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4 and 5; C-002
- **Would settle it:** A histogram of the best frequency per cavity, and the amplitude penalty of using 275 Hz for each.
- **Summary:** No data on optimal frequency per cavity are shown.

### C-03: 275 Hz default

**Check.** 275 Hz sits at the read minimum of C2 and near that of B2. The claim is that the value was selected, which needs no more; whether it suits every cavity is claim C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The chosen value matches the double-pulse minimum in Fig. 4.

### C-04: double-period pulses most effective

**Claim (verbatim).** "Among the tested strategies, double-period sinusoidal pulses were found to be the most effective." (Results, p. 3)

**Assessment.** The paper's stated aim is to find where the required excitation voltage is smallest (Optimization, p. 2). On that measure the claim holds: C2 (9.6 V) is lowest, and each double pulse at its best frequency (12.4 and 9.6 V) needs less than every single pulse at its best (15.5-18.7 V). On V² × periods, the paper's energy scaling, the best pulse is still C2 (184 V²). Caveats: B2 saves no energy against single-period B (12.6² × 2 = 318 V² against 17.9² = 320 V² at 275 Hz; 308 against 240 V² at each best frequency), and C2 loses to some single pulses at the ends of the scan (200 Hz, and above about 360 Hz).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Optimization, p. 2
- **Summary:** Double-period pulses need the lowest amplitude; only C2, not B2, also saves energy over every single pulse.

### C-05: amplitude halves

**Claim (verbatim).** "They enable a reduction in the required piezo amplitude by approximately a factor of two." (Results, p. 3)

**Assessment.** Recomputed from Fig. 4 for C2. At the default 275 Hz: A/C2 = 18.8/9.6 = 2.0, B/C2 = 17.9/9.6 = 1.9, C/C2 = 19.3/9.6 = 2.0. At the previously fixed frequency of about 300 Hz (Introduction, p. 1): 17.85/10.0 = 1.8, 21.0/10.0 = 2.1, 18.75/10.0 = 1.9. The Conclusion names a conventional single sine as the starting point, so the factor holds against conventional operation whichever timing was used. Caveats: the reference is not named beside the number; a single B pulse retuned to 230 Hz (15.5 V) would leave a factor 1.6; B2 gives 1.4 at 275 Hz. "Enable" needs only one double pulse to reach two. Reading error about ±0.05 on each ratio.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Introduction, p. 1; paper: Conclusion
- **Summary:** C2 halves the amplitude (1.8-2.1) against single pulses at 275 or 300 Hz; 1.6 against B retuned to 230 Hz.

### C-06: energy halves

**Claim (verbatim).** "Taking into account the doubled duration of the pulse, the net energy reduction is approximately a factor of two." (Results, p. 3; Conclusion)

**Assessment.** The arithmetic (1/2)² × 2 = 1/2 is right. Fig. 5 shows measured energies per cavity, and its digitised totals give a ratio of 2.17 over 30 cavities, which is the net quantity claimed. Per cavity the median is 2.3 and the range 0.88-7.6; two cavities use more energy with the double pulse and 11 gain less than a factor two, all visible in the figure. Caveats: the frequency and timing of the "single pulse" bars and the way energy was obtained are not stated. The Conclusion calls the starting point a conventional single sine; against a B pulse retuned to 230 Hz the V² estimate from Fig. 4 would be only (15.5/9.6)²/2 = 1.3. Table 1 gives 0.71 "mW" with either start, which matches neither Fig. 5 mean (0.96 and 0.44 mJ; 9.6 and 4.4 mW at a 10 Hz repetition rate as in [C-001]).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Conclusion; paper: Fig. 4
- **Summary:** Measured station total falls by about 2.2 over 30 cavities; the single-pulse setting and energy definition are not stated.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
