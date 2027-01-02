# Group C: Decomposition into Hall and Nernst angles

### C-01: ANC magnitude directly related to the sum of the angles

**Claim (verbatim).** "the magnitude of the ANC is directly related to the sum of the anomalous Nernst and Hall angles" (Abstract)

**Internal evidence.** With tanθ_H = σ_yx/σ_xx and tanθ_N = S_yx/S_xx, Eq. (2) rewrites identically as α_yx = σ_xx S_xx (tanθ_H + tanθ_N). I checked this algebra and the numbers (x = 0.15, 80 K: (−9.5)(−0.30) ≈ 2.85 against 2.89). It is a change of variables, not an empirical finding. The prefactor α_xx varies between crystals: from about −11 to −17 A m⁻¹ K⁻¹ at 150 K (Fig. 4a), so the sum alone does not order the ANC: at 80 K x = 0.15 and 0.20 are plotted with the same sum (−0.30, Fig. 4b) and have |α| of 2.9 and 2.4. The paper says as much: "the ANC is equal to multiplying the Peltier conductivity 𝛼𝑥𝑥 by the sum" (p. 8), Fig. 4a plots that factor, and p. 8 notes that α stays small at 10 K despite a large sum because α_xx is small.

SI section 7 identifies σ_xx S_xx with α_xx via Eq. (S4), α_xx = σ_xx S_xx + σ_yx S_yx. With the SI's own matrix (S3) and σ_yx = −ρ_yx/det, the second term has a minus sign, so α_xx = σ_xx S_xx (1 − tanθ_H tanθ_N). The correction is about 14 % at x = 0.15, 10 K and about 1–3 % near 80 K. Eq. (3) for α_yx is unaffected if the prefactor is written as σ_xx S_xx.

**Literature.** The decomposition of a Nernst signal into angle terms is standard [C-007].

**Alternatives.** Not applicable: identity.

**Strongest reading.** At a given σ_xx S_xx, α_yx is proportional to the sum of the two angle tangents. The abstract's "directly related" is that relation, which pp. 7–8 write out with its prefactor, so the claim stands as written. It is an algebraic identity, not an empirical finding, and the SI sign error is a minor correction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), p. 8, Fig. 4a,b; C-007
- **Summary:** An identity, stated with its sample-dependent prefactor on p. 8; the numbers agree with it.

### C-02: Sondheimer cancellation

**Claim (verbatim).** See registry (p. 8).

**Literature.** Wang et al. write ν = S[tanθ_α − tanθ]/B with tanθ_α = α_xy/α: the cancellation is between the Hall angle and the angle of the Peltier tensor, and makes the Nernst signal, hence θ_N, small [C-007]. It is not a cancellation between θ_N and θ_H.

**Strongest reading.** The Nernst angle is small when the Peltier angle nearly equals the Hall angle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** writing θ_N = θ_α − θ_H (small-angle form).
- **Summary:** Sondheimer cancellation is between the Peltier and Hall angles, not the Nernst and Hall angles.

### C-03: The sum is small when undoped and grows with Fe

**Claim (verbatim).** See registry (p. 8).

**Internal evidence.** Fig. 4b (read): at 10 K the sum is +0.30, 0.0, −0.62, −0.78, −0.67 for x = 0 to 0.20; at 80 K +0.11, −0.15, −0.25, −0.30, −0.30. At 10 K its magnitude first falls (0 → 0.05), then rises, then falls; at 80 K it rises up to x = 0.15 and then stays.

**Strongest reading.** The magnitude at x ≥ 0.10 is about two to three times that of x = 0 at 10–80 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** "is larger for x ≥ 0.10".
- **Summary:** Larger at high doping, but not a gradual monotonic increase.

### C-04: Nernst angle goes from negative to positive

**Claim (verbatim).** "The sign of tan 𝜃𝑁A changes from negative to positive and increases monotonically with increasing Fe doping, as shown in Figure 4d." (p. 8)

**Internal evidence.** Fig. 4d shows tanθ_N > 0 for x = 0 and 0.05 at low T and < 0 for x ≥ 0.10. The Fig. 4 caption says "changes from positive to negative". The published version keeps both sentences.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d and caption
- **Would settle it:** "from positive to negative".
- **Summary:** The figure and its caption show the opposite direction.

