# Phase 3: Group A: Cavity and measurement

### A-01: reaches an intrinsic quality factor of Q0 = 3.3 × 109 at

**Claim (verbatim).** "reaches an intrinsic quality factor of Q0 = 3.3 × 109 at 1.5 K" (Abstract; p. 3; p. 8)

**Internal evidence.** Fig. 1b, curve 2, shows one cavity, one treatment. Its lowest-temperature point is at 1.55 K, Q0 ≈ 3.0×10^9 with a bar of about 2.5–3.5×10^9 (read, ±0.05 decade); 3.3×10^9 at 1.5 K is a short extrapolation or a point not plotted. With Qext,1 = 1.3×10^8, β1 = Q0/Qext,1 ≈ 25 and QL = 1.25×10^8, only 4% below Qext,1. From 1/Q0 = 1/QL − 1/Qext: dQ0/Q0 = 26 dQL/QL − 25 dQext/Qext; holding QL fixed, a 1% change of Qext,1 moves Q0 to between 2.6 and 4.4×10^9.

**Literature.** Holzbauer et al. [C-007] give ΔQ0/Q0 = sqrt[(Δτ/τ)^2 + (Δβ/β)^2/(1+1/β)^2] and Δβ/β = (√2/4)(β − 1/β) ΔP/P for equal fractional power errors. At β = 25, Δβ/β ≈ 8.8 ΔP/P, so ΔP/P = 2% gives about 17% and 5% gives about 43% on Q0 (my calculation). The bars in Fig. 1b are about ±17%, which would need power calibration near 2%; neither is stated.

**Alternatives.** Power calibration error, coupler directivity or a circulator reflection [C-007] would each shift Q0 without adding scatter. Nothing in the paper excludes them: no second coupling setting, repeat cooldown or calibration is reported (P-3, P-4, P-9). The authors could reply that Qext,1 stayed constant during cooldown (p. 3) and that β1 is near 1 where Q0 is near 1×10^8, so Qext can be fixed well there, and that the ±17% bars already include calibration. The paper states neither how Qext,1 was fixed at 1.5 K nor its precision, and the factor 25 applies to whatever error that value carries.

**Standard practice.** A careful value uses β near 1 or a propagated uncertainty that states the calibration. (P-2, P-3, P-4, P-8, P-9)

**Strongest reading.** A bulk Nb coaxial cavity of this design reaches Q0 of order 3×10^9 near 1.55 K, uncertain by an amount the paper does not establish.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b curve 2; paper: p. 3, Qext,1; C-007
- **Would settle it:** Repeat at 1.5 K with β1 near 1 (shorter coupler pin), or publish the calibration and a propagated uncertainty.
- **Summary:** Data give about 3×10^9 at 1.55 K, but with β1≈25 the systematic uncertainty can far exceed the plotted bars.

### A-02: A nominally identical cavity coated with Nb3 Sn sustains Q0

**Claim (verbatim).** "A nominally identical cavity coated with Nb3 Sn sustains Q0 = 5 × 108 up to 4 K, comparable to that of a bulk-niobium cavity operated at 2 K" (Abstract; p. 3)

**Internal evidence.** Curve 5 is 6.4×10^8 at 1.5 K and about 4.5×10^8 at 4.0 K, falling to 2.5×10^8 at 4.27 K. Bulk Nb at 2 K is 2.7–5.5×10^8. 'Sustains 5×10^8' is a rounded value.

**Literature.** Consistent with the low BCS resistance expected of Nb3Sn; no outside source is needed.

**Alternatives.** β1 ≈ 4–5 here, so the coupling sensitivity of A-01 is much weaker and does not change a comparison good to a factor of order unity.

**Standard practice.** One coated cavity (Cavity 1, after its earlier treatments), one cooldown; adequate for an order-of-magnitude comparison.

**Strongest reading.** As written, to reading accuracy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curve 5 stays at 4.5–6.4×10^8 to 4.0 K, matching the bulk-Nb curves at 2 K (2.7–5.5×10^8).

### A-03: saturates below ∼ 2 K, where the temperature-independent

**Claim (verbatim).** "saturates below ∼ 2 K, where the temperature-independent residual resistance dominates." (p. 3)

**Internal evidence.** Curve 2 rises from about 5×10^8 at 2.0 K to 3×10^9 at 1.55 K, a factor of 5–6; curve 4 roughly triples. Neither is flat.

**Literature.** Not needed.

