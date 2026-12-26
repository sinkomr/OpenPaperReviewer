# Group B: time-resolved data and analysis

### B-01: long-lived intensity reduction

**Check.** Fig. 2 shows a drop to about 0.4–0.6 at all fields, persisting to 400 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in all traces.

### B-02: which spot shows the oscillations

**Check.** At 0 and 0.05 T the oscillations are clearly larger in Ψ_II; at 0.4 T in Ψ_I. Between 0.1 and 0.3 T both are weak, so "above it" holds mainly at 0.3–0.4 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low- and high-field behaviour in Fig. 2 matches the statement.

### B-03: intensity ordering between spots

**Claim (verbatim).** "while at ΨI it is higher than ΨII at low fields, this ordering inverts at high fields" (p. 6)

**Internal evidence.** The sentence sits in the discussion of Fig. 2. There the normalized Ψ_I curve is below Ψ_II at 0 and 0.05 T, above it at 0.1–0.2 T and below again at 0.4 T. The statement holds for the unpumped counts of Fig. 1C, not for Fig. 2.

**Strongest reading.** The absolute static intensities invert with field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 1C
- **Would settle it:** Say which quantity (counts or I/I0) is meant.
- **Summary:** True of static counts, reversed for the normalized transients the sentence discusses.

### B-04: |L|(t) independent of field

**Claim (verbatim).** "Notably, the observed 𝑳(𝑡) dynamics are independent of the applied magnetic field strength" (p. 7)

**Internal evidence.** Fig. S2A (field perpendicular to the scattering plane) overlaps at all fields within about ±0.02–0.03. Fig. S2B has the 0.1 T trace higher by about 0.03–0.05 at 300–400 ps. SD2 itself says "below our sensitivity".

**Alternatives.** The S2B reference curves are at angles that are not zero (27° at B = 0), where φ(t) contributes (see B-05).

**Strongest reading.** Any field dependence of |L|(t) is below a few per cent of I0 in the pinned geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, Supplementary Discussion 2
- **Would settle it:** A stated bound from fitted demagnetization amplitudes and times per field.
- **Summary:** Holds within the sensitivity of Fig. S2A; a bound is not quantified.

### B-05: ratio isolates φ(t)

**Claim (verbatim).** "Analyzing the ratio of 𝐼 (𝑡, Ψ) at ΨI and ΨII effectively isolates 𝜑(𝑡, 𝐵) by eliminating the contribution of 𝑳(𝑡)" (p. 7)

**Internal evidence.** The ratio removes |L| only if both spots have equal |L|(t), no domain mixture, and mirror-image rotations φ_I−φ(0) = −(φ_II−φ(0)) (Eq. S3). The mirror rule is inferred from sub-domain arguments using Fig. S3, which take the B = 0 Ψ_I curve as insensitive to φ.

A check from the paper's own figures: at B = 0, Fig. 3A has φ_II rising by about 8 ± 2° by 200–400 ps. Eq. S3 then puts φ_I at about 19°, so Ψ_I intensity should exceed |L|² by cos²19°/cos²27° = 0.894/0.794 = 1.13 (1.10–1.16 for 6–10°), about +0.06 at I/I0 ≈ 0.47. In Fig. S2 the B = 0 Ψ_I curve lies on the pinned-field curves to about 0.02–0.03. Either φ_I moves much less than φ_II, or |L|(t) differs between these data.

Sensitivity: if φ_I were stationary, at 200 ps (I_II/I0 ≈ 0.70, I_I/I0 ≈ 0.48) sin²φ_II = sin²27°×1.46 gives φ_II = 33°, against 36° from Eq. S4's mirror inversion: rotation 6° instead of 9°.

**Literature.** Ref. 14 solved for φ and |L| with four azimuths and corrected domain mixing [C-005].

**Alternatives.** Domain mixture that changes with field also enters the ratio.

**Standard practice.** P-10, P-3: more azimuths, or a fit with mixture and background free.

**Strongest reading.** The ratio gives a measure of rotation whose sign and timing are informative; its size and absolute angle carry an unquantified, possibly tens-of-per-cent, model uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. S1–S6, Fig. 3A, Fig. S2; C-005
- **Would settle it:** Transients at three or more azimuths on one domain, or |L|(t) measured on each spot with its moment pinned.
- **Summary:** Two-spot ratio relies on an untested mirror-rotation assumption that Fig. S2 puts in tension.

### B-06: Eq. S4

**Claim (verbatim).** "dividing it by equation (S1) allows us to determine 𝜑II (𝐵, 𝑡) (equation (S4)) in terms of known quantities" (SD3)

**Internal evidence.** Dividing S2 by S1 with S3 (φ_I = 2φ(0)−φ_II) gives, with a = 2φ(0)+Ψ:
I_r = sin(Ψ+φ_II)/cos(a−φ_II) ⇒ tan φ_II = (I_r cos a − sin Ψ)/(cos Ψ − I_r sin a).
The printed S4 is (I_r cos Ψ − sin a)/(I_r sin Ψ − cos a). Test with Ψ = 0, φ(0) = 27°, φ_II = 32° (so φ_I = 22°, I_r = sin32°/cos22° = 0.5715): derived form gives 32.0°, printed form gives 22.0°, which is φ_I. The curves of Fig. 3A follow the direction of the correct inversion (at B = 0 the data give φ rising), so the error appears to be in the printed equation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. S1–S4
- **Would settle it:** Correct Eq. S4 and confirm the analysis code.
- **Summary:** Printed Eq. S4 returns the other domain's angle; plotted curves match the correct inversion.

