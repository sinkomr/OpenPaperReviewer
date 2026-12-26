# Phase 3, group C: Coupled-layer model

### C-01: Definition of the exchange field

**Claim (verbatim).** "The interlayer exchange energy of the system is given by E = −λM1 · M2 , where λ is the interlayer coupling constant and corresponding exchange field HE1,2 = −λM2,1" (Sec. III, p. 4)

**Internal evidence.** The effective field is H1 = −∂E/∂M1 = +λM2. The paper writes −λM2 for HE and for the term in Heff. With E = −λM1·M2, AFM coupling is λ < 0; the printed HE = −λM is then positive, while the text reads negative HE as AFM. Eq. 5 gives the right eigenfrequency only if HE = +λMs.

**Literature.** No outside source is needed.

**Alternatives.** A typographical sign slip is the likely reading.

**Standard practice.** Consistent sign definitions. (checklist P-10)

**Strongest reading.** With HE = +λMs, a negative HE does mean AFM coupling in Eq. 5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, E = −λM1·M2 and Eq. 5
- **Would settle it:** Correct the sign in the definition and in Heff.
- **Summary:** With E = −λM1·M2 the field on layer 1 is +λM2; as defined, AFM coupling would give positive HE, not negative.

### C-02: Ferromagnetic coupling gives no second resonance

**Claim (verbatim).** "For ferromagnetic interlayer coupling, the exchange energy is minimized at ϕ = 0, corresponding to the in-phase mode in which both layers precess coherently. In this case, the system behaves as a single effective ferromagnet" (Sec. III, p. 4)

**Internal evidence.** Linearizing the paper's Eqs. 1–3 (sign corrected) gives two eigenmodes for any λ: m1 = m2 at γ(H + HA) and m1 = −m2 at γ(H + HA + 2λMs). The second exists for λ > 0 as well, at higher frequency. Minimizing the static energy does not select a dynamic mode.

**Literature.** In-phase and out-of-phase modes are reported for both ferromagnetic and antiferromagnetic coupling [C-004, abstract].

**Alternatives.** None.

**Standard practice.** Showing both eigenvectors and their coupling to the drive field (P-12). (checklist P-12)

**Strongest reading.** With ferromagnetic coupling a uniform field sees only the in-phase line, as the paper says. The reason is that the out-of-phase mode has no net oscillating moment (C-03), not that the static energy is lowest at ϕ = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** The eigenvalue solution written out with the drive term.
- **Summary:** One observable line under ferromagnetic coupling is right, but because the second mode is silent; both modes exist for either sign.

### C-03: Resonance condition of the second mode

**Claim (verbatim).** "ω = γ (H + HA + 2HE ) (5) where HE is the effective interlayer exchange field and therefore describes the second resonance mode, Hr2 in our case." (Sec. III, p. 4, Eq. 5)

**Internal evidence.** For m1 = −m2 the total transverse moment m1 + m2 is zero, so the Zeeman coupling −(m1 + m2)·h of a uniform drive field vanishes identically, for either sign of λ. The derivation in the paper has no drive term and does not discuss intensity.

**Literature.** MacNeill et al. show that a microwave field excites the even- or odd-parity mode only according to its parity under the symmetry that exchanges the sublattices, and that above saturation only uniform resonance remains [C-003]. Bulk CrSiTe3 is rhombohedral with one Cr layer per primitive cell, so the out-of-phase pattern is a magnon at qz ≠ 0, not a zone-centre mode (reasoning from the stated structure).

**Alternatives.** Inequivalent layers, a non-uniform drive field or a lower symmetry could give the mode some intensity; none is proposed or demonstrated.

**Standard practice.** An intensity calculation and a symmetry statement (P-12). (checklist P-12)

**Strongest reading.** Eq. 5 is a correct eigenfrequency of the two-macrospin model. It does not by itself describe an observable absorption line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 1–5; C-003
- **Would settle it:** Show what breaks the equivalence of the layers and predict the intensity ratio.
- **Summary:** The frequency is that of the out-of-phase eigenmode, but for two identical aligned layers that mode has no net oscillating moment.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