**Alternatives.** An estimate supports the figure: Rs = G/Q0 = 66 Ω/3.3×10^9 = 20 nΩ, while the usual Nb BCS fit, (2×10^-4/T)(f/1.5 GHz)^2 exp(−17.67/T) Ω (recalled, not verified), gives about 13 nΩ at 1.5 K and 5.4 GHz, so BCS loss would still be a large part.

**Standard practice.** A residual resistance is obtained by fitting Rs(T); no fit is shown.

**Strongest reading.** Curves 1, 3 and 5 flatten more than 2 and 4; the best data do not saturate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b curves 2 and 4
- **Would settle it:** Fit Rs(T) = R_BCS(T) + R_res to curve 2, ideally with data below 1.5 K.
- **Summary:** Curves 2 and 4 are still rising steeply at the lowest temperature plotted.

### A-04: Curve 2 lies well above curve 1 below 2 K.

**Check.** Curve 2 lies well above curve 1 below 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curve 2 lies well above curve 1 below 2 K.

### A-05: processed with state-of-the-art high-Q surface

**Claim (verbatim).** "processed with state-of-the-art high-Q surface treatments" (Abstract)

**Internal evidence.** The sequence is BCP and vacuum heat treatments. The best result (curve 2) follows 10 µm of BCP applied after the 300 °C bake, so the final surface is a chemically etched one.

**Literature.** Mid-temperature annealing gives its benefit as a final surface treatment [C-001].

**Alternatives.** The gain of curve 2 over curve 1 may be removal of a lossy baked surface rather than a synergy.

**Standard practice.** Current recipes (electropolishing, doping, mid-temperature bake as last step) are not used or compared.

**Strongest reading.** Standard BCP and annealing treatments were applied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-001
- **Would settle it:** Measure a cavity with the mid-temperature bake as the final step, and one with BCP alone.
- **Summary:** The best surface is a BCP-etched one; the 10 µm etch removes the layer the 300 °C bake had modified.

### A-06: Q0 showed no dependence on input power; at these photon

**Claim (verbatim).** "Q0 showed no dependence on input power; at these photon numbers any two-level-system (TLS) loss is saturated." (p. 3)

**Internal evidence.** No figure or number shows Q0 against power.

**Literature.** TLS saturation at ~10^12 photons is expected.

**Alternatives.** Not applicable.

**Standard practice.** A plot of Q0 against stored photon number is normal. The single-photon regime relevant to quantum memories was not probed.

**Strongest reading.** TLS loss is very probably saturated; power independence itself is asserted only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Plot Q0 against photon number for curve 2.
- **Summary:** No Q0-versus-power data are shown, over a claimed six decades of drive.

### A-07: This value is among the highest reported for a niobium

**Claim (verbatim).** "This value is among the highest reported for a niobium coaxial resonator [24, 25] and was achieved well above millikelvin temperatures." (p. 8)

**Internal evidence.** Rests on A-01.

**Literature.** Takenaka et al. report Qint ≳ 3×10^9 at single-photon level below 20 mK [C-001]; Oriani et al. ≳ 1.4×10^9 at single-photon level [C-002].

**Alternatives.** The present value is at high drive, where TLS loss is saturated, so it is not like for like.

**Standard practice.** The comparison should state photon number. (P-7)

**Strongest reading.** Comparable to the best cited coaxial values, under easier TLS conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: p. 3
- **Would settle it:** Measure Q0 near single-photon occupancy.
- **Summary:** Numerically true against 3×10^9 and 1.4×10^9, but those are single-photon values and A-01's uncertainty applies.

### A-08: True; curve 3 is in fact about four times lower than curve 2.

**Check.** True; curve 3 is in fact about four times lower than curve 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True; curve 3 is in fact about four times lower than curve 2.

### A-09: raised Q0 at 1.5 K to 1.4 × 109

**Claim (verbatim).** "raised Q0 at 1.5 K to 1.4 × 109 (4)" (p. 3)

**Internal evidence.** Curve 4 reads 1.4×10^9. It is the first curve for Cavity 1.

**Literature.** Not needed.

**Alternatives.** Cavity-to-cavity differences.

**Standard practice.** A before-and-after comparison is needed for 'raised'.

**Strongest reading.** Cavity 1 had Q0 = 1.4×10^9 after that sequence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; p. 2
- **Would settle it:** Show Cavity 1 before the treatment, or say 'gave'.
- **Summary:** 1.4×10^9 is shown, but no earlier measurement of Cavity 1 shows that the treatment raised it.

### A-10: Routine practice; sensors are outside the chamber, not at the cavity.

**Check.** Routine practice; sensors are outside the chamber, not at the cavity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine practice; sensors are outside the chamber, not at the cavity.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
