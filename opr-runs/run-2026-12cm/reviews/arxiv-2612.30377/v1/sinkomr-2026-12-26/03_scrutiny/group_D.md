# Group D: Fluctuation model and tension

Reviewer calculations in this group and Group E minimise Eq. (2) plus Eq. (3) over η on a fine grid with the Fig. 4 caption parameters, then take the lower convex hull of the free energy. This reproduces Fig. 4a, 5b, 5c and 6 to reading accuracy (Topic 5).

### D-01: Gaussian fluctuation free energy

**Check.** Redoing the integral gives (Tb²/4π)∫q ln(γ+κq²)dq = (πT/8)[(γs0/κ) ln((κ+γs0)/γs0) + ln(κ+γs0)] + const with s0 = (b/π)², matching Eq. (A6). The expansion coefficients b1-b4 of (A8) also check. The prefactor takes b² as the area per lipid while s0 = (b/π)² is then also called the average area per lipid; see D-02. Assigning the bilayer's height fluctuations to one lipid per area b², rather than two (one per leaflet), is a convention that would halve the shift if changed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra follows; the area-per-lipid normalisation is noted under D-02.

### D-02: S = 0.4-0.9

**Claim (verbatim).** "In our experimental conditions, we estimate S = 0.4 ∼ 0.9." (p. 19)

**Internal evidence.** Note [38]: S = γs0/κ with γ = 30-130 mN/m, s0 = 0.7 nm², κ = 1e-19 J. Recomputed: 0.030 N/m × 0.7e-18 m² / 1e-19 J = 0.21; 0.130 gives 0.91. The range from the stated inputs is 0.21-0.91, not 0.4-0.9. Appendix A defines s0 = (b/π)²; with b² = 0.7 nm², s0 = 0.071 nm² and S = 0.02-0.09.

**Literature.** s0 of 0.6-0.7 nm² is consistent with tabulated areas per lipid (C-006). The 30-130 mN/m input conflicts with reported rupture tensions of about 1-25 mN/m (C-002), see F-01. No tension is measured.

**Alternatives.** At γ ≤ 25 mN/m, S ≤ 0.18 (s0 = 0.7 nm²). The model then gives a shift of at most about 2.8 K, and 1.5 K at 10 mN/m (S = 0.07), against 4.7 K at S = 0.5.

**Standard practice.** Measured or bounded tension, consistent definition, propagated range (P-2, P-9).

**Strongest reading.** S is of order 0.01-0.2 for physically sustainable tensions.

**Defence.** The model is stated to be for mechanism, not a quantitative account of a membrane (p. 8), and the estimate is introduced as an aside to a phenomenological model (p. 16). With S ≤ 0.18 the model still gives a shift of 1-3 K, comparable to Fig. 2c, so the number is wrong but no conclusion falls: Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: note [38], Appendix A; C-002
- **Would settle it:** a measured tension after the down-shock, and one definition of s0.
- **Summary:** The stated inputs give 0.21 at the low end, and the tension input exceeds reported rupture tensions.

### D-03: higher coefficients unchanged, linear field dominates

**Claim (verbatim).** "we find |bi − ai |/ai ≪ 1 for i = 2, 3, 4. Therefore, the primal effect of the membrane fluctuation on the intra-membrane phase behavior is the introduction of a linear field b1" (p. 19)

**Internal evidence.** With Δκ/κ0 = 3, T = 1.1 and x = 0.5: a2 ≈ 29; b2 − a2 = −3.8 at S = 0 and −0.9 at S = 0.5 (T_A units). b3 and b4 change by under 6 %. The S dependence of b2 is not negligible for Tc: the full free energy gives a shift of 0.017 T_A for S = 0→0.5, the linear field alone 0.027 T_A.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Compare the truncated and full results (P-16).

**Strongest reading.** The linear field is the largest effect, but the quadratic term cancels about 40 % of its shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (A8)
- **Would settle it:** quoting Tc(S) from the full f_m.
- **Summary:** Holds for b3 and b4; the b2 change matters for the shift.

### D-04: coexistence region moves up with S

**Check.** Reproduced: with full f_m the transition at x = 0.5 rises by 0.017 T_A from S = 0 to 0.5, as in Fig. 4a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Independently reproduced.