### C-05: Hall angle consistently positive

**Claim (verbatim).** See registry (p. 8).

**Internal evidence.** Fig. 4c shows tanθ_H ≤ 0 for all x and T; the caption says it "always remains negative".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c and caption
- **Would settle it:** "consistently negative", with the sign convention stated.
- **Summary:** The figure and caption show it negative.

### C-06: Hall-angle sign stable, Nernst-angle sign intrinsically tunable

**Claim (verbatim).** "While the sign of the anomalous Hall angle is relatively stable in a certain material, the sign of the anomalous Nernst angle can be intrinsically tuned." (Abstract)

**Internal evidence.** The authors could reply that their own calculation (Fig. 3d,e) has the intrinsic α change sign with µ while the AHC does not, so tuning is possible in principle; but no µ is assigned to any x, so this does not show that the observed reversal is of that origin. In this series tanθ_H keeps its sign and tanθ_N reverses (Fig. 4c,d; loops in SI Figs. S3, S4). "Intrinsically" is not tested: Fe adds scattering (ρ_xx at 2 K rises from ≈ 53 to 290 µΩ cm) and the paper finds the AHC dominated by extrinsic terms at x ≥ 0.10.

**Literature.** Liu et al.'s Fe-doped self-flux crystals keep the sign of the Nernst signal [C-004]. The effective-model argument that the AHC sign is fixed by chirality is in Ref. [37] [C-010]; it is a model.

**Alternatives.** Extrinsic (scattering) contributions to S_yx that change with Fe content; growth-dependent disorder. Neither is excluded.

**Standard practice.** An intrinsic attribution needs a scaling of the transverse thermoelectric response against scattering, or a chemical-potential shift established independently (P-5, P-17).

**Strongest reading.** In these Sn/Pb-flux crystals Fe substitution reverses the sign of tanθ_N below about 120 K while tanθ_H keeps its sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d; C-004
- **Would settle it:** separating intrinsic and extrinsic parts of α_yx, for example on crystals of varied disorder at fixed x.
- **Summary:** The sign reversal is measured; that it is intrinsic is not shown.

### C-07: Opposite signs cancel in the undoped crystal

**Check.** Fig. 4c,d: tanθ_H ≈ −0.13 and tanθ_N ≈ +0.23 at 80 K for x = 0, sum ≈ +0.1. The corresponding terms in Fig. 2b,c are +1.25 and −2.24.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured terms oppose each other at x = 0.

### C-08: Optimizing the ANC by making the angles act together

**Claim (verbatim).** "Therefore, the ANC can be effectively optimized by regulating these angles to work in concert. This finding is verified by experimental modulation from iron-doped magnetic topological material Co3Sn2S2." (Abstract)

**Internal evidence.** In the series, |α|max is larger once tanθ_N has the sign of tanθ_H (Figs. 2a, 4). But same sign does not order the result: x = 0.20 has the same signs and a similar sum as x = 0.15 and a smaller maximum; α_xx also changes. At 80 K the x = 0.15 value is about 80 % Hall term (2.34 of 2.89), so much of the gain there comes from removing the opposing Nernst term. Fe changes α_xx, tanθ_H and tanθ_N together; no knob moves one angle alone.

**Literature.** In the paper's own Fig. 5, Co2MnGa and UCo0.8Ru0.2Al have large ANC with opposite signs, so a same sign is not required for a large value [C-008].

**Alternatives.** The maximum could rise for reasons other than angle alignment (larger α_xx Hall term); by Fig. 2b the Hall term does rise.

**Standard practice.** A design rule is normally shown in more than one series or predicts an untested case (P-7).

**Strongest reading.** In this Fe series, removing the opposition between the two terms raises |α|; as a sum, α_yx is larger when its two terms add.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4, 5; C-008
- **Would settle it:** the same reversal and gain in a second doping series or material chosen in advance.
- **Summary:** One series fits the rule; Fe moves all factors at once and alignment alone does not order the values.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-08
- Registry changes made in this phase: none
