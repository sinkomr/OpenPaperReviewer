# Phase 3: Group E, Model agreement and significance

### E-01: data follow Δk/k_F² over ±90 V

**Claim (verbatim).** "follow the theoretical Δk/k 2F (VG ) curve closely across the full ±90 V range" (p. 7, Fig. 1d)

**Internal evidence.** Fig. 1d: at +90 V the data are 0.43 and the curve 0.62; at +70 V 0.50 against about 0.67. The model is high by about 45% at +90 V. At negative bias and small voltage the two agree within about 0.05. The same paragraph then describes a deviation above 50 V. The curve depends on two chosen depths (40 and 15 nm).

**Literature.** None.

**Alternatives.** A smooth monotonic curve with chosen depths can match a monotonic trend for many mechanisms.

**Standard practice.** A fit with stated free parameters and uncertainties. (Checklist P-2, P-7, P-14.)

**Strongest reading.** The curve tracks the data from −90 to +50 V (0.74 against 0.71 at +50 V). The "slight deviation" stated on p. 7 is about 0.2 at +90 V, and the quantitative conclusion (SI S7) ignores it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** A model with measured parameters compared with data and error bars.
- **Summary:** Agreement holds from −90 to +50 V; at +70 and +90 V the curve misses by about 0.2.

### E-02: deviation due to screening length

**Claim (verbatim).** "The slight deviation of the experimental points below the theoretical curve at large positive gate voltages (VG > 50 V) arises from the breakdown of the fixed screening length assumption" (p. 7)

**Internal evidence.** No calculation is shown. An estimate: at +90 V the layer density is about 2.05 n_0, so a Thomas–Fermi length (∝ 1/E_F) shrinks from 15 to about 12 nm, which lowers the curve only to about 0.57, not 0.43.

**Literature.** None.

**Alternatives.** Emission averaged over the whole film, trapping, or a different mechanism.

**Standard practice.** A self-consistent screening calculation. (Checklist P-4.)

**Strongest reading.** Screening may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** A Poisson–Thomas–Fermi calculation.
- **Summary:** Asserted; a rough estimate closes less than half of the gap.

### E-03: gate reshapes pockets around Floquet nodes and so controls chirality

**Claim (verbatim).** "Here we show that electrostatic gating of the 3D Dirac semimetal Cd3As2 reshapes Fermi pockets surrounding photoinduced Floquet Weyl nodes" (Abstract)

**Internal evidence.** Neither the pockets nor the nodes are measured. The link rests on the Δk/k_F² curve, which the SI integral does not give (A-03). As printed, the SI equations also do not yield the curve: with C_ox = ε0εr/d = 3.45×10⁻⁵ F/m² (printed 10⁻⁸), d_eff = 40 nm and n_0 = k_F0³/3π² = 3.3×10¹⁷ cm⁻³ (S9), Δn at −90 V exceeds n_0, giving a negative density. The curve is recovered with the measured capacitance and the two-node n_0 = 6.5×10¹⁷ cm⁻³. Applying one layer density to the whole emission also assumes that only the 15 nm accumulation layer emits.

**Literature.** See A-02 [C-001].

**Alternatives.** Gate-dependent scattering, screening, fields or thermal transport give a voltage dependence without any Floquet node.

**Standard practice.** Measured carrier density and a mechanism test (P-14). (Checklist P-4, P-14.)

**Strongest reading.** Electrostatic gating changes the transverse emission of this film.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI S2, S7, Fig. 1d; C-001
- **Would settle it:** Gated Hall data plus the controls of C-04.
- **Summary:** The mechanism is inferred from a model that is internally inconsistent.

### E-04: capacitance consistent within a factor of two

**Claim (verbatim).** "theoretical plate capacitance used here is consistent with the measured device capacitance of 1.15 nF over an active area of 0.64 cm²" (SI S7, p. 25)

**Internal evidence.** ε0 × 3.9 / 1 µm = 3.45×10⁻⁵ F/m² and 1.15 nF / 0.64 cm² = 1.80×10⁻⁵ F/m². Both are printed a factor of 1000 low. Their ratio, 1.9, is as stated. Fringing fields are unlikely to explain it for a 1 µm gap across 8 mm.

**Literature.** None.

**Alternatives.** A series capacitance or thicker oxide.

**Standard practice.** Nothing further needed. (Checklist P-7.)

**Strongest reading.** The two values differ by 1.9×.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S7
- **Would settle it:** Corrected units and a stated capacitance used for the model.
- **Summary:** Ratio holds; printed units are wrong by 10³.

### E-05: general route to quantum-geometric control

**Claim (verbatim).** "These results establish Fermi surface tuning as a general route to programmable quantum geometric control of chiral terahertz emission." (Abstract; p. 12)

**Internal evidence.** One film, one device, one pump wavelength. The mechanism (C-04, E-03) and the chirality (D-01) are not established.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** A second material or device and a mechanism test. (Checklist P-6, P-9.)

**Strongest reading.** Gating can modulate one THz emission component in this film.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04, D-07
- **Basis:** paper: Abstract, Methods
- **Would settle it:** Reproduction in another device after D-01 and C-04 are settled.
- **Summary:** Rests on claims that do not stand.

### E-06: same strategy applies to other nonlinear effects

**Claim (verbatim).** "The same strategy is directly applicable to the nonlinear anomalous Hall effect and bulk photovoltaic effect in other topological semimetals." (Conclusion, p. 12)

**Internal evidence.** No test or calculation. Those effects involve other curvature moments or transition matrix elements (A-04).

**Literature.** See [C-006].

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-6.)

**Strongest reading.** Gate tuning could be tried for those effects.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12; C-006
- **Would settle it:** A demonstration or calculation.
- **Summary:** Asserted.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
