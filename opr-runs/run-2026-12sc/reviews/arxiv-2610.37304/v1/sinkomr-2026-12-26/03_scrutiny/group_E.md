# Phase 3: Group E, Anisotropy and conclusions

### E-01: Gaps are anisotropic

**Claim (verbatim).** "It was found that the superconducting energy gaps are anisotropic" (Abstract; Conclusion 2)

**Internal evidence.** One contact per direction: 1070 Ω at 4.2 K against 73 Ω at 1.65 K, one common Z against two, SF 1 against 1.9. The paper also says current spreading mixes directions.

**Literature.** Orientation dependence of NbSe2 tunneling spectra is reported in [C-006] (abstract).

**Alternatives.** Differences from contact size, temperature, surface state or fit model rather than direction.

**Standard practice.** Several contacts per orientation under matched conditions (P-11, P-17).

**Strongest reading.** The fitted spectra of these two contacts differ; NbSe2 gap anisotropy is consistent with prior work.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-006
- **Would settle it:** Matched sets of contacts in both orientations.
- **Summary:** The two contacts give different fit sets, but they differ in temperature, resistance, breakdown and fit constraints; anisotropy is known from other work.

### E-02: Only two gaps along c

**Claim (verbatim).** "only two were observed in the 𝑐 direction." (Abstract; Conclusion 2)

**Internal evidence.** Table 1 lists three gaps for c. Two is obtained by assigning Δ3 to the ab plane (D-03), although the same spreading argument is then said to affect all gaps (p. 12), and Δ1 and Δ2 are each described as merges of several gaps (pp. 13-14). The fit's amplitude is outside the model (E-04).

**Literature.** The earlier two-gap fit of the same contact gave Δ = 0.245 and 1.915 meV with SF = 1.7 [C-002], so two terms were used there without fitting beyond 2.5 mV.

**Defence.** The reassigned Δ3 = 3.46 meV nearly equals the temperature-corrected ab value of 3.44 meV (p. 12), and Z1,2 match the ab Z (Table 1). This makes the assignment plausible but does not test it: the ab term is not established as a gap (C-05), neither value has an uncertainty and the c fit has SF = 1.9.

**Alternatives.** A third c-direction feature from another cause.

**Standard practice.** A criterion that separates direction-specific gaps (P-7, P-22).

**Strongest reading.** The c contact's curve needs at least three fitted structures; their directional origin is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 8, Table 1; C-002
- **Would settle it:** Contacts along c on the same cleaved face with a series of resistances and temperatures, with fits that reproduce the amplitude.
- **Summary:** The c-direction curve was fitted with three terms; the count of two depends on reassigning the third, which is not established, and on a fit with SF = 1.9.

### E-03: Conclusion of [26] confirmed

**Claim (verbatim).** "the conclusion drawn in [26] is confirmed: a large gap appears along the 𝑐-axis, whereas a smaller gap is observed in the 𝑎𝑏-plane." (Sec. 5, p. 14)

**Internal evidence.** c: 71% of the weight at 0.245 meV; Σk·Δ = 0.89 meV. ab: Σk·Δ = 1.55 meV at 4.2 K, about 1.72 meV corrected to 0 K. The only c values above ab are Δ2 (2.012 against 1.84 corrected) and Δ3, which the paper itself assigns to ab.

**Literature.** [C-006] states that along c a large gap is dominant and along a/b a smaller one. The paper quotes this correctly; its own data show the opposite weighting.

**Alternatives.** A comparison of the single term Δ2 alone would give a small excess of 9% with no uncertainty.

**Standard practice.** Compare dominant weights (P-12).

**Strongest reading.** One minor c-direction term is slightly larger than its ab counterpart.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; C-006
- **Would settle it:** Uncertainties on Δ2 for both directions.
- **Summary:** In the paper's own table the c-direction weight is mostly on 0.245 meV and its weighted mean gap is below the ab one.

### E-04: Quantitative agreement including scale

**Claim (verbatim).** "we took full advantage not only of the qualitative agreement between the BTK calculation and the experiment (the similarity in the shape of the curves), but also of the quantitative agreement (taking the scaling factor into account)." (Sec. 5-6, p. 14)

**Internal evidence.** Fig. 8: R(0) = 34.3 Ω and R0N = 73 Ω give G(0)/G_N = 2.13. The BTK maximum is 2 at Z = 0 and 1.71 at Z = 0.237 (computed here). The model with the caption parameters gives R(0)/R0N = 0.73 against 0.47, so SF = 1.95. Conclusion 3 says the intensity question for c 'remains open', and p. 10 says the value is close to 2.

**Literature.** Excess zero-bias enhancement with finite-bias structure is reported for contacts outside the ballistic regime [C-009]. BTK theory is [C-010].

**Alternatives.** Critical-current or Maxwell-resistance contribution; wrong R0N.

**Standard practice.** Measured R0N and an amplitude within bounds (P-13, P-20, P-21).

**Strongest reading.** Quantitative agreement holds only for the ab contact.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; C-010; C-009
- **Would settle it:** Measured normal-state dV/dI of the c contact.
- **Summary:** For the c contact the measured signal is 1.9 times the model, and the zero-bias conductance ratio 2.1 exceeds the Andreev limit of 2.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
