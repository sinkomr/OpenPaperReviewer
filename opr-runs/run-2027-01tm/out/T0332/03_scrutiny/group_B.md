# Scrutiny, group B: Samples and heat capacity

### B-01: Sharp transition at 4.3 K

**Check.** Fig. 1(a) shows a transition of about 0.2 K width at 4.3 K. The Fig. 1(b) jump spans about 4.1–4.6 K, and the model curve uses a jump near 4.4 K. Bulk superconductivity near 4.3 K stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Resistance falls to zero near 4.3 K; the heat-capacity jump is broader and centred slightly higher.

### B-02: Normal-state heat capacity

**Claim (verbatim).** "The normal-state heat capacity of PdTe can be well described by the formula C/T = γn +αT 2 +βT 4 , where the electronic heat capacity coeﬃcient γn =8.49 mJ/(mol*K2 )" (Results; Fig. 1(b))

**Internal evidence.** The deposit [C-011] holds 20 points at 2000 Oe down to 0.52 K. C/T there is 4.32 mJ mol⁻¹K⁻² at 0.52 K, 7.07 at 1.55 K, 12.68 at 4.17 K. Fits of γ+αT²+βT⁴ give γ = 5.0–5.4 from 0.5 K and 6.1–6.2 from 1.5–2 K (α = 0.33–0.55; stated 0.27). Entropy above Tc agrees between the two runs (about 1%), as it must in either state. With the paper’s γn, the plotted Ce/T integrates to only 0.79 (γ=8.49) or 0.82 (γ=8.2) of γ·Tc (digitized from Fig. 1(b), 55 points). The deposited values are also about 5–13% below those plotted over most of the range, by a temperature-dependent factor that is not explained.

**Literature.** Published γn for PdTe: 4.77 [C-002], 6.3 [C-003], 6.81 [C-004] mJ mol⁻¹K⁻².

**Alternatives.** A residual non-superconducting fraction cannot explain an entropy mismatch. 2000 Oe is near reported Hc2(0) values (about 1.5–2.4 kOe), so the lowest points may keep some superconductivity and bias γ low. Even 6.2, rescaled by about 1.1 to the figure, stays below 8.49.

**Standard practice.** Normal-state data in field, and a check of entropy conservation, are the usual controls (P-2, P-5). The in-field data exist and are not shown.

**Strongest reading.** A phonon-plus-electron form fits the data above Tc, but the extrapolation to low T fails the entropy balance and disagrees with the in-field data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b); C-011
- **Would settle it:** Re-analysis with the in-field data as the normal state, with the scale factor between deposit and figure stated.
- **Summary:** With γn = 8.49 the plotted entropy does not balance; the deposited 2000 Oe data suggest γn ≈ 5.0–6.2, depending on the fit window.

### B-03: Two-gap heat-capacity fit

**Claim (verbatim).** "As shown in Fig. 1(b), the best ﬁtting to the speciﬁc heat data yields 2∆L =3.7 kB Tc and 2∆S =1.7 kB Tc , where ∆L contributes the majority of the speciﬁc heat Ce (ωL ∼ 90-95%)." (Results; Fig. 1(b))

**Internal evidence.** The α-model with 2Δ/kTc = 3.7 and 1.7, ωL = 0.9–0.95, Tc = 4.4 K and γ = 8.2–8.49 gives Ce/T = 20.1–21.3 mJ mol⁻¹K⁻² just below Tc, and 12.5–13.1 at 3 K. The red curve reads 17.6 and 10.5. Its integral to 4.39 K is 0.83 of γTc; any α-model curve must give 1. (The code reproduces the BCS jump 1.43 at 3.53.) Re-analysis with in-field backgrounds: ΔC/γTc ≈ 1.1–1.35; a single gap gives 2Δ/kTc = 3.5–3.7 (rms 0.2–0.8 mJ mol⁻¹K⁻²); two gaps lower rms to 0.1–0.5, with 3.85–6.0, 2.2–3.2 and ω = 0.24–0.83 as Tc and fit window vary.

**Literature.** Kogan et al. [C-006] note the α-model is a shortcut that is not self-consistent; it still conserves entropy.

**Alternatives.** A superconducting fraction below 1 would scale the curve; the paper states none.

**Standard practice.** A single-gap comparison, parameter uncertainties and the normal-state data are missing (P-5, P-10).

**Strongest reading.** A second gap improves the fit, but by how much, and with what size and weight, depends on the normal-state background.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Results; C-011
- **Would settle it:** Refit the in-field-subtracted data, showing single- and two-gap curves with uncertainties.
- **Summary:** The plotted curve is not the stated model: it lies about 15% below it and does not conserve entropy. With in-field backgrounds the gap parameters are poorly determined.

### B-04: Heat capacity confirms multiband superconductivity

**Claim (verbatim).** "conﬁrming the multiband nature of the superconductivity in PdTe." (Results)

**Internal evidence.** Depends on B-02 and B-03.

**Literature.** Other heat-capacity studies report two-band [C-002] and nodal p-wave [C-003] fits, so heat capacity alone has not settled the question.

**Alternatives.** Single anisotropic gap; strong-coupling single gap. Neither is tested.

**Standard practice.** Independent confirmation needs an analysis that could have failed (P-10).

**Strongest reading.** The data are compatible with a two-gap description; how much it is needed depends on the background.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02, B-03
- **Basis:** paper: Fig. 1(b); C-011
- **Would settle it:** The refit of B-03 with a model comparison.
- **Summary:** The confirmation rests on a subtraction and curve that fail basic checks; the preference for two gaps in re-analysed data depends on the background fit.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
