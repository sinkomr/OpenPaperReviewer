# Phase 3: Group A, Samples and measurement conditions

### A-01: two devices, three segments

**Check.** Consistent in text, Methods and caption; AFM images show the layout. Two devices, each one flake, is the whole sample set (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated consistently and shown by AFM.

### A-02: no electronic heating

**Claim (verbatim).** "magneto-transport measurements were performed by using low-noise lock-in amplifiers, with low-enough signals so as to avoid electronic heating" (Methods, p. 10; supplementary section 4, p. 24)

**Internal evidence.** Fig. S4b (read ±0.02): δGrms/δGrms(6 nA) = 1.00, 0.93 at 60 nA, 0.78 at 120 nA, 0.58 at 250 nA. There is no point below 6 nA, so a plateau is not demonstrated. The text says measurements use 'the maximum current level that corresponds to the departure from the plateau'. Calculation: segment A 1-4 has G ≈ 8 e²/h, so R = 25.8 kΩ / 8 = 3.2 kΩ. At 60 nA, V = 0.19 mV and eV/kB = 2.2 K, against T = 50 mK (kBT/e = 4.3 µV). Even if the voltage drops over independent coherent sections of length about 0.5 µm (seven in 3.5 µm), each sees about 28 µV, or 0.32 K.

**Literature.** The criterion eV ≤ kBT is the one used in the GaMnAs study the paper cites [C-002].

**Alternatives.** Weak temperature dependence of δGrms between 50 mK and 1 K could come from an electron temperature well above 50 mK at the lowest point. Nothing excludes this for segments other than A 1-4, and for A 1-4 the data show a 7% drop at 60 nA. A 7% error in the 50 mK point would change β by only about 0.02 (ln 1.07 / ln 100), and the per-section bias at 6 nA (about 0.03 K) is already below 50 mK.

**Standard practice.** Current series at each base temperature and for each segment (P-3).

**Strongest reading.** At 50 mK the fluctuation amplitude of one segment changes by less than about 10% between 6 and 60 nA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4b and p. 24; Fig. 1c conductance of segment 1-4
- **Would settle it:** Amplitude against current at 50 mK down to below 1 nA for each segment, with the currents used at 1 K and 5 K.
- **Summary:** Only one segment is tested and 60 nA lowers its amplitude by 7% against the paper's own eV ≤ kBT rule; the effect is too small to change the conclusions.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
