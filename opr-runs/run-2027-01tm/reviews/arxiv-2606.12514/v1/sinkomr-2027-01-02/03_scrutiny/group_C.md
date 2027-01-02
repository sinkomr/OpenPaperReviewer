### C-01: High-field window favours harmonics

**Check.** Fig. 4(b,c): at 1/B_m = 1/4 T⁻¹ the fundamentals (about 0.35, 0.43) exceed the second harmonics (0.16, 0.20); at 1/12 T⁻¹ the fundamentals (about 0.17, 0.2) are well below harmonics p = 2, 3, 5 (0.4–0.7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 4(b,c).

### C-02: Peaks move to higher field with harmonic index

**Check.** Peak fields read from the vector paths of Fig. 4(e) rise monotonically from 4.93 T (p = 1) to 13.25 T (p = 13). The half-maximum onsets also rise, apart from p = 9 (9.5 T) lying below p = 8 (10.1 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted curves show it; what causes it is judged in C-03.

### C-03: Field non-monotonicity ascribed to ∂R_T/∂T

**Claim (verbatim).** "these contributions increase monotonically with increasing B, so that the non-monotonic ﬁeld dependence of the TM-dHvA amplitudes versus B can be ascribed to ∂RT /∂T ." (p. 4–5)

**Internal evidence.** If every other factor rises with B, as the sentence says, the product must peak at a field at or above the peak of |∂R_T/∂T|. At fixed T that peak is at x = 2.51, that is B = 5.86 T·(pm*/m_e)·(T/K). For m* = 0.362 m_e and 690 mK it is 2.0 T (p = 1), 13.2 T (p = 9), 14.7 T (p = 10), 17.6 T (p = 12) and 19.0 T (p = 13). The maxima in Fig. 4(e) are at 4.93, 12.07, 12.46, 12.82 and 13.25 T. For p = 9, 10, 12, 13 they lie below the limit, and the curves fall by about 30–35 % towards 15 T where |∂R_T/∂T| alone (p ≥ 10) still rises. Dingle damping only increases the gap. The peak-position test depends on the mass: with the 0.25 m_e per index that the 5× and 10× temperature curves give (D-05), the derivative-only peaks (10.1, 12.1, 13.1 T for p = 10, 12, 13) lie below the observed maxima. The fall at high field does not depend on it: if the other factors rise with B, the amplitude cannot drop faster than |∂R_T/∂T|. From the observed peak field to 15 T the derivative alone keeps at least 0.72, 0.79, 0.82, 0.87, 0.95 and 0.98 for p = 7, 8, 9, 10, 12, 13 (0.25 m_e per index; larger masses keep more), while Fig. 4(e) keeps 0.55, 0.31, 0.69, 0.64, 0.68 and 0.71.

**Literature.** The LK form with a Dingle factor is as written in [C-002].

**Alternatives.** Filtering distortion: a single peak cut out of the FFT and transformed back is smoothed in 1/B, and 15 T is the end of the record. This review simulated that procedure (LK amplitude, √B prefactor, window 1/15–1/2 T⁻¹, rectangular cuts of ±10 to ±40 T, Dingle temperature 0 to about 1 K): envelopes that rise monotonically to 15 T acquire maxima between 10.5 and 13.7 T for p = 10–13 and drop at 15 T to 0.5–0.95 of maximum. The paper does not give the cut widths. A sample temperature below 0.48 K during a nominal 690 mK sweep would also move the p = 13 peak, but nothing indicates it. Field dependence of ΔT or of the thermometer is not reported.

**Standard practice.** P-6, P-18: the filter was not tested on a calculated signal and no amplitude from windowed FFTs is shown for comparison.

**Strongest reading.** For low harmonics the maxima lie above the derivative-only limit and are compatible with ∂R_T/∂T plus Dingle damping. For p = 7–13 the fall at high field is steeper than ∂R_T/∂T allows if the other factors only rise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (5), Fig. 4(e), p. 4–5
- **Would settle it:** Pass a calculated LK signal through the same IFFT procedure, and overlay Fig. 4(e) with that model; repeat with the field record extended or the analysis restricted away from its ends.
- **Summary:** High-harmonic amplitudes fall towards 15 T faster than ∂R_T/∂T allows if other factors only rise; the processing can produce this.

### C-04: Field window selects mass ranges

**Claim (verbatim).** "By selecting an appropriate ﬁeld range, one can thus enhance or suppress contributions from speciﬁc cyclotron mass ranges." (p. 5)

**Internal evidence.** Fig. 4(b,c,e) show relative weights changing with field. The selection is broad: the 1× curve is still 0.30 of its maximum at 12 T and 0.17 at 15 T; curves for p = 3–7 are above 0.7 of maximum at 12 T. Fig. 4(e) normalizes every curve to its own maximum, so it shows no relative amplitudes.

**Literature.** No outside source needed.

**Alternatives.** In conventional dHvA, Dingle and temperature damping also favour higher harmonics at higher field; no measurement separates that from the effect of ∂R_T/∂T. For high p, filtering shapes the curves (C-03).

**Standard practice.** P-4: no conventional-dHvA comparison on the same crystal.

**Strongest reading.** Choosing the field window changes which harmonics carry the most weight in this sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b,c,e)
- **Would settle it:** Absolute amplitudes against B for each harmonic, compared with an LK model with and without the derivative, and with conventional dHvA.
- **Summary:** Relative weights shift with field, but the selection is broad and not isolated from ordinary damping or processing.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
