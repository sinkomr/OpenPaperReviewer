# Group B: Zero-field and high-field transport

### B-01: ρ0 and A

**Claim (verbatim).** "The value of the residual resistivity ρ0 and coefficient A extracted from the fit for the bilayer are 0.102 µΩ cm and 5.54 × 10−6 µΩ cm K−2 respectively." (Sec. III B, pp. 3-4, Fig. 2a)

**Internal evidence.** ρ0 = 0.102 µΩ cm agrees with Fig. 2a (≈ 0.10 at 2 K). A does not. Calculation: A ≈ [ρ(53 K) − ρ0]/T² = (2.83 − 0.102) µΩ cm / (53 K)² = 9.7×10⁻⁴ µΩ cm K⁻², about 175 times the printed 5.54×10⁻⁶. With the printed A, ρ(53 K) would be 0.118 µΩ cm.

**Literature.** Not a literature question.

**Alternatives.** A unit or typing error is the ordinary explanation.

**Standard practice.** P-9. No fit uncertainties or exponent value are given.

**Strongest reading.** ρ0 ≈ 0.10 µΩ cm and an approximately T² law with A ≈ 1×10⁻³ µΩ cm K⁻².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 4
- **Would settle it:** The fit parameters with units and n.
- **Summary:** The printed A is about 175 times too small for the plotted curve.

### B-02: consistency with earlier SNO

**Claim (verbatim).** "These values are consistent with earlier findings for SNO." (Sec. III B, p. 4)

**Internal evidence.** Neither value is compared numerically.

**Literature.** The cited study grew SNO on KTaO3, not STO, and reports mobility reaching just over 100 cm²/Vs near 20 K with n near the nominal 1.5×10²² cm⁻³ [C-002], which implies (calculation) ρ of a few µΩ cm, some tens of times the present ρ0. Its Fig. 5a puts A for SrNbO3 near 3×10⁻¹⁰ Ω cm K⁻² (3×10⁻⁴ µΩ cm K⁻², read to a factor of 2), against the printed 5.54×10⁻⁶. The same work suggests that a 1 µΩ cm value at 40 K for SNO on STO possibly came from the substrate.

**Alternatives.** Strained films on STO differ from films on KTaO3, and other groups report higher mobility there [C-003, C-004]; the cited source [58] still does not show the agreement stated.

**Standard practice.** P-8.

**Strongest reading.** Metallic T² behaviour is also seen in earlier SNO films.

**Reply considered.** No conclusion in Sec. IV (p. 10) uses ρ0 or A, and p. 6 separately compares with SrNbO3/SrTiO3 reports [51, 81], where high mobility is found [C-003, C-004]. Removing the sentence leaves the conclusions as they are; the substrate question is carried by A-04.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: p. 4
- **Would settle it:** A table comparing ρ0 and A with sources, by substrate and thickness.
- **Summary:** The cited source reports values far from these and raises substrate conduction.

### B-03: size and shape of MR

**Check.** Fig. 2b at 2 K reads ≈ 1120 % at 5 T, not "about 1200 %" (Fig. 4a gives ≈ 1120 % at 2 K too). It is close to linear above about 1 T with no sign of saturation to 5 T. One sample, no uncertainties. Where the current flows is judged under A-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4a
- **Would settle it:** State the value read from the data.
- **Summary:** Large near-linear MR measured, but 1120 % rather than 1200 % at 2 K.

### B-04: upturn from the field term

**Check.** At 5 T and 2 K the field-induced part of ρ is about 11 times ρ(0) (Fig. 2b), so it dominates, and the inset of Fig. 2a shows the upturn and the fall below about 10 K. Eq. (1) is not fitted (no m or α), so the specific scaling is not tested. The inset at 2 K, 5 T (≈ 1.04 µΩ cm) is about 16 % below ρ0(1 + MR) from Fig. 2b (≈ 1.25).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The field term visibly dominates where the upturn occurs.

### B-05: guiding-centre regime

**Claim (verbatim).** "the low-temperature saturation of the Hall angle observed in Fig. 2(d) is characteristic of the guiding-center regime" (Sec. III B, p. 5, Fig. 2d)

**Internal evidence.** tanθH saturates near 0.15 at 2 K in Fig. 2d, but at 10 K it peaks and falls. No test of the model's scaling with mobility or field is made.

**Literature.** Zhang et al. tested the guiding-centre picture in SNO/STO with temperature and thickness series [C-004].

**Alternatives.** Multiband compensation, spatial mobility fluctuation [C-005] and substrate inhomogeneity also give linear MR. The argument against the quantum limit uses n from the fit judged in C-02.

**Standard practice.** A guiding-centre assignment normally shows that the crossover field tracks mobility, as in [C-004].

**Strongest reading.** A saturating Hall angle at 2 K is consistent with a guiding-centre origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-004
- **Would settle it:** Scaling of the linear-MR slope and crossover field with mobility.
- **Summary:** Consistent with, not diagnostic of, the guiding-centre model.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: B-03 set to not headline (covered by D-06)
