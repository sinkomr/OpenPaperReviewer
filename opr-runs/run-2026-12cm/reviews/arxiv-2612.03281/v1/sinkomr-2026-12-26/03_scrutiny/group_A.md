# Group A: Thermodynamics

### A-01: Specific-heat anomalies

**Check.** Fig. 1(c) has a sharp peak at 7.2 K. The feature at 3.3 K is only a weak shoulder at 700 dpi, but Gaudet et al. report the same two temperatures [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Summary:** Sharp peak at T2; weak shoulder near T1; same temperatures in earlier work.

### A-02: Entropy reaches R ln 10

**Check.** Symbols reach about 19 J mol⁻¹ K⁻¹ at 80 K; R ln 10 = 19.14. Yang et al. obtain 19.07 J mol⁻¹ K⁻¹ at 300 K [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); C-002
- **Summary:** Plotted entropy reaches about 19 J/mol K; independent measurement gives 19.07.

### A-03: Printed Schottky expression

**Claim (verbatim).** "Using the two-level Schottky expression Csch = … we estimate an excitation gap" (p.3, Schottky expression)

**Internal evidence.** The printed expression has no degeneracy factor. With x = Δ/kBT it is C = R x² eˣ/(1+eˣ)², whose maximum is 0.439 R = 3.65 J mol⁻¹ K⁻¹ (R = 8.314 J mol⁻¹ K⁻¹), for any Δ. The broad maximum in Fig. 1(c) is 9.3 ± 0.3 J mol⁻¹ K⁻¹. With the degeneracy ratio g1/g0 = 4 that the Fig. 1(d) inset draws, C = R x² r e⁻ˣ/(1+r e⁻ˣ)² with r = 4 and Δ = 4 meV peaks at 10.4 J mol⁻¹ K⁻¹ at 15.5 K, close to the data.

**Literature.** Gaudet et al. fit the same quantity with a ground doublet and four excited doublets and give Δ = 4(2) meV [C-003].

**Alternatives.** A typographical omission of the degeneracy factor is the likely reading; the text gives no sign of it.

**Standard practice.** Level degeneracies belong in the expression (P-9). (P-6, P-9)

**Strongest reading.** A two-level model with g1/g0 = 4 and Δ ≈ 4 meV describes the broad maximum roughly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 expression; Fig. 1(c)
- **Would settle it:** Print the expression actually fitted, with degeneracies.
- **Summary:** The expression as printed peaks at 3.65 J/mol K, but the broad maximum it is applied to is about 9.3; the degeneracy factor is missing.

### A-04: Effective gap of about 4 meV

**Check.** As an order-of-magnitude effective gap it agrees with the INS excited levels of Fig. 2(g) (mean of the four, 4.45 meV) and with Δ = 4(2) meV in [C-003]. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(g); C-003
- **Summary:** Consistent with INS levels (2.5–6.8 meV) and an earlier Δ = 4(2) meV.

### A-05: Entropy curve from the two-level model

**Claim (verbatim).** "The corresponding magnetic entropy, obtained by integrating Csch /T , also agrees well with the experimental result in the Schottky regime, as shown by the red curve in Fig. 1(d)" (p.3, Fig. 1(d))

**Internal evidence.** ∫Csch/T dT from 0 gives R ln(1 + g1/g0): 5.76 J mol⁻¹ K⁻¹ for the printed expression and 13.38 for g1/g0 = 4. The red curve runs from 0 to 18.6 J mol⁻¹ K⁻¹ (read by pixel position). Adding the ground-doublet R ln 2 to the g1/g0 = 4 result gives 19.14 at high T and, at Δ = 4 meV, 7.5, 14.0 and 17.9 J mol⁻¹ K⁻¹ at 10, 20 and 40 K, near the curve's 6.9, 13.0 and 17.2; but it starts at 5.76, whereas the curve starts at 0. No two-level form S = R[ln(1+r e⁻ˣ) + x r e⁻ˣ/(1+r e⁻ˣ)] with Δ = 4 meV and r = 1, 4 or 9 reproduces the curve (at 10 K it gives 0.45, 1.75 and 3.8).

**Literature.** Yang et al. compute entropy from a full CEF level scheme, not a two-level formula [C-002].

**Alternatives.** The plotted curve may include terms or a model not described (for example the ground-doublet entropy released at ordering). The paper does not say.

**Standard practice.** A model curve should be reproducible from the stated equation (P-6). (P-6, P-9)

**Strongest reading.** The data agree roughly, above the ordering temperature, with a doublet-plus-four-doublets model once the ground-doublet entropy is added.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 expression; Fig. 1(d)
- **Would settle it:** State the exact function and parameters of the red curve.
- **Summary:** Integrating the stated expression saturates at R ln 2 (or R ln 5 with degeneracy), so it cannot give the red curve that reaches about 18.6 J/mol K.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