### D-05: model captures the observed features

**Claim (verbatim).** "a minimal model that incorporates an ordering phase transition and membrane fluctuations qualitatively captures the experimentally observed features" (Abstract)

**Internal evidence.** The model has an Ld-Lo coexistence that moves to higher temperature with S, the sign seen in Fig. 2c,d. The paper says the model is not meant to reproduce a specific membrane (p. 8) and omits cholesterol.

**Literature.** Built on Komura et al.'s Landau-de Gennes form (C-007), which there describes a liquid-gel transition; the paper states this.

**Alternatives.** Another treatment of tension predicts the opposite sign (C-004), so agreement in sign is weak evidence for the mechanism (D-06).

**Standard practice.** Sign and order of magnitude compared; magnitudes are judged in D-07 and E-02.

**Strongest reading.** The sign of the tension effect, and suppression by grafting, are reproduced.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Summary:** Directions of both effects are reproduced, as a qualitative statement.

### D-06: tension acts through fluctuation suppression

**Claim (verbatim).** "pinpointing the role of tension in shifting the order-disorder transition temperature through suppression of membrane fluctuations." (Abstract)

**Internal evidence.** Within the model, f_m is the only tension-dependent term, so tension can act in no other way. No fluctuation amplitude, bending modulus or tension is measured.

**Literature.** Suppression of fluctuations favouring demixing was proposed for adhering membranes (C-010, abstract). Stiffening on ordering is reported (C-015, abstract). Aspiration and a molecular theory give the opposite sign of dT/dγ (C-003, C-004).

**Alternatives.** Solute-concentration and pressure-difference effects of the down-shock (B-01); area-per-lipid effects of tension, which lower T in C-004 and are absent from the model.

**Standard practice.** Fluctuation spectroscopy before and after the down-shock, or a term-by-term comparison with the competing contribution (P-6, P-14).

**Strongest reading.** In this model, tension raises the ordering temperature by reducing the fluctuation penalty of a stiffer phase; whether this is what happens in the vesicles is untested.

**Defence.** The abstract sentence begins "We theoretically show", so the authors can say the pinpointing is within the model, and p. 17 invites combining approaches. The sentence nevertheless ties the model to the "experimentally observed features" and names it the role of tension, which the experiment does not test; the finding stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (3), (9); C-004; C-003
- **Would settle it:** measured flickering spectra and tension before and after down-shock, with the model evaluated at those values.
- **Summary:** A property of the model, not yet shown for the experiment.

### D-07: predicted shift of about 5 K agrees with Fig. 2c

**Claim (verbatim).** "In experiments performed at room temperature, this shift corresponds to ∼ 5 [K] in good agreement with experimental results, see Fig. 2 (c) in the main text." (p. 20)

**Internal evidence.** Eq. (B3) with the stated numbers: 3a4/(a2'|a3|) = 1800/45000 = 0.040; b1(0.5) − b1(0) = (π/8)(0.5 ln 3)(3)T = 0.647T; δT = 0.026T, about 8 K at 300 K, not 0.02T. The full f_m gives about 4.7 K. Fig. 2c, the panel cited, shows 29.6→31.9 °C, a shift of 2.3-2.5 K (±0.4 K). Fig. 2d (u = 0.05) shows 5 K, but the estimate is for the ungrafted model.

**Literature.** The S used comes from note [38] (D-02).

**Alternatives.** With S ≤ 0.18 (D-02) the model gives at most 2.8 K, which would be close to Fig. 2c; this is not the paper's argument.

**Standard practice.** An uncertainty on both numbers (P-2).

**Strongest reading.** Model and measured shifts are both a few kelvin.

**Defence.** The full free energy gives 4.7 K at S = 0.5; the Discussion says only that the estimate is "comparable" to experiment (p. 16); and p. 8 disclaims quantitative reproduction. The cited panel still shows about half the value, so the claim as written is inconsistent with it. A corrected estimate (at most 2.8 K) agrees with Fig. 2c, so every conclusion survives: Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (B3), Fig. 2c
- **Would settle it:** reported Tm ± uncertainty against δT from the full model at a bounded S.
- **Summary:** The cited panel shows about 2.4 K, and the stated formula gives about 8 K.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
