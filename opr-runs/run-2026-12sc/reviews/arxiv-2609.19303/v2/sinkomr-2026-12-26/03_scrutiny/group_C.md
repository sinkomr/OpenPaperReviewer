# Group C: Ambegaokar–Halperin analysis

### C-01: AH fit

**Check.** Eq. 6 with these values reproduces the digitized data with rms about 0.4 Ω, including the low-resistance tail (0.0056 Ω against about 0.006 Ω at 65 K). It misfits near its Tc: 20.9 Ω against 19.3 Ω at 90 K. No parameter uncertainties are given (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fit captures the principal features, with a visible mismatch near 92 K.

### C-02: Meaning of the AH Tc

**Claim (verbatim).** "It is therefore interpreted as an effective mean-field or local-pairing scale rather than the temperature at which global zero resistance is established." (Sec. IV B)

**Internal evidence.** Tc = 92 K is a parameter of a single-junction form with an assumed Ic ∝ (1 − T/Tc). It has no quoted uncertainty, and the fitted curve has a kink there that the data do not show: at 92 K the data are about 20.1 Ω, the model 22 Ω, and the data keep rising to about 110 K.

**Literature.** The AH calculation concerns thermal noise in one junction [C-004]; it does not by itself identify a pairing temperature of a film. The closeness to the optimal Tc of Bi-2212 is noted by the paper, but the paper's own Sec. IV A puts this film at p ≈ 0.129 if its lower Tc0 is due to doping, away from the optimum.

**Alternatives.** A fit-defined endpoint of the Josephson energy, or the edge of ordinary fluctuation rounding, would give a similar number. Nothing measures pairing.

**Standard practice.** A pairing onset is normally identified by a spectroscopic or thermodynamic probe, or by fluctuation-conductivity analysis (P-5).

**Strongest reading.** The resistive transition has begun by about 92 K, and an AH form with linear Ic(T) places its zero-coupling temperature there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B, Fig. 5a; C-004
- **Would settle it:** Fluctuation conductivity or spectroscopy on this film, and the fit uncertainty on Tc.
- **Summary:** 92 K is a fit parameter of an assumed form, not an independently established local-pairing temperature.

### C-03: Coupling energy values

**Check.** Ic = 5.5×10⁻⁵ × (1 − 90/92) = 1.20×10⁻⁶ A; EJ = ħIc/2e = 3.94×10⁻²² J; EJ/kBT = 0.32; EJ = kBT at 86.0 K. All agree with the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces.

### C-04: Arrhenius energy

**Claim (verbatim).** "giving an effective activation energy ∆U = 2.71×10−21 J." (Sec. IV B, Fig. 5a inset)

**Internal evidence.** The text takes R ∝ exp(−ΔU/kBT) over 85 to 86 K. From the data digitized from the vector plot of Fig. 5a and 5b, R ≈ 12.0 Ω at 85 K and 13.9 Ω at 86 K, so Δln R ≈ 0.15 to 0.17 over Δ(1/T) = 1.37×10⁻⁴ K⁻¹, and ΔU ≈ 1.5×10⁻²⁰ J (least-squares slope 1.43 to 1.46×10⁻²⁰ J). That is about 5 times 2.71×10⁻²¹ J. The quoted value would need R to change by only 2.7% between 85 and 86 K. The paper's own AH curve gives 1.7×10⁻²⁰ J over the same interval. No least-squares window centred on 85.5 K, from 1 to 30 K wide, gives less than 1.4×10⁻²⁰ J; slopes as small as the quoted value occur only near 89–93 K, where R levels off, away from the 85–86 K the text calls the central part of its interval.

**Literature.** None needed.

**Alternatives.** A different fit interval does not explain it: slopes only grow toward lower temperature (about 4×10⁻²⁰ J at 66 to 75 K).

**Standard practice.** Fit interval, points and uncertainty are normally shown; the inset shows no line that can be read off (P-9).

**Strongest reading.** The resistance is steeply temperature dependent in the transition, with an apparent activation energy of order 10⁻²⁰ J.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5b and Sec. IV B
- **Would settle it:** Show the fitted line, interval and data points in the Arrhenius plot and recompute ΔU.
- **Summary:** The plotted R(T) gives about 1.5×10⁻²⁰ J over 85–86 K, about five times the quoted 2.71×10⁻²¹ J.

### C-05: Arrhenius against 2EJ

**Claim (verbatim).** "This agreement provides a useful consistency check between the two analyses and supports thermally activated phase dynamics as an important contribution to the measured dissipation." (Sec. IV B)

**Internal evidence.** The match of 2.71×10⁻²¹ J with 2EJ = (2.36 to 2.76)×10⁻²¹ J is the whole check. The first number does not follow from the data (C-04). The comparison is also the wrong one: for a barrier that depends on T, the slope −kB d ln R/d(1/T) of Eq. 6 is 2EJ(0) I1(x)/I0(x), with x = EJ(T)/kBT, not 2EJ(T). With EJ(0) = 1.81×10⁻²⁰ J and x ≈ 1.08 this is about 1.7×10⁻²⁰ J, which the data match (about 1.5×10⁻²⁰ J).

**Literature.** Eq. 6 is the paper's AH form [C-004, abstract only]; the slope follows by differentiating it.

**Alternatives.** The slope agreement between data and AH curve is automatic for a fit to those data, so it is not an independent test.

**Standard practice.** An activation analysis of a T-dependent barrier normally accounts for dΔU/dT (P-9).

**Strongest reading.** The AH curve, fitted to R(T), has a local slope close to that of the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 5a and Eq. 6
- **Would settle it:** An independent test of phase dynamics, such as current-voltage curves or field dependence.
- **Summary:** The claimed agreement rests on a slope the plotted data do not have, and compares it with 2EJ(T) instead of the model's own slope.

### C-06: Resistance floor

**Check.** Fig. 5b shows the measured signal flattening between about 0.002 and 0.05 Ω below about 66 K while the AH curve keeps falling; the paper offers the voltage resolution as a possible reason.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the plotted data.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
