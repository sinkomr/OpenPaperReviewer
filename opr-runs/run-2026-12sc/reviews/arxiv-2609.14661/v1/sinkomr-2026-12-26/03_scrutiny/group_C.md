# Group C: Josephson junction

### C-01: transition and Fraunhofer-like response

**Check.** Fig. 3a shows the transition; Fig. 3b shows a central lobe and side lobes with minima near ±5, ±11 and ±17 G. The envelope falls more slowly than an ideal sinc (first side lobe about 0.44 of the central maximum, against 0.22), which the text acknowledges. One curve and one map.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both features are visible in Fig. 3.

### C-02: weak-link operation under LN2 conditions

**Claim (verbatim).** "provide complementary evidence that the junction retains Josephson weak-link operation under liquid-nitrogen conditions." (Sec. 3.3)

**Internal evidence.** R(T) is zero within noise from 77 to 81 K. The temperature of the field sweeps behind Fig. 3b is stated in neither Sec. 2.5 nor the caption. The A–H line of Fig. 3a is reproduced (rms 4×10⁻⁵ Ω) by R = R_N [I0(γ/2)]⁻², γ = γ0 (1 − T/Tc)^n / (T/Tc), with R_N = 0.417 Ω, γ0 ≈ 920, n = 2.03 and Tc = 89.001 K. Taking γ = ħIc/(e k_B T) (a textbook form, written from recollection), this implies Ic ≈ 30 µA at 77 K (an extrapolation below the 81–87 K fit range, so a rough guide only), about one eighth of the 222.5 µA in Fig. 3b.

**Literature.** Ref. 26 reports Ic of 31–140 µA and R_N of 0.31–0.49 Ω for five junctions of this process [C-001].

**Alternatives.** Fig. 3b was taken well below 77 K, or on a different or wider junction, or the A–H parameters do not extrapolate to 77 K. The paper excludes none.

**Standard practice.** State temperature and device with every transport figure (P-8).

**Strongest reading.** The junction has zero resistance at 77 K at the measuring current; a field-modulated critical current is shown at an unstated temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5; paper: Fig. 3; C-001
- **Would settle it:** the temperature and device identity of Fig. 3b.
- **Summary:** The field map's temperature is not given, and its Ic is far above the R(T) fit's extrapolation to 77 K.

### C-03: A–H exponent

**Claim (verbatim).** "The selected 81–87 K interval was described by the conditional Ambegaokar–Halperin model, yielding neff = 2.03." (Sec. 3.3)

**Internal evidence.** The plotted line is a good fit, and a free fit to the digitized data returns n = 2.03. It depends on R_N, which is not reported and equals the shoulder of the curve (about 0.42 Ω), not the 3.6 Ω above the main step. Fixing R_N = 0.5 Ω gives n = 1.43 with a worse fit (rms 0.017 Ω against 0.005 Ω). No uncertainty, γ0 or Ic0 is given.

**Literature.** Ref. 23 was not opened.

**Alternatives.** The shoulder value is physically reasonable for the junction's R_N (compare [C-001]), so the choice is defensible; it just is not stated.

**Standard practice.** Report all fitted parameters (P-16).

**Strongest reading.** With R_N ≈ 0.42 Ω, the foot is described by n ≈ 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Sec. 2.5
- **Would settle it:** R_N, γ0 and their uncertainties.
- **Summary:** n = 2.03 holds only for an unreported R_N near 0.42 ohm.

### C-04: central Ic and side lobes

**Claim (verbatim).** "The offset-corrected differential-resistance map displayed a central maximum critical current of 222.50 µA and two resolved side lobes" (Sec. 3.3)

**Internal evidence.** The central apex reads about 220 ± 5 µA, consistent. The map shows three side lobes on each side, not two. Five significant figures carry no stated uncertainty.

**Literature.** None needed.

**Alternatives.** "Two" may mean the first pair; the sentence does not say so.

**Standard practice.** Uncertainty on Ic (P-2).

**Strongest reading.** Ic ≈ 220 µA with at least two, in fact about three, side lobes per side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** a corrected lobe count and an uncertainty on Ic.
- **Summary:** The current agrees with the map; the lobe count understates what is plotted.

### C-05: transition temperatures

**Check.** With a normal-state value of 3.5–3.65 Ω the curve gives T10 = 85.7–85.9 K, T50 = 88.2 K, T90 = 88.9–89.1 K, consistent with the text. T10 lies on the junction foot and T90 on the film step, so the 3.3 K "width" spans two transitions. The "standard-pressure-anchored temperature axis" is not explained, and the millikelvin digits carry no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The values read back from the plotted curve.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
