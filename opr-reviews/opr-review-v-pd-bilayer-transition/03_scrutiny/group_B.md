# Group B: Transport measurements and upper critical field

Re-read before this group: Sec. II (pp. 2–3), Sec. III A (p. 3), Tables I and II, Fig. 2, S1, S3.

### B-01: Measurement configuration

**Check.** The configuration is stated in full (instrument, four-probe ac, 1 mA, 33.6 Hz, perpendicular field), with contact spacings in S1 and ohmic contacts at 4 K up to 10 mA in S5. What is not stated: thermometry, settling time at each set point, and whether the field was swept or stepped with settling (P-51–P-54). These are gaps in description, not evidence of a problem. The 1 mA drive matters for the low-resistance tail; that is taken up in D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Sheet resistance from geometric factors

**Claim (verbatim).** "Sheet resistances R□ = F R are obtained with geometric factors F calculated from the contact positions [29]." (Sec. II, p. 2)

**Internal evidence.** S1 gives Eq. (S1), the contact spacings, the distance to the nearest edge and F = 2.385 (122 Å) and 2.194 (90 Å), against 4.196 and 3.092 for an infinite sheet. The image correction is therefore large (factor 1.4–1.8). The diagonal rows give sheet resistances 18% and 30% lower (Table II: 3.10 vs 2.5 Ω; 9.98 vs 7.0 Ω), which the paper takes as the systematic uncertainty. The model keeps one image at the nearest edge of a 10 × 10 mm² square and treats the bonds as points; the other three edges and the finite bond size are not included. Table II nevertheless quotes R□ = 9.98 Ω to three significant figures without an uncertainty.

**Alternatives.** Not applicable (method claim); the question is accuracy.

**Standard practice.** P-28 (formula assumptions) and P-29 (independence of contact pair) are addressed by the second row, which shows a discrepancy of up to 30%. A van der Pauw measurement or a patterned bar would remove the geometry uncertainty.

**Strongest reading.** The method is described and reproducible; the resulting R□ is uncertain by about 20–30%, more than Table II's precision suggests. The ratio of the two films' sheet resistances (3.2 edge rows, 2.8 diagonal rows) is less affected, and that ratio is what the later arguments use.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S1, Table II
- **Would settle it:** a van der Pauw measurement, or a patterned Hall bar, on each film at 5–10 K.

### B-03: Only the 122 and 90 Å films superconduct above 1.9 K

**Check.** Table I lists Tc < 1.9 K for the 49, 58 and 75 Å films. No R(T) curves are shown for those three, so the statement rests on the table entry; for a negative result above the base temperature that is ordinary practice.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Definition and robustness of Tc

**Check.** The criterion (intercept of a linear fit to H50) is stated, with standard errors that include the Tc–S covariance (S3, correlation −0.88, −0.89) and systematic shifts from window choice (−10 to +9 mK, −3 to +3 mK) and from the WHH form (20 and 1 mK lower). All are within the stated 0.02 K. One further systematic is not folded in: S5 reports that the zero-field midpoint shifts down by 10–12 mK per decade of current, and the fits are at 1 mA. This is of the same size as the stated systematic and does not affect any conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Linear GL down to t = 0.6, WHH 7.5% below

**Check.** Recomputed the dirty-limit WHH curve without spin terms (Eq. S2) numerically: at t = 0.6 it gives µ0Hc2/(STc) = 0.370 against 0.400 for the line, i.e. 7.5% below, and 0.693 at t → 0, as S3 states. Fig. 2(c) shows the 122 Å points on the line, and S3 reports a WHH rms deviation 2.4–3.6 times larger than the linear fit. The cited departure of S/N multilayers from single-layer WHH is consistent with the abstract of Ref. [16] (C-007), which reports positive curvature near Tc and a modified Hc2(T) in S/N multilayers.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: ξ(0) ≈ 22 nm in both films

**Check.** From Eq. (1), ξ(0) = [Φ0/(2πSTc)]^1/2. 122 Å: STc = 0.206 × 3.189 = 0.657 T, ξ(0) = 22.4 nm; 90 Å: STc = 0.313 × 2.125 = 0.665 T, ξ(0) = 22.3 nm. Both agree with Table II.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Nearly the same extrapolated resistive upper critical field

**Claim (verbatim).** "The two films have nearly the same extrapolated resistive upper critical field but exhibit a different response." (Abstract)

**Internal evidence.** Table II: µ0H50(0) = 0.655(2) and 0.666(5) T from the linear form, 0.489(4) and 0.470(4) T from WHH. The two films differ by 2% (linear) or 4% (WHH), while the two forms differ by 25–30%. For the 90 Å film the data cover only t > 0.9, so its extrapolated value is in effect S·Tc times the form's factor; the comparison is therefore really a comparison of S·Tc (0.657 vs 0.665 T), which is well determined. The S range from the 10% and 90% criteria (0.20–0.24 and 0.26–0.35 T/K) shows that the value depends on the criterion, which the paper states.

**Literature.** WHH [28] and Biagi et al. [16] (C-007) are used for the model dependence; the paper presents both extrapolations.

**Alternatives.** The agreement could be coincidental in the sense that two different films happen to have the same S·Tc; the paper claims no more than the equality.

**Standard practice.** P-26 asks whether a resistive Hc2 is compared with a thermodynamic one; it is not, and the paper calls it a "resistive estimate". That is acceptable for a comparison between two films measured the same way.

**Strongest reading.** With the same resistive criterion and extrapolation, the two films have Hc2(0) estimates equal within a few percent, under either form.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 2, S3

### B-08: Dirty-limit diffusion constant

**Check.** Recomputed D = 4kB/(πeS): 5.33 cm²/s (S = 0.206 T/K) and 3.51 cm²/s (S = 0.313 T/K), agreeing with Table II. The dirty-limit premise rests on the low RRR (< 6) and on the resistivity bound; the paper does not estimate the mean free path or compare it with ξ0 directly. A rough check from the paper's own values is consistent: the resistivity lower bounds of 3.8 and 9.0 µΩ cm are of the order expected for short mean free paths in a transition metal, and the D values are themselves small. The label "effective D of the bilayer" is appropriate given that S is a bilayer property (S7).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-06, B-07, B-08
- Registry changes made in this phase: none
