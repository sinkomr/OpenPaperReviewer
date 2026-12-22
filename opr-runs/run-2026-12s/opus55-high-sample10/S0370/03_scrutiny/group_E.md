# Group E: Magnetic relaxation

Passages re-read: p. 9 (Sec. III E), Eq. (12), Fig. 6 and its caption (p. 8), cropped at 300 dpi.

Readings from Fig. 6 (±0.02 emu/g in (a), ±0.1 emu/g in (b)): (a) 10 K, M falls from ≈ 11.11 emu/g at t ≈ 0 to ≈ 9.92 emu/g at t ≈ 1.44 × 10⁴ s, an 11% decrease; (b) 40 K, M falls from ≈ 12.4 to ≈ 3.2 emu/g, a 74% decrease. The time axis ends at ≈ 1.45 × 10⁴ s, and the first several points sit at t ≈ 0 on this scale.

### E-01: protocol of the relaxation measurement

**Claim (verbatim).** "The sample was zero-field cooled from 300 K to the respective temperatures of 10 K and 40 K, followed by a wait time of 106 s (tw ), after which a magnetic field of 10 Oe was applied." (p. 9; the PDF shows 10⁶ s)

**Internal evidence.** Three points conflict with the data shown.
1. After zero-field cooling and switching on a field, the magnetization of a glass grows with time toward its field-cooled value. Fig. 6 shows M falling in both panels, which is the behaviour of a remanence (IRM or TRM) decay after a field is removed, as the section heading "isothermal remanent magnetization (IRM) decay" (p. 9) says. The heading and the stated protocol describe different experiments.
2. The magnitude does not fit 10 Oe either. A sphere of ferromagnet can reach at most M = H/N, with N = 4π/3, before demagnetization limits it: 10 Oe / 4.19 = 2.4 emu/cm³, or 0.26 emu/g at the 9.21 g/cm³ X-ray density (calculation). Fig. 6 shows 10–12 emu/g, forty times larger. That corresponds to 0.5–0.63 µB/f.u. (1 µB/f.u. = 19.6 emu/g; calculation), which is more than Fig. 7(b) shows at 5 T (0.61 emu/g; F-03).
3. The text says the decay was measured "over a duration of 10⁶ s" and that tw = 10⁶ s (11.6 days). The axis spans 1.45 × 10⁴ s.

**Literature.** Bag et al. [34], cited for the β values, use the same protocol (zero-field cooling, a wait, then a field applied) and fit it with M(t) = M0 − Mg exp[−(t/τ)^β], a growing magnetization; they describe ZFC data as following a "growth" curve and FC data a "decay" curve [C-005]. The paper's Eq. (12) has the opposite sign, matching the falling data but not the stated protocol.

**Alternatives.** Fig. 6 is a remanence decay after a larger field (perhaps the field-cooling field of 0.1 T used elsewhere) was removed or reduced to 10 Oe. tw may be 10² s or similar. Either would make the curves physically plausible, but the stated protocol does not.

**Standard practice.** State the full field and temperature history, including cooling field, wait time and the field during measurement (P-2, P-5).

**Strongest reading.** Fig. 6 shows slow, non-exponential decays of a large remanent-like moment at 10 and 40 K, over ≈ 4 hours, under a protocol that is not what the text states.

*Verification (Phase 7):* severity lowered from Major to Minor; verdict and confidence unchanged. The paper's own opening sentence of Sec. III E, "isothermal remanent magnetization (IRM) decay was measured at 10 K and 40 K" (p. 9), and its decaying Eq. (12) describe a remanence decay. A remanence is measured without the 10 Oe field, so the demagnetization limit does not apply, and 0.5–0.63 µB/f.u. is a plausible remanence beside the ≈ 1.6–1.8 µB/f.u. of Fig. 4. Read that way, the curves are physically sensible, and correcting the protocol sentence leaves the relaxation conclusion (E-03) to stand or fall on its own grounds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 9, Eq. (12); C-005; calculation (demagnetization limit)
- **Would settle it:** The actual field history (cooling field, field removed or applied, value and timing) and tw, with M(t) shown in µB/f.u.
- **Summary:** M falls after a field is said to be applied, is 40 times the 10 Oe demagnetization limit, and the axis spans 1.45 × 10⁴ s, not 10⁶ s.

