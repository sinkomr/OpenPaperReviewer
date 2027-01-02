# Group C: four-wave mixing

### C-01: cubic FWM

**Check.** Fig. 3a shows a line at 1.86 eV = 2×1.59 − 1.33 eV. Fig. 3b shows linear dependence on probe and square dependence on pump power. The cubic "total power" curve is built from these two, as the text says, and is not a third measurement. The text says the pump series scales as "I²_probe"; it should be I²_pump.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Separate pump and probe power series follow the expected FWM law.

### C-02: FWM polarization

**Check.** Fig. 3c is near circular and Fig. 3d near zero, as expected for in-plane third-order response of a trigonal crystal with co-rotated pump, probe and analyser. This also holds for any in-plane isotropic medium, so it does not identify C3v.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Isotropic co-polarized and negligible cross-polarized FWM are as expected.

### C-03: χ(3) value

**Claim (verbatim).** "Using the experimentally measured ratio R ≈ 42 and the refractive indices n1 = 2.2, n2 = 2.6, and nF = 1.7 [66], we obtain" (App. B)

**Internal evidence.** Recomputed from Eq. B2: |3.4/2.7|² = 1.586, |2/3.2|⁴ = 0.153, |2/3.6|² = 0.309, product 0.0747; 0.414×42/0.0747 = 233; square root 15.3; × 1.45/2.2 × 2×10^-22 = 2.0×10^-21 m²/V². The arithmetic agrees.

**Literature.** Fused silica 2×10^-22 m²/V² is the value the method source uses [C-003].

**Alternatives.** Eq. B2 has no thickness or absorption length. A metal emits from a depth set by its absorption (tens of nm), a transparent reference in reflection from a length set by phase mismatch; their ratio is not discussed (P-14). Real-valued indices are used for an absorbing metal.

**Standard practice.** No uncertainty on R or χ(3) (P-2).

**Strongest reading.** An order-of-magnitude effective value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. B2, B3
- **Would settle it:** complex indices and the two effective lengths written out.
- **Summary:** The arithmetic holds, but interaction lengths and absorption are not treated, so this is an order-of-magnitude value.

### C-04: χ(3) below other 2D materials

**Check.** Monolayer TMD sheet values of 10^-29 to 10^-28 m³/V² [C-003], divided by about 0.65 nm, give 10^-20 to 10^-19 m²/V², five to a hundred times the PdTe2 value. "One to two orders" is a fair description of most of that range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Opened literature values exceed the PdTe2 estimate by roughly one to two orders.

### C-05: strong third-order response

**Claim (verbatim).** "we report on strong second and third-order nonlinear optical responses in visible and terahertz (THz) light in single crystals" (Abstract)

**Internal evidence.** The FWM signal is clear (Fig. 3). The paper's own comparison places χ(3) one to two orders below TMDs, MoTe2 and graphene, and calls it "comparable or lower" (App. B).

**Literature.** Consistent with [C-003].

**Alternatives.** Not applicable.

**Standard practice.** "Strong" needs a stated scale.

**Strongest reading.** A readily detectable third-order response, about ten times fused silica as an effective value, weaker than common 2D materials.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B, Eq. B3; C-003
- **Would settle it:** state the benchmark against which the response is strong, or drop the word.
- **Summary:** FWM is clearly seen, but the paper's own χ(3) is one to two orders below comparable 2D materials.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