### B-07: reorientation direction

**Check.** Fig. 3A: upward drift at 0–0.2 T; initial downward excursion at 0.3 and 0.4 T, which recovers by about 200 ps (0.3 T ends slightly above start). The statement describes the initial direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Initial drift direction changes between 0.2 and 0.3 T, subject to the extraction caveat of B-05.

### B-08: negative Φ is required

**Check.** No fit without the fast negative term, residuals or goodness-of-fit is shown; Φf is fixed to zero below 0.3 T by choice (p. 11) (P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Methods Eq. 7
- **Would settle it:** Fits with and without Φf with residuals.
- **Summary:** Necessity of the extra term is stated without a comparison fit.

### B-09: frequency flat at low field

**Check.** Fig. 3B: 7.4, 7.45, 7.4 GHz at 0, 0.05, 0.1 T, with error bars of a few tenths GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fitted values agree within their bars.

### B-10: frequency increases with field

**Claim (verbatim).** "By employing ultrafast Resonant Magnetic X-Ray Diffraction, we observe a field-dependent increase of coherent magnon frequencies" (Abstract)

**Internal evidence.** ω rises from 7.4 to 9.8 ± 0.3 GHz (0.3 T) and 12.1 ± 0.2 GHz (0.4 T). In Fig. 3A the 0.4 T minima are about 80 ps apart against about 140 ps at 0 T, so the increase is visible without the fit. The 1 mJ/cm2 set shows 10.6 → 14.2 GHz (Fig. S4).

**Literature.** Zero-field frequencies of 6–12 GHz depend on fluence [C-005]; field-induced stiffening above a reorientation is expected [C-004].

**Alternatives.** Heating changes with field are unlikely at fixed fluence. The 0.2 T point has almost no oscillation and carries little weight.

**Standard practice.** t0, damping times and covariances are not reported (P-3); the effect is much larger than these matter.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Higher-field frequency increase is large, visible in the traces and repeated at lower fluence.

### B-11: amplitude reversal

**Claim (verbatim).** "and a reversal in their oscillation amplitude." (Abstract)

**Internal evidence.** Fig. 3A at 0.3–0.4 T starts with a dip, at 0–0.1 T with a rise; Ω0 goes 6.0 → −1.3. In raw data, Ψ_I at 0.4 T shows an early dip and oscillation (Fig. 2). Fig. S4 shows the same at 1 mJ/cm2, partly with reused Ψ_II traces.

**Alternatives.** A sign flip could come from swapping which spot carries the signal if the mirror rule failed (B-05). The sign-sensitivity of each spot, I_I ∝ cos², I_II ∝ sin², still gives opposite rotations for an early Ψ_I dip at 0.4 T and a Ψ_II rise at 0 T if the domains are mirror partners.

**Standard practice.** A fit with free phase would show whether the change is a sign flip or a phase shift; the fit fixes sin(ωt) (P-4).

**Strongest reading.** The early-time rotation reverses between low and high field, given the domain assignment.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Early response reverses sign at high field, assuming the two spots are mirror-equivalent domains.

### B-12: reversal coincides with drift direction

**Check.** Both change between 0.2 and 0.3 T in Fig. 3; Φf is allowed only from 0.3 T (p. 11), so the fit partly builds in the coincidence, but the raw Fig. 3A traces show it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both changes appear between 0.2 and 0.3 T.

### B-13: lower fluence

**Check.** Fig. S4 shows similar curves and trends. Only five fields; Ψ_I at 0 T is reused for 0.05 T and Ψ_II at 0.2 T for 0.3 and 0.4 T (the text also lists 0.1 T, which S4A does not show), so these angles are not independent measurements. The reuse is disclosed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Discussion 4, Fig. S4
- **Would settle it:** Both spots measured at each field at 1 mJ/cm2.
- **Summary:** Similar trends, but several 1 mJ/cm2 points reuse traces from other fields.

### B-14: consistent with ref. 14

**Check.** Ref. 14 reports 6–12 GHz falling with absorbed fluence [C-005]. 10.6 and 7.4 GHz lie in that range; without the absorbed fluence here the values cannot be compared point by point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Quote absorbed fluences and compare with ref. 14's curve.
- **Summary:** Within the reported range, but the two fluence scales are not matched.

### B-15: fit function

**Check.** Eq. 4 is sin(ωt), which needs angular frequency; Fig. 3B's ω in GHz matches the ordinary frequency read from the traces (about 7.5 GHz for a period near 130 ps), so a 2π is missing in Eq. 4. Ω0 has no unit on the axis (degrees presumably). t0 and τ_damp are not reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 3
- **Would settle it:** Write sin(2πft) and give the other fit parameters.
- **Summary:** Plotted ω is ordinary frequency while Eq. 4 is written for angular frequency.

### B-16: counting errors

**Check.** For a rate R counted for time T the Poisson error is √(R/T), not √R, unless T = 1 s. The acquisition time is not given (P-3, P-9). Scatter in Fig. 3A is comparable to the bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 11
- **Would settle it:** State the counting time per point and how the bars were computed.
- **Summary:** Square root of a count rate is a correct error only for one-second counting, which is not stated.

## Group B summary

- Verdicts: 7 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-10, B-11
- Registry changes made in this phase: none