### E-02: β = 0.20 and 0.12, τr = 153 s and 1.36 s

**Claim (verbatim).** "The fitting yields β = 0.20 ± 0.01 and 0.12 ± 0.01, and τr = 153 s and 1.36 s for 10 K and 40 K, respectively" (p. 9)

**Internal evidence.** The drawn KWW curves pass through the data in both panels of Fig. 6. A check with the stated parameters for 40 K: (t/τr)^β at t = 1.44 × 10⁴ s is (1.06 × 10⁴)^0.12 ≈ 3.0, so the relaxing part has fallen to e⁻³ ≈ 5% by the end, consistent with the flattening of the curve (calculation). Two points limit the values. τr = 1.36 s is shorter than the spacing of the first recorded points, so it is fixed by the extrapolation of the stretched exponential, not by data on that time scale. With β of 0.1–0.2, τr and β are strongly correlated in such fits, and the ± 0.01 on β does not include that covariance. No uncertainty is given for τr, M0 or Mr.

**Literature.** Ref. [12] reports β = 0.25 for FeRuMnGa [C-001]; the values here are lower but in the same range.

**Alternatives.** Not applicable to the fit itself.

**Standard practice.** Give all fit parameters with uncertainties and the first time point (P-3, P-18).

**Strongest reading.** Stretched-exponential fits with β ≈ 0.1–0.2 describe the curves; τr at 40 K is not determined by the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-001
- **Would settle it:** The fit parameters M0, Mr, τr, β with their covariance, and the time of the first point after the field change.
- **Summary:** The KWW curves fit the data, but τr = 1.36 s lies below the time resolution and has no stated uncertainty.

### E-03: non-exponential relaxation supports frustration and glassy behaviour

**Claim (verbatim).** "The non-exponential nature of the relaxation, along with the strong temperature dependence of τr , further supports the presence of magnetic frustration and multiple metastable states, consistent with glassy magnetic behavior in FeRuMnGe." (p. 9)

**Internal evidence.** Both measurements are at T < TC and far below Tf (10 and 40 K, against Tf ≈ 72.5 K), inside the ferromagnetic state. Non-exponential, near-logarithmic decay of remanence is also the ordinary magnetic viscosity of a ferromagnet with a distribution of pinning barriers. With the protocol in doubt (E-01), it is not clear which magnetization is relaxing. No measurement above Tf (between 73 and 161 K), where a glass contribution should vanish but domain-wall viscosity would remain, was made as a control. The "strong temperature dependence of τr" rests on two temperatures, one of whose τr is extrapolated (E-02). τr is longer at 10 K (153 s) than at 40 K (1.36 s), the direction expected for any thermally activated process, glassy or not.

**Literature.** Ref. [12] measured relaxation together with memory effects in FeRuMnGa [C-001]; Bag et al. use memory and aging protocols to separate a glass from other slow dynamics [C-005].

**Alternatives.** Thermally activated domain-wall creep (magnetic viscosity) in the ferromagnetic state; a remanence decay of the FM component. These would also give stretched relaxation with β < 1.

**Standard practice.** Aging (dependence on tw), memory and rejuvenation, and a control above Tf (P-6, P-8, P-23); none reported.

**Strongest reading.** The magnetization relaxes slowly and non-exponentially at 10 and 40 K, consistent with, but not specific to, a glassy component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 9; C-005; C-001
- **Would settle it:** M(t) for several tw (aging), a memory protocol, and a relaxation run between Tf and TC as a control.
- **Summary:** Stretched relaxation is shown, but only below Tf in the FM state, with no aging or control to exclude domain-wall viscosity.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (G-10, G-11)
- Registry changes made in this phase: none
