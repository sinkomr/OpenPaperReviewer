# Scrutiny: Group C, Gate dependence and magnitude

### C-01: maximum and sign reversals

**Claim (verbatim).** "The nonreciprocal response reaches its maximum near the charge neutrality point, exhibits sign reversals on either side" (Abstract; Fig. 3a,b)

**Internal evidence.** Fig. 3b: minimum −7.0 ± 0.2 Ω at Vtg = −2 V, zeros near −3.8 and +0.2 V, positive lobes of about +1.5 and +1.7 Ω. The map (Fig. 3a) shows the negative ridge following the resistance ridge at all back-gate voltages.

**Literature.** A similar two-sign-change gate dependence was reported for strained HgTe [C-002].

**Alternatives.** The shape is an observation; what causes it is judged in D-01.

**Standard practice.** One device, one sweep shown, no uncertainty. The amplitude disagrees with Fig. 2 (C-04), but the position and signs do not depend on that.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Fig. 3 shows an extremum near the resistance ridge with sign changes on both sides.

### C-02: suppression in bulk states

**Claim (verbatim).** "is strongly suppressed once the Fermi level enters the bulk states" (Abstract; p.4)

**Internal evidence.** At Vtg = ±9 V, R2ω has fallen to a few tenths of an ohm from −7 Ω. No Hall data, band-edge estimate or gate capacitance shows that E_F has reached a bulk band there. Fig. 1d shows R falling smoothly, with no marked onset.

**Alternatives.** The response also falls with carrier density for any single-surface mechanism with a steep energy dependence (for example 1/|ε_F|³, D-02), with no bulk band involved.

**Strongest reading.** R2ω is strongly suppressed far from the resistance maximum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 3b
- **Would settle it:** Gate-dependent Hall density and capacitance estimate of E_F relative to the bulk band edges.
- **Summary:** The signal decreases far from neutrality; no measurement shows that the Fermi level is then in bulk bands.

### C-03: bulk symmetry

**Check.** For the inversion-symmetric tetradymite bulk, a term linear in I and B is forbidden, and a control film with bulk-dominated current showed a negligible signal [C-005]. Caveats: band-bent quantum-well states near a surface do break inversion and can contribute [C-005], and alloy disorder is not considered.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Centrosymmetric bulk states do not give a bilinear response.

### C-04: value of γ

**Claim (verbatim).** "BiSbTeSe2 500 @20 K" (Table I; p.6; Fig. 3c)

**Internal evidence.** At nominally the same conditions (20 K, 1 T, 5 µA, (−2 V, 2 V)), R2ω is −3.3 ± 0.1 Ω in Figs. 2a,b and 5a, and −7.0 ± 0.2 Ω in Fig. 3b. With the paper's formula γ = R2ω/(R0 I B) and R0 = 1.9 kΩ (Fig. 1d): 3.3/(1900×5×10⁻⁶×1) = 350 A⁻¹T⁻¹; 7.0 gives 740. Figs. 3c and 5c show 510–520. A peak-current convention, 2R2ω/(√2 R0 I_rms B), would turn 3.3 Ω into 490, but none is stated; R0 ≈ 1.34 kΩ (the zero-gate value, Fig. 4) would also give 490. Figs. 3c and 5c agree with each other (about −510 and −520); it is the underlying R2ω that differs.

**Alternatives.** Different cooldowns, contacts or current values could explain the factor 2; the paper mentions none.

**Standard practice.** No uncertainty, convention or geometry.

**Strongest reading.** |γ| is some hundreds of A⁻¹T⁻¹ at 20 K near neutrality, uncertain by about a factor of 2.

The comparison with Bi2Se3 is judged separately in F-01.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2b; Fig. 3b,c; Fig. 5a,c
- **Would settle it:** Raw V2ω, R0, current convention and date of each dataset.
- **Summary:** γ of a few hundred is supported; 500 cannot be reproduced and the underlying R2ω differs by 2.1× between figures.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
