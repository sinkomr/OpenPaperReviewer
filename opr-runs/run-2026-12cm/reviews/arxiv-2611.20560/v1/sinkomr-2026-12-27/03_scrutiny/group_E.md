# Phase 3: Group E, Mechanism

### E-01: Crystallite demagnetization dismissed

**Claim (verbatim).** "Consequently, the influence of the demagnetizing factor of individual crystallites also does not explain the inversion of the magnetic hysteresis anisotropy." (Sec. 3, p. 9)

**Internal evidence.** The argument considers only an enhanced local field on a platelet for H∥NTP. The paper's next step explains the inversion by platelets reducing the field between them, which is also a consequence of their shape and Meissner moment.

**Alternatives.** Edge enhancement and face shielding both follow from platelet demagnetization; which dominates at boundaries needs a field calculation.

**Strongest reading.** Simple local-field enhancement on an isolated platelet, taken alone, would give the opposite sign to what is seen. That does not show that crystallite shape effects do not explain it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, pp. 9–10
- **Would settle it:** Magnetostatic calculation of the field at face and edge boundaries of stacked platelets.
- **Summary:** Rules out one shape effect, not shape effects.

### E-02: Junction anisotropy dismissed

**Claim (verbatim).** "Therefore, the scenario with different pinning and critical current is questionable." (Sec. 3, p. 9)

**Internal evidence.** No measurement addresses it in this passage. The equal saturated remanence (D-04) does argue against a different bulk boundary critical current, which would change both the field scale and the moment.

**Literature.** The abstract of [23] reports strong links at small-angle c-axis tilt boundaries and a lower, not vanishing, critical current across twist boundaries [C-002].

**Alternatives.** Not addressed: an orientation dependence of the junctions' field response (penetration field and Jc(H) of a junction depend on the field component in its plane and on its dimensions). This changes the field scale without changing the zero-field critical current, and could reproduce Figs. 3a, 5 and 6.

**Strongest reading.** Anisotropy of the zero-field boundary critical current is an unlikely cause. Anisotropy of the junctions' field response remains open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 9; C-002
- **Would settle it:** Compare MR(Hmax) and transport Jc(H) at low fields for field in and out of the texture plane with current fixed, or an untextured control.
- **Summary:** The main alternative is only partly excluded.

### E-03: Value of the compression parameter

**Check.** The abstract of [32] reports strong flux compression in granular YBa2Cu3O7 [C-003] but no number; [33] and [41] could not be opened [C-011], [C-012]. The titles and abstract point to YBCO; whether 10–20 holds for this Bi2223 sample below 30 Oe is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** Full text of refs. [32, 33, 41], and α measured on this sample.
- **Summary:** The number was not readable.

### E-04: Explanation of the inversion

**Claim (verbatim).** "The observed inverse anisotropy ΔM(H||NTP) < ΔM(H⊥NTP) has been explained by the fact that the effective magnetic field into the intercrystallite boundaries is smaller for the H||NTP orientation" (Abstract)

**Internal evidence.** Figs. 3a, 5 and 6 show that the boundary subsystem responds to H∥NTP as if the field were smaller, by about 0.62. That is an empirical rescaling. The step to a physical field in the boundaries rests on the schematic of Fig. 4 and on eqs. (4)–(5); no field is calculated or measured. With one α in the quoted range the paper's equations give the opposite ordering (E-06). The paper does not use one observation in its favour: the reversible diamagnetic slope in Figs. 2b, 2c is about twice as large for 0° as for 90°, so the grains do screen more for H∥c.

**Alternatives.** Orientation-dependent junction field response (E-02) gives the same rescaling.

**Standard practice.** A model evaluated against the measured moments (P-14) and a control that separates the two (P-4).

**Strongest reading.** The inversion is equivalent to an orientation-dependent field scale of the boundary subsystem; shielding by platelet grains is a plausible, untested cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3a, 5; Sec. 3, pp. 9–11
- **Would settle it:** An untextured or differently textured control, or a magnetostatic calculation that predicts A(θ) from the measured grain moments.
- **Summary:** A field-scale effect is shown; its cause is not.

### E-05: Screening of the interior

**Claim (verbatim).** "For H || NTP, partial screening of the field occurs in the range up to Hc1G." (Fig. 4 caption; Sec. 3, p. 10)

**Internal evidence.** The sample is diamagnetic, more strongly for 0° (Fig. 2b), so screening by Meissner currents in platelets is present. Fig. 4 is a drawing. The accompanying argument that crystallite surface area exceeds boundary area "by orders of magnitude" (p. 10) is not quantified, and boundaries in a dense ceramic are largely the crystallite surfaces themselves.

**Alternatives.** A lower mean flux density inside does not by itself give a lower field at every boundary; fields are enhanced at platelet edges.

**Strongest reading.** Grains screen part of the applied flux, more for H∥c. That the boundaries which set the hysteresis sit in the screened positions, so that Him = 0.62 H, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 4, p. 10
- **Would settle it:** Field calculation for the measured platelet aspect ratio and packing.
- **Summary:** Grain screening is visible; its effect at the boundaries is assumed.

### E-06: Ordering of the effective field

**Claim (verbatim).** "Beff_max(H⊥NTP) > Beff_max(H || NTP)." (Sec. 3, p. 11)

**Internal evidence.** Eq. (5) is Beff = Him + α4πMCR(Him), with one α (quoted as 10–20) and no orientation index, although A is said to depend on θ (p. 12). p. 9 says grain flux amplifies the field. At H = 15 Oe, |M| = 0.195 (0°) and 0.100 emu/g (90°). The boundary part is at most about the saturated remanence, 0.062 emu/g, so the grain part is at least 0.133 (0°) and at most 0.100 (90°). Mass 4.5e-4 emu / 0.060 emu/g = 7.5 mg; for 1 mm³, 4πM (G) = 94 × M (emu/g). Grain 4π|M| is ≥ 12.5 G (0°) and ≤ 9.4 G (90°). With Him = 9.3 and 15 G and α = 10, Beff ≥ 134 G (0°) and ≤ 109 G (90°). The stated order needs α < (15 − 9.3)/(12.5 − 9.4) ≈ 1.8, and α < 4.8 even if Him(0°) were zero. Taken literally, with M negative, "+" gives negative Beff, against p. 9; the modulus is still larger for 0°.

**Alternatives.** α could differ between orientations: with α(90°) = 20, α(0°) = 10 would restore the order. α could also be far smaller here than quoted. The paper states neither.

**Strongest reading.** The inequality holds if α differs suitably between orientations or the grain term is negligible. Eqs. (4)–(5) as written, with the quoted α, give the reverse.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: eqs. (4)–(5), pp. 9–11; Figs. 2c, 6b
- **Would settle it:** State the sign convention and α(θ), and evaluate eq. (5) with the measured moments.
- **Summary:** With one α in the quoted range, as written, the measured moments reverse the order.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
