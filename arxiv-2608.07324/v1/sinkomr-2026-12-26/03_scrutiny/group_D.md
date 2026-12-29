# Phase 3: Group D

### D-01: Effective-medium h is unchanged

**Check.** Eq. (1) with φ = 0.008, 0.025, 0.07 gives enhancements of 2.4%, 7.7% and 23%, and h = 1.02–1.23 × 10³ W/(m²K) for L = 100 µm: as stated (the paper rounds the first to about 3%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Arithmetic agrees.

### D-02: Nonadecane conductivity from Ref. [33]

**Internal evidence.** Asserted by citation.

**Literature.** Ref. [33] is a molecular-dynamics study of C20, C24, C26 and C30 alkanes, with solids simulated at 270 K; it does not treat nonadecane (C19) [C-006]. The value is also used at 5–7 K, where no measurement is cited.

**Alternatives.** Solid-alkane conductivity of order 0.1–0.3 W/(mK) near room temperature is a reasonable order of magnitude, but the low-temperature value may differ widely.

**Strongest reading.** An order-of-magnitude room-temperature assumption, not a value for nonadecane at 6 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.A; C-006
- **Would settle it:** Measure the layer conductance at 5–7 K.
- **Summary:** The cited source does not report nonadecane or low temperature.

### D-03: h/hc ≈ 0.1 from thermal bridges

**Internal evidence.** Sec. IV.A does not measure or derive the bridge density: it says "we ask instead what density would be required" and takes N ≈ 10² mm⁻² because that gives h_br ≈ 10⁴ W/(m²K). The result h/hc ≈ 0.1 is therefore the input, not an estimate. The conclusion presents it as an estimate that places the composite at the onset of the transition. Contact and boundary resistances in a chain of 1–10 µm particles spanning 100 µm are neglected in g_br, as the paper partly notes for its upper bound. L was not stated as measured.

**Literature.** The stability criterion depends directly on h [C-002].

**Alternatives.** h may be unchanged (the paper's own effective-medium result, D-01), with the change in Hth due to something else in the mounting.

**Standard practice.** Independent measurement of the interface conductance (P-25, P-4).

**Strongest reading.** About 0.25 vol.% of silver in ideal columns would be enough to give h ≈ 10⁴; whether such columns exist is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.A, V; C-002
- **Would settle it:** Measure h(T) of each layer (steady heat flow or thermal relaxation at 5–7 K).
- **Summary:** The ratio follows from an assumed bridge density; h is never measured.

### D-04: Upper bound on coupling

**Check.** φκ/L with κ = 430 W/(mK), L = 100 µm and hc = 1.2 × 10⁵ gives 0.29 hc at φ = 0.008 and 0.9 hc at 0.025: as stated. It is a bound for the assumed L and room-temperature κ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.A
- **Summary:** Arithmetic agrees.

### D-05: “Three orders of magnitude longer”

**Internal evidence.** The sentence follows the heat-removal time τh ≈ 10 µs of the 25 wt.% layer and compares τav ≈ 0.5–1 ms with it: a ratio of 50–100, under two orders. Against pure nonadecane (100 µs) it is 5–10. Three orders is right only against the runaway time of about 1 µs, introduced in the next sentence. Because τav already exceeds the pure-layer τh several-fold, "heat is removed appreciably while a single avalanche develops" would also apply to the control, which is monotonic.

**Authors' reply.** They may mean longer than the runaway time (next sentence) or than film time scales; the sentence sits after the τh values and draws a conclusion about heat removal, so τh is the natural referent.

**Strongest reading.** τav exceeds τh of the composite by 50–100.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Correct the ratio and say why the control, with τav > τh, shows no such effect.
- **Summary:** Stated ratio does not follow from the stated times.

### D-06: Specific heat of NbTi

**Internal evidence.** C ≈ 10³ J/(m³K) is taken from the earlier study.

**Literature.** For NbTi a secondary tabulation gives γ = 10.76 mJ/(mol K²) and β = 0.15 mJ/(mol K⁴) [C-005]. At 6 K the lattice term alone is 32 mJ/(mol K) and the normal-state total 97 mJ/(mol K); with an assumed molar volume of 11–12 cm³ these are about 3 × 10³ and 8–9 × 10³ J/(m³K). The superconducting-state value adds an electronic part to the lattice term, so C is at least about 3 × 10³ and probably near 10⁴.

**Consequences.** τh and τrun scale with C (their ratio does not); Ec of Eq. (C1) scales as 1/C and falls to about 0.005–0.015 V/m, still above Ebg. With pure-layer τh then 0.3–1 ms, comparable to τav, the time hierarchy shifts.

**Strongest reading.** An order-of-magnitude figure that is probably low by a factor of 3 to 10.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Use a measured C(T) of NbTi, ideally of this alloy.
- **Summary:** Below the lattice contribution implied by published NbTi coefficients.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
