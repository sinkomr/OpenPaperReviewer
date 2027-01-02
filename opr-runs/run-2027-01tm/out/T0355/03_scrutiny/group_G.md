# Group G: Conclusions and premises

### G-01: Sb2Te3 as transparent conductor

**Check.** See B-03 and E-02. 'Electrical conductance (∼1000 S/cm)' is a conductivity. Caveats: relative transmittance, 20 nm thickness (sheet resistance about 520 ohm per square), one film, uncapped, no stability test.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both measured values hold (transmittance relative to substrate); 'strong potential' is proportionate.

### G-02: Mobility and εopt are key

**Claim (verbatim).** "concurrent enhancement of both carrier mobility and optical dielectric constant is key to overcoming the conductance – transmittance trade-off" (Abstract; Conclusion, p. 10)

**Internal evidence.** One composition combines high µ with high T. εopt is not measured in any film, and x = 0.45 (high µ at 2 K) is not exceptional in FOM.

**Literature.** Ref. 16 argues for raising εopt [C-001]; that argument concerns the plasma edge and is not tested here. Ref. 16 itself attributes high conductivity to long relaxation time.

**Alternatives.** The high transmittance may follow mainly from long τ (less free-carrier absorption) and small thickness (E-07).

**Standard practice.** A design rule needs the parameters varied or determined independently (P-3, P-11).

**Strongest reading.** In this series the film with the highest mobility has both the highest conductivity and the highest 8-13 um relative transmittance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: pp. 9-10; C-001
- **Would settle it:** Measured ε∞ and τ for all films, and a comparison that varies one with the other fixed.
- **Summary:** Sb2Te3 has both the highest mobility and the best σ and T; the role of εopt, and that both are needed, is not tested.

### G-03: MnSb2Te4 proposed as ideal

**Claim (verbatim).** "we propose MnSb2Te4 as an ideal infrared-transparent conducting material and warrants further investigation" (Conclusion, p. 10)

**Internal evidence.** No MnSb2Te4 sample or calculation. A septuple-layer compound has its own band structure; it is not a stack whose conductance and transmittance are inherited from Sb2Te3 and MnTe.

**Literature.** Bulk MnSb2Te4 crystals show about 5×10^20 holes cm^-3 at room temperature [C-009], about 30 times the density of the Sb2Te3 film here, which would tend to increase free-carrier response at 8-13 um. Films may differ.

**Alternatives.** Not applicable to a proposal.

**Standard practice.** 'Ideal' needs data; 'candidate to test' would not (P-4).

**Strongest reading.** MnSb2Te4 is a candidate worth measuring; the sentence itself says it 'warrants further investigation', and no result depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009
- **Would settle it:** Measure transmittance and σ of MnSb2Te4 films.
- **Summary:** Properties of two binaries do not carry over to a different compound, and published crystals are heavily hole-doped.

### G-04: Eq. 1 and λp scaling

**Check.** sqrt(m* ε0 εopt/(n e²)) has units of time, so 2πc divided by it is m/s², not a length; it must multiply. Then λp ∝ sqrt(m* εopt/n). Ref. 16 prints a similar proportionality without the root [C-001].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1 (dimensional check)
- **Would settle it:** Correct Eq. 1 to λp = 2πc sqrt(m* ε0 εopt/(n e²)).
- **Summary:** The plasma wavelength scales as the square root of m*ε/n, and Eq. 1 as printed has the square root in the denominator.

### G-05: Surface states guarantee mobility

**Check.** Ref. 23: 'even in very clean samples, the surface mobility is lower than that of the bulk, despite its topological protection' [C-004]. Ref. 21 finds high surface mobility in Bi2Te2Se [C-007], so high values are possible, not guaranteed. The paper's measured mobilities do not depend on this premise.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Replace 'guarantee' with 'can allow'.
- **Summary:** The cited ref. 23 reports surface mobility below bulk mobility and says topological protection does not guarantee it.

## Group G summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
