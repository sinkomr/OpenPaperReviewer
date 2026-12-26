# Phase 3: Group D, Model and optimization

### D-01: Parasitic resistance fit

**Check.** No zero-field reflection data, fit or uncertainty appear in the paper (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** The zero-field S11 data with the fitted curve.
- **Summary:** Neither data nor fit is shown.

### D-02: Model inputs

**Claim (verbatim).** "we utilize the experimental values of the circuit components and optimize the coupling coefficient in the superconducting state" (Sec. V, p. 4)

**Internal evidence.** With L = 122 nH and C + C_C = 278 fF (plus 6.3 fF inductor capacitance [C-001]) f0 = 1/(2π√(LC)) ≈ 855 MHz. Reaching 334 MHz needs L ≈ 800 nH, or about 1.6 pF of extra capacitance. Appendix A says L_K rises with field. β = Z0 R C_C²/(L(C+C_C)) at C_C = 164 fF is 0.79 with 122 nH and 0.12 with 800 nH; β = 0.12 gives 2β/(1+β) = 0.21, nearer the measured ≈0.1.

**Literature.** The cited study observes up to 807 nH for this kind of film [C-001].

**Alternatives.** Extra board or wiring capacitance. The authors could reply that the model describes a future zero-field device biased through a separate line (App. A, first option), for which 122 nH would apply; Sec. V does not say so and instead says it uses the experimental values of this circuit.

**Standard practice.** Fit the model to the 0.6 T resonance (P-11).

**Strongest reading.** The model describes a zero-field-like circuit, not the measured operating point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 2d; C-001
- **Would settle it:** A model fitted to the 0.6 T S11 and rerun.
- **Summary:** The model uses the zero-field 122 nH, which does not give the 334 MHz resonance measured at 0.6 T.

### D-03: Contrast saturation

**Check.** Follows from Eq. 1 and matches the curves of Fig. 4(c), within the linear circuit model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 4c
- **Summary:** 2β/(1+β) tends to 2 at large β.

### D-04: rfSET reference contrast

**Check.** R_off = 20 kΩ ∥ 1 GΩ = 20 kΩ, R_on = 20 ∥ 100 = 16.7 kΩ, ΔR/R = 0.167. With β = 1 in one state, |ΔΓ| = ΔR/(R_on + R_off) = 3.33/36.7 = 0.091. The error makes the quoted PTSET/rfSET ratio smaller than the model implies (about 1200 rather than 360 at β = 10), so the "more than 350" bound survives.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** Recompute with Γ = (Z-Z0)/(Z+Z0).
- **Summary:** At critical coupling the stated resistances give |ΔΓ| ≈ 0.09; 0.167 is ΔReq/Req itself.

### D-05: Theoretical SNR gain

**Claim (verbatim).** "we find a theoretical SNR improvement of a factor of more than 350" (Sec. V, p. 6, Eq. 7)

**Internal evidence.** β/|ΔΓ_rf|² = 10/0.167² = 359. Eq. 7 assumes both sensors can be driven to the same P_r. The rf voltage across the inductor drives a current v/(ωL) through the film, which must stay below I_C minus the dc current. At 334 MHz and L ≈ 800 nH (D-02), ωL ≈ 1.7 kΩ, so even with no dc current v ≲ 33 nA × 1.7 kΩ ≈ 55 µV. The model sets no such limit. A zero-field design with a separate bias line (App. A) would have a larger I_C, but a threshold sensor still has to sit close below it, so the margin left for rf current is not modelled in that case either. Also P_r is written as v²·R, which is not a power (it should be v²/R).

**Literature.** The cited study sees this kind of film turn normal from rf power alone, at zero field with a much larger I_C [C-001].

**Alternatives.** A lower allowed drive for the PTSET would cancel part or all of the gain.

**Standard practice.** State and optimise drive for each mode (P-11).

**Strongest reading.** A larger |ΔΓ| contrast for a switching element in a linear model; the SNR factor at usable drive is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Eqs. 4-7; C-001
- **Would settle it:** SNR against rf power in both modes, and a model with the film current constraint.
- **Summary:** Arithmetic follows from the model, but the model ignores the film's critical current under rf drive.

### D-06: Benefit of overcoupling

**Claim (verbatim).** "for larger coupling coefficients, the system can be driven more strongly without overdriving the SET" (Sec. V, p. 5)

**Internal evidence.** Eq. 5 gives more input power at fixed SET voltage for larger β. The film current limit of D-05 is set by the same node voltage, so it caps that voltage but does not remove the advantage in input power at the cap. The claim as written holds; the missing film limit is charged to D-05.

**Literature.** Overcoupling is known to help when the response is large [C-002].

**Alternatives.** None.

**Standard practice.** P-11.

**Strongest reading.** The claim as written, within the linear model; the node voltage is limited by the film as well as the SET.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-002
- **Summary:** Eq. 5 gives more input power at a fixed SET voltage for larger β; the film limit is judged in D-05.

### D-07: Limit of the ratio

**Check.** Eq. 7 gives β/|ΔΓ_rf|²; with |ΔΓ_rf| = ΔReq/Req ≤ 1 it is at least β = 10. With the correct |ΔΓ_rf| (D-04), R_parasitic → ∞ also gives a ratio near β.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7
- **Would settle it:** State the limit for a specified β.
- **Summary:** With Eq. 7 and |ΔΓ_rf| ≤ 1 the ratio cannot fall below β = 10.

### D-08: SNR scaling with C_C

**Check.** With Eq. 1, (1+β)²|ΔΓ|²/4β = β exactly, so SNR ∝ C_C²/(C+C_C).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 6
- **Summary:** Eq. 6 reduces to SNR = (P_r/P_n)β, giving those limits.

### D-09: Phase at large β

**Check.** Γ_s = (1-β)/(1+β) → -1 (180°) and Γ_n → +1 (0°): the two are swapped.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. V, p. 5; Eq. 1
- **Would settle it:** Swap the two labels.
- **Summary:** With the paper's Γ, large β gives Γ = −1 superconducting and +1 normal.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
