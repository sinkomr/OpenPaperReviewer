# Phase 3: Group D: Source-drain spectroscopy and g-factor

### D-01: Diamond in bias spectroscopy

**Claim (verbatim).** "The resulting color plot reveals a diamond-shaped region of constant conductance, outlined by black dashed lines." (Results, p. 14; Fig. 4(c))

**Internal evidence.** Fig. 4(c), ±20 mV. Reviewer analysis of the panel (colour mapped to the colour bar, reading ±0.3 V): the G ≈ 0.85-1.25 e2/h region spans 12.55-15.5 V at zero bias, 13.4-15.75 V at +15 mV and 13.2-15.35 V at −15 mV. The dashed guides would shrink that region to about 0.8 V at ±15 mV. The lower edge broadens with bias; the upper edge does not follow the guides, and no closed apex is visible. The guides meet exactly at the ±20 mV limits of the plot. The zero-bias 0.9-1.1 region sits about 2 V above the Fig. 4(a) plateau (10.8-13.5 V). A dark strip near +19-20 mV is unexplained. The caption calls the lines a guide to the eye.

**Literature.** None needed.

**Alternatives.** Smooth bias averaging of a sloping G(V) gives soft, partly bias-dependent boundaries without a diamond that fixes a level spacing.

**Standard practice.** P-3, P-5, P-10: transconductance dG/dV_L versus V_SD, where diamond edges appear as ridges.

**Strongest reading.** A region of G near 1e2/h persists to finite bias and its lower edge moves with bias; a diamond with located tips is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** The dG/dV_L(V_L, V_SD) map over a wider bias range.
- **Summary:** The outlined diamond follows the drawn guides, not visible edges in the data.

### D-02: Subband splitting of 20 meV

**Claim (verbatim).** "From the Zeeman splitting Δ𝐸𝑠𝑢𝑏𝑎𝑛𝑑 ≈ 20 meV" (Results, p. 15; Conclusion)

**Internal evidence.** The 20 meV equals the half-range of the bias axis, where the drawn lines meet; no edge crossing is visible there (D-01). No uncertainty is given. The bias is applied to a two-terminal device and no division across series resistance is discussed. It also exceeds the 5-8 meV surface subband spacing the paper quotes for this device (p. 13): the next orbital subband should then enter well before 20 meV. That spacing is a zero-field geometric estimate and a field can raise it, so this is an unaddressed consistency question, not a disproof.

**Literature.** None.

**Alternatives.** The tips could lie beyond ±20 mV or at smaller bias.

**Standard practice.** P-2, P-3, P-10.

**Strongest reading.** No splitting value is established by Fig. 4(c).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4(c), p. 13
- **Would settle it:** Bias spectroscopy with resolved transconductance ridges and their crossing.
- **Summary:** The splitting is read from hand-drawn lines ending at the plot edge.

### D-03: g-factor of about 43

**Claim (verbatim).** "From spin-resolved subband spectroscopy, we extract an effective Landé g-factor of ~43 for the first subband in the bulk gap" (Abstract, sentence 6)

**Internal evidence.** Arithmetic: 20 meV / (0.05788 meV/T × 8 T) = 43.2, so the conversion is right. The input is unsupported (D-01, D-02). The paper says g* may include orbital contributions. "In the bulk gap" rests on the model, not on a measurement. One device, one field, no field dependence of ΔE, which would test the Zeeman origin.

**Literature.** Jeon et al. report g* = 37 ± 2 for the lowest bulk Landau level [C-003].

**Alternatives.** Orbital or Landau-level splitting; a subband or disorder-level separation unrelated to spin.

**Standard practice.** P-2, P-3, P-11: ΔE(B) through zero, with uncertainty.

**Strongest reading.** An effective g of tens would be unsurprising for Cd3As2, but this experiment does not measure it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** ΔE from transconductance at several fields, with a linear fit.
- **Summary:** No resolved diamond and no field dependence underpin g ≈ 43.

### D-04: Agreement with earlier g values

**Claim (verbatim).** "This yields 𝑔∗ ≈ 43, in close agreement with the value estimated from previous studies." (Results, p. 15)

**Internal evidence.** The sentence cites refs [24] and [27] (p. 15).

**Literature.** Jeon et al.: g* = 37 ± 2 at the lowest level, decreasing with energy [C-003], 6 below 43, three times the quoted uncertainty. Feng et al. extract g* ≈ 40 from the temperature dependence of a crossover field in their own bulk-crystal magnetoresistance [C-004], 3 below 43. The model in the paper's SI uses g_s = 18.6.

**Alternatives.** Different quantities (bulk Landau levels vs a 1D subband) need not agree.

**Standard practice.** P-2.

**Strongest reading.** 43 is within about 8 % of one bulk value (40) and 16 % of the other (37 ± 2); the agreement cannot be tested without an uncertainty on 43, which itself is not established (D-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Uncertainty on 43.
- **Summary:** 43 is near bulk values of 37-40, but "close agreement" cannot be tested without an uncertainty.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: splits or merges, or none (none)
